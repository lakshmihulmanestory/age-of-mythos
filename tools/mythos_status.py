#!/usr/bin/env python3
"""Mythos project status — hard numbers for the daily briefing.

Reads the repo's own sources of truth (the resumable queues, the story files on
disk, the image-prompt job list, git history) and prints a status report.

    python3 tools/mythos_status.py              # markdown report, git window = since yesterday
    python3 tools/mythos_status.py --json       # same data as JSON
    python3 tools/mythos_status.py --since 7    # widen the git window to 7 days

No third-party dependencies. Safe to run any time; it never writes to the repo.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOL1 = ROOT / "content" / "volume-1-maha-parva"
PLANNING = VOL1 / "_planning"
CH1_QUEUE = PLANNING / "chapter-1-legends" / "02-resumable-queue.md"
CH24_TASKS = PLANNING / "06-resumable-tasks.md"
CH1_REGIONS = VOL1 / "chapter-1-rise-of-legends" / "bharatavarsha" / "regions"
PROMPT_DATA = ROOT / "image-prompts" / "data"

CHAPTERS = {
    1: "chapter-1-rise-of-legends",
    2: "chapter-2-civil-war",
    3: "chapter-3-rise-of-beasts",
    4: "chapter-4-the-great-epic",
}

CHECKBOX = re.compile(r"^\s*-\s*\[( |x|X)\]\s*(.*)$")
WORDCOUNT = re.compile(r"~?([\d,]+)\s*words", re.I)


# ---------------------------------------------------------------- helpers

def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def word_count(path: Path) -> int:
    text = read(path)
    return len(text.split()) if text else 0


def git(*args: str) -> str:
    try:
        out = subprocess.run(
            ["git", "-C", str(ROOT), *args],
            capture_output=True, text=True, timeout=30,
        )
        return out.stdout.strip() if out.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


# ---------------------------------------------------------------- chapter 1 legends

def chapter1_legends() -> dict:
    """Parse the Chapter-1 legend rework queue: 30 novellas, one per kingdom."""
    rows, batch = [], "?"
    for line in read(CH1_QUEUE).splitlines():
        if line.startswith("## Batch"):
            batch = line.lstrip("# ").strip()
            continue
        if line.startswith("## Final pass"):
            batch = "Final pass"
            continue
        m = CHECKBOX.match(line)
        if not m:
            continue
        done, body = m.group(1).lower() == "x", m.group(2)
        rel = re.search(r"`([^`]+\.md)`", body)
        # strip markdown emphasis for a readable label
        label = re.sub(r"`[^`]*`", "", body).replace("**", "").replace("*", "")
        label = re.sub(r"\s*[—–-]\s*$", "", label.strip(" —–-·")).strip()
        entry = {
            "batch": batch,
            "label": label,
            "done": done,
            "path": rel.group(1) if rel else None,
            "words_recorded": None,
            "words_on_disk": None,
            "file_exists": None,
        }
        wm = WORDCOUNT.search(body)
        if wm:
            entry["words_recorded"] = int(wm.group(1).replace(",", ""))
        if entry["path"]:
            full = CH1_REGIONS / entry["path"]
            entry["file_exists"] = full.is_file()
            if full.is_file():
                entry["words_on_disk"] = word_count(full)
        rows.append(entry)

    stories = [r for r in rows if r["batch"] != "Final pass"]
    final = [r for r in rows if r["batch"] == "Final pass"]
    done = [r for r in stories if r["done"]]
    # a story counted as done but with no file on disk is a bookkeeping mismatch
    mismatched = [r for r in stories if r["done"] and r["file_exists"] is False]
    orphans = [r for r in stories if not r["done"] and r["file_exists"]]

    return {
        "total": len(stories),
        "done": len(done),
        "pending": len(stories) - len(done),
        "words_written": sum(r["words_on_disk"] or 0 for r in stories),
        "next_up": [r["label"] for r in stories if not r["done"]][:3],
        "stories": stories,
        "final_pass": final,
        "final_pass_done": sum(1 for r in final if r["done"]),
        "mismatched": [r["label"] for r in mismatched],
        "written_but_unticked": [r["label"] for r in orphans],
    }


# ---------------------------------------------------------------- chapters 2-4

def chapter24_tasks() -> dict:
    """Parse the Chapter 2-4 master task checklist, grouped by stage."""
    stages, stage = defaultdict(lambda: {"done": 0, "pending": 0, "next": []}), "Unfiled"
    blocked = []
    for line in read(CH24_TASKS).splitlines():
        if line.startswith("## "):
            stage = line.lstrip("# ").strip()
            continue
        m = CHECKBOX.match(line)
        if not m:
            continue
        done, body = m.group(1).lower() == "x", m.group(2)
        label = re.sub(r"\s+", " ", body.replace("**", "")).strip()
        short = label[:110] + ("…" if len(label) > 110 else "")
        if done:
            stages[stage]["done"] += 1
        else:
            stages[stage]["pending"] += 1
            if len(stages[stage]["next"]) < 3:
                stages[stage]["next"].append(short)
            if "DEFERRED" in body or "[DECIDE]" in body:
                blocked.append({"stage": stage, "task": short})

    total_done = sum(s["done"] for s in stages.values())
    total_pending = sum(s["pending"] for s in stages.values())
    first_open = None
    for stage, s in stages.items():
        if s["pending"] and s["next"]:
            first_open = {"stage": stage, "task": s["next"][0]}
            break
    return {
        "done": total_done,
        "pending": total_pending,
        "stages": dict(stages),
        "next_task": first_open,
        "blocked": blocked,
    }


# ---------------------------------------------------------------- content on disk

def content_inventory() -> dict:
    per_chapter = {}
    for num, slug in CHAPTERS.items():
        base = VOL1 / slug
        stories = sorted(base.rglob("story.md"))
        legends = sorted(base.rglob("legend.md"))
        deep = sorted(base.rglob("story-deep-dive.md"))
        per_chapter[num] = {
            "slug": slug,
            "story_md": len(stories),
            "legend_md": len(legends),
            "deep_dives": len(deep),
            "words": sum(word_count(p) for p in stories + legends),
        }

    kingdoms = sorted(p for p in CH1_REGIONS.glob("*/*") if p.is_dir()) if CH1_REGIONS.is_dir() else []
    missing_deep_dive = []
    for k in kingdoms:
        has_story = any(k.rglob("story.md")) or any(k.rglob("legend.md"))
        if has_story and not any(k.rglob("story-deep-dive.md")):
            missing_deep_dive.append(f"{k.parent.name}/{k.name}")

    return {
        "per_chapter": per_chapter,
        "ch1_kingdom_dirs": len(kingdoms),
        "missing_deep_dive": missing_deep_dive,
        "total_words": sum(c["words"] for c in per_chapter.values()),
    }


# ---------------------------------------------------------------- images

def image_coverage() -> dict:
    """Compare declared image jobs against PNGs actually sitting in each kingdom."""
    jobs_by_kingdom, total_jobs = defaultdict(int), 0
    jobs_by_chapter = defaultdict(int)
    ch1_kingdoms = set()
    for f in sorted(PROMPT_DATA.glob("*.json")) if PROMPT_DATA.is_dir() else []:
        try:
            data = json.loads(read(f) or "[]")
        except json.JSONDecodeError:
            continue
        for job in data if isinstance(data, list) else []:
            kingdom = (job.get("kingdom") or "unknown").strip().lower()
            jobs_by_kingdom[kingdom] += 1
            jobs_by_chapter[job.get("chapter")] += 1
            total_jobs += 1
            if job.get("chapter") == 1:
                ch1_kingdoms.add(kingdom)

    pngs_by_dir = {}
    for d in sorted(CH1_REGIONS.rglob("media/kingdoms")) if CH1_REGIONS.is_dir() else []:
        kingdom_dir = d.parent.parent
        pngs_by_dir[kingdom_dir.name.lower()] = len(list(d.glob("*.png")))

    total_pngs = sum(pngs_by_dir.values())
    # match on slug: "Vijayanagara-Reborn" -> "vijayanagara-reborn"
    rows = []
    for kingdom, njobs in sorted(jobs_by_kingdom.items()):
        slug = kingdom.replace(" ", "-")
        have = pngs_by_dir.get(slug)
        rows.append({
            "kingdom": kingdom,
            "jobs": njobs,
            "images_on_disk": have,
            # Ch 2-4 job groups ("the-void-maw", "the-epilogue") are saga-wide, not
            # real kingdoms — they have no media/kingdoms dir and never will.
            "is_ch1_kingdom": kingdom in ch1_kingdoms,
        })
    no_images = [r["kingdom"] for r in rows if r["is_ch1_kingdom"] and not r["images_on_disk"]]

    return {
        "total_jobs": total_jobs,
        "jobs_by_chapter": {str(k): v for k, v in sorted(jobs_by_chapter.items(), key=lambda x: (x[0] is None, x[0]))},
        "ch1_kingdoms_with_jobs": len(ch1_kingdoms),
        "total_pngs": total_pngs,
        "kingdom_dirs_with_media": len(pngs_by_dir),
        "kingdoms_with_no_images": no_images,
        "rows": rows,
    }


# ---------------------------------------------------------------- git activity

def git_activity(since_days: int) -> dict:
    since = (date.today() - timedelta(days=since_days)).isoformat()
    log = git("log", f"--since={since} 00:00", "--pretty=format:%h\x1f%ad\x1f%an\x1f%s", "--date=short")
    commits = []
    for line in log.splitlines():
        parts = line.split("\x1f")
        if len(parts) == 4:
            commits.append(dict(zip(("hash", "date", "author", "subject"), parts)))

    stat = git("diff", "--shortstat", f"HEAD@{{{since_days} days ago}}", "HEAD") if commits else ""
    by_day = defaultdict(list)
    for c in commits:
        by_day[c["date"]].append(c["subject"])

    porcelain = git("status", "--porcelain")
    modified, untracked = [], []
    for line in porcelain.splitlines():
        code, _, path = line.partition(" ")
        path = (path or line[3:]).strip()
        (untracked if line.startswith("??") else modified).append(path)

    last = git("log", "-1", "--pretty=format:%ad", "--date=short")
    days_idle = None
    if last:
        try:
            days_idle = (date.today() - datetime.strptime(last, "%Y-%m-%d").date()).days
        except ValueError:
            pass

    return {
        "since": since,
        "commit_count": len(commits),
        "commits": commits,
        "by_day": dict(by_day),
        "shortstat": stat,
        "uncommitted_modified": modified,
        "uncommitted_untracked": untracked,
        "last_commit_date": last,
        "days_since_last_commit": days_idle,
    }


# ---------------------------------------------------------------- report

def collect(since_days: int) -> dict:
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "today": date.today().isoformat(),
        "chapter1_legends": chapter1_legends(),
        "chapter24_tasks": chapter24_tasks(),
        "content": content_inventory(),
        "images": image_coverage(),
        "git": git_activity(since_days),
    }


def bar(done: int, total: int, width: int = 30) -> str:
    if total <= 0:
        return "-" * width
    filled = round(width * done / total)
    return "█" * filled + "░" * (width - filled)


def render(d: dict) -> str:
    L, ch1, t24 = [], d["chapter1_legends"], d["chapter24_tasks"]
    c, img, g = d["content"], d["images"], d["git"]

    L.append(f"# Mythos status — {d['today']}\n")

    L.append("## Chapter 1 legend rework (the active workstream)\n")
    L.append(f"`{bar(ch1['done'], ch1['total'])}`  **{ch1['done']} / {ch1['total']} novellas complete** "
             f"— {ch1['pending']} pending")
    L.append(f"- Words on disk across the 30 legend files: **{ch1['words_written']:,}**")
    L.append(f"- Final-pass tasks: {ch1['final_pass_done']} / {len(ch1['final_pass'])} done")
    if ch1["next_up"]:
        L.append("- Next up: " + "; ".join(ch1["next_up"]))
    if ch1["mismatched"]:
        L.append(f"- ⚠️ Ticked but no file on disk: {', '.join(ch1['mismatched'])}")
    if ch1["written_but_unticked"]:
        L.append(f"- ⚠️ File exists but box unticked: {', '.join(ch1['written_but_unticked'])}")
    L.append("")

    L.append("## Chapters 2–4 master checklist\n")
    L.append(f"`{bar(t24['done'], t24['done'] + t24['pending'])}`  "
             f"**{t24['done']} done / {t24['pending']} pending**")
    if t24["next_task"]:
        L.append(f"- First open task: *{t24['next_task']['stage']}* → {t24['next_task']['task']}")
    for stage, s in t24["stages"].items():
        if s["pending"]:
            L.append(f"  - {stage}: {s['done']} done, {s['pending']} pending")
    if t24["blocked"]:
        L.append(f"- 🚧 Deferred / needs-a-decision: {len(t24['blocked'])} item(s)")
        for b in t24["blocked"][:5]:
            L.append(f"  - {b['task']}")
    L.append("")

    L.append("## Content on disk\n")
    L.append("| Chapter | story.md | legend.md | deep-dives | words |")
    L.append("|---|---:|---:|---:|---:|")
    for num, ch in c["per_chapter"].items():
        L.append(f"| Ch {num} | {ch['story_md']} | {ch['legend_md']} | {ch['deep_dives']} | {ch['words']:,} |")
    L.append(f"\n- Chapter-1 kingdom folders: **{c['ch1_kingdom_dirs']}**")
    L.append(f"- Total prose words tracked: **{c['total_words']:,}**")
    if c["missing_deep_dive"]:
        L.append(f"- Missing `story-deep-dive.md`: {len(c['missing_deep_dive'])} → "
                 + ", ".join(c["missing_deep_dive"][:6])
                 + (" …" if len(c["missing_deep_dive"]) > 6 else ""))
    L.append("")

    L.append("## Images\n")
    by_ch = ", ".join(f"Ch {k}: {v}" for k, v in img["jobs_by_chapter"].items())
    L.append(f"- Declared prompt jobs: **{img['total_jobs']}** ({by_ch})")
    L.append(f"- Ch 1 kingdoms with prompt jobs: {img['ch1_kingdoms_with_jobs']}")
    L.append(f"- PNGs on disk in `media/kingdoms/`: **{img['total_pngs']}** "
             f"in {img['kingdom_dirs_with_media']} kingdom folders")
    L.append("  *(counts only — filenames on disk don't map 1:1 to job ids, so treat this as coverage, not per-job status)*")
    if img["kingdoms_with_no_images"]:
        L.append(f"- Ch 1 kingdoms with no images yet ({len(img['kingdoms_with_no_images'])}): "
                 + ", ".join(img["kingdoms_with_no_images"]))
    L.append("")

    L.append(f"## Activity since {g['since']}\n")
    if g["commit_count"]:
        L.append(f"**{g['commit_count']} commit(s)**"
                 + (f" — {g['shortstat']}" if g["shortstat"] else ""))
        for day in sorted(g["by_day"], reverse=True):
            L.append(f"- **{day}**: " + "; ".join(g["by_day"][day]))
    else:
        L.append("No commits in this window.")
    if g["days_since_last_commit"] is not None:
        L.append(f"- Last commit was {g['days_since_last_commit']} day(s) ago ({g['last_commit_date']}).")
    if g["uncommitted_modified"] or g["uncommitted_untracked"]:
        L.append(f"- Uncommitted: {len(g['uncommitted_modified'])} modified, "
                 f"{len(g['uncommitted_untracked'])} untracked")
        for p in (g["uncommitted_modified"] + g["uncommitted_untracked"])[:8]:
            L.append(f"  - {p}")
    else:
        L.append("- Working tree is clean.")

    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="Mythos project status report")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of markdown")
    ap.add_argument("--since", type=int, default=1,
                    help="git activity window in days (default 1 = since yesterday)")
    args = ap.parse_args()

    data = collect(args.since)
    print(json.dumps(data, indent=2) if args.json else render(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
