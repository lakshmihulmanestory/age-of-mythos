#!/usr/bin/env python3
"""Generate the Age of Mythos images locally on Apple Silicon (no cloud, no API key).

Reads every job in image-prompts/data/all_prompts.jsonl (the machine source of
truth, see image-prompts/reference-casting.md) and renders it with FLUX.2 klein 4B
through mflux (MLX).

People jobs (heroes and villains by default) are rendered FROM THEIR CAST PHOTO:
the job's `reference_image` from images-reference/ is passed to the model as a
reference, and the prompt asks for that person's face, dressed and styled as the
story character. Everything else is plain text-to-image.

Output: generated-local/<story_id>/<filename>.png  (existing files are skipped,
so a stopped run resumes where it left off). A log of every image is appended to
generated-local/manifest.csv.

Setup (once):
    brew install uv
    uv venv --python 3.12 tools/.imagegen-venv
    VIRTUAL_ENV=tools/.imagegen-venv uv pip install mflux

Run:
    tools/.imagegen-venv/bin/python tools/generate_local_images.py --dry-run
    tools/.imagegen-venv/bin/python tools/generate_local_images.py --category hero --limit 3
    tools/.imagegen-venv/bin/python tools/generate_local_images.py            # everything

The first run downloads FLUX.2 klein 4B (~15 GB) into ~/.cache/huggingface.
"""

from __future__ import annotations

import argparse
import csv
import gc
import hashlib
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_JOBS = ROOT / "image-prompts" / "data" / "all_prompts.jsonl"
DEFAULT_OUT = ROOT / "generated-local"

# Phrases written for cloud services that read a negative prompt / identity
# clause. FLUX distilled models have no negative prompt, and naming a thing
# ("no glasses") tends to draw it, so these are removed. Positive phrasing such
# as "clean-shaven smooth face" and "bare eyes clearly visible" is kept.
DROP_PHRASES = [
    r"face completely free of any eyewear",
    r"no glasses", r"no spectacles", r"no goggles", r"no sunglasses",
    r"no beard", r"no moustache", r"no stubble", r"no facial hair whatsoever",
    r"even if a reference photo shows facial hair",
    r"preserve the exact facial identity and features of the reference portrait",
    r"same real person's face",
    r"ethnicity and attire feel of the reference group photograph",
    r"[\w\s-]*likeness kept consistent",
]
DROP_RE = re.compile(r"^\s*(?:" + "|".join(DROP_PHRASES) + r")\s*$", re.I)

ARCHETYPE_NOUN = {
    "lead_man": "man", "young_man": "man", "elder_man": "man",
    "lead_woman": "woman", "young_woman": "woman", "elder_woman": "woman",
    "boy_child": "boy", "infant_child": "baby", "crowd_group": "people",
}


def clean_prompt(prompt: str) -> str:
    parts = [p.strip() for p in prompt.split(",")]
    return ", ".join(p for p in parts if p and not DROP_RE.match(p))


def reference_prompt(job: dict) -> str:
    noun = ARCHETYPE_NOUN.get(job.get("reference_archetype") or "", "person")
    pron = {"man": "his", "boy": "his", "woman": "her", "people": "their"}.get(noun, "the")
    lead = (
        f"The {noun} in the reference photo, keeping {pron} exact face, facial "
        f"structure and skin tone, transformed into this story character with new "
        f"costume, hair styling, pose and setting: "
    )
    return lead + clean_prompt(job["prompt"])


def seed_for(job: dict, offset: int) -> int:
    return int(hashlib.sha1(job["id"].encode()).hexdigest()[:8], 16) + offset


def out_path(out_dir: Path, job: dict) -> Path:
    return out_dir / job["story_id"] / f"{job['filename']}.png"


def load_jobs(path: Path) -> list[dict]:
    with path.open() as f:
        return [json.loads(line) for line in f if line.strip()]


def plan(jobs, args):
    ref_cats = set(args.ref_categories.split(",")) if args.ref_categories else set()
    planned = []
    for job in jobs:
        if args.category and job["category"] not in args.category:
            continue
        if args.story and not any(s in job["story_id"] for s in args.story):
            continue
        ref = job.get("reference_image")
        use_ref = bool(ref) and job["category"] in ref_cats
        if args.people_only and not use_ref:
            continue
        refs = []
        if use_ref:
            pool = [ref] + [p for p in (job.get("reference_pool") or []) if p != ref]
            # photos named in the casting but not on disk are skipped; the next
            # photo of the same person in the pool is used instead
            refs = [str(ROOT / p) for p in pool if (ROOT / p).exists()][: args.refs]
            if not refs:
                print(f"! no cast photo on disk for {job['id']} ({job.get('reference_archetype')}), "
                      f"rendering text-only", file=sys.stderr)
        model = "klein" if refs or args.text_model == "klein" else "schnell"
        planned.append((job, refs, model))
    if args.limit:
        planned = planned[: args.limit]
    return planned


def load_model(name: str, quantize: int):
    from mflux.models.common.config import ModelConfig

    if name == "klein":
        from mflux.models.flux2.variants import Flux2KleinEdit
        return Flux2KleinEdit(model_config=ModelConfig.flux2_klein_4b(), quantize=quantize)
    from mflux.models.flux.variants.txt2img.flux import Flux1
    return Flux1(model_config=ModelConfig.schnell(), quantize=quantize)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=Path, default=DEFAULT_JOBS, help="JSONL of prompt jobs")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output folder")
    ap.add_argument("--category", nargs="*", help="only these categories (hero villain scene ...)")
    ap.add_argument("--story", nargs="*", help="only story ids containing these strings (e.g. 23-sangai)")
    ap.add_argument("--ref-categories", default="hero,villain",
                    help="categories rendered from their cast photo (comma list; add 'ally,operative' for more)")
    ap.add_argument("--refs", type=int, default=1,
                    help="how many photos of the cast person to pass (1-3; more can hold identity better, but is slower)")
    ap.add_argument("--people-only", action="store_true", help="skip jobs without a cast photo")
    ap.add_argument("--text-model", choices=["klein", "schnell"], default="klein",
                    help="model for jobs WITHOUT a face reference. schnell needs `hf auth login` + accepting its terms on huggingface.co")
    ap.add_argument("--quantize", type=int, default=8, choices=[4, 8], help="8 = better quality, 4 = less memory")
    ap.add_argument("--steps", type=int, default=4)
    ap.add_argument("--seed-offset", type=int, default=0, help="change to get a different take of every image")
    ap.add_argument("--limit", type=int, help="stop after N jobs (for testing)")
    ap.add_argument("--overwrite", action="store_true", help="re-render images that already exist")
    ap.add_argument("--dry-run", action="store_true", help="print the plan and the final prompts, render nothing")
    args = ap.parse_args()

    planned = plan(load_jobs(args.jobs), args)
    todo = [(j, r, m) for j, r, m in planned if args.overwrite or not out_path(args.out, j).exists()]
    n_ref = sum(1 for _, r, _ in todo if r)
    print(f"{len(planned)} jobs selected, {len(planned) - len(todo)} already done, "
          f"{len(todo)} to render ({n_ref} from cast photos, {len(todo) - n_ref} text-only)")

    if args.dry_run:
        for job, refs, model in todo:
            prompt = reference_prompt(job) if refs else clean_prompt(job["prompt"])
            print(f"\n[{model}] {job['id']}  {job['width']}x{job['height']}")
            print(f"  refs: {[Path(r).name for r in refs] or '-'}")
            print(f"  -> {out_path(args.out, job).relative_to(ROOT)}")
            print(f"  prompt: {prompt}")
        return 0
    if not todo:
        return 0

    import mlx.core as mx

    args.out.mkdir(parents=True, exist_ok=True)
    manifest = args.out / "manifest.csv"
    new_manifest = not manifest.exists()
    with manifest.open("a", newline="") as mf:
        log = csv.writer(mf)
        if new_manifest:
            log.writerow(["file", "id", "category", "model", "references", "seed", "seconds"])
        # one model in memory at a time: all klein jobs, then all schnell jobs
        for model_name in ("klein", "schnell"):
            batch = [(j, r) for j, r, m in todo if m == model_name]
            if not batch:
                continue
            print(f"\nLoading {model_name} (q{args.quantize}) ...", flush=True)
            model = load_model(model_name, args.quantize)
            for i, (job, refs) in enumerate(batch, 1):
                dest = out_path(args.out, job)
                dest.parent.mkdir(parents=True, exist_ok=True)
                seed = seed_for(job, args.seed_offset)
                t0 = time.time()
                if model_name == "klein":
                    image = model.generate_image(
                        seed=seed,
                        prompt=reference_prompt(job) if refs else clean_prompt(job["prompt"]),
                        num_inference_steps=args.steps,
                        width=job["width"], height=job["height"],
                        image_paths=refs or None,
                    )
                else:
                    image = model.generate_image(
                        seed=seed, prompt=clean_prompt(job["prompt"]),
                        num_inference_steps=args.steps,
                        width=job["width"], height=job["height"],
                    )
                image.save(path=dest, overwrite=True)
                secs = round(time.time() - t0, 1)
                log.writerow([str(dest.relative_to(ROOT)), job["id"], job["category"], model_name,
                              " ".join(Path(r).name for r in refs), seed, secs])
                mf.flush()
                print(f"[{model_name} {i}/{len(batch)}] {secs:>6}s  {dest.relative_to(ROOT)}", flush=True)
            del model
            gc.collect()
            mx.clear_cache()
    return 0


if __name__ == "__main__":
    sys.exit(main())
