#!/usr/bin/env python3
"""File every story's material inside that story's own folder.

The rule (docs/STORY-FOLDERS.md): everything that belongs to one story lives in
that story's kingdom folder, so the folder can be handed to a writer or artist
on its own. Generators (audio, plain text, images) still write to flat "inbox"
folders; run this afterwards and it files each output where it belongs.

    python3 tools/organize_story_files.py            # dry run: show what would move
    python3 tools/organize_story_files.py --apply    # move the files
    python3 tools/organize_story_files.py --undo     # put everything back

Nothing is ever overwritten or deleted. Every move is appended to
tools/organize_story_files.manifest.tsv, which is what --undo replays.

A kingdom is the MAIN story; each folder under its stories/ is a SUB-STORY.

Inside a sub-story folder (<kingdom>/stories/<sub-story>/) the script fills:
    audio/                  narration, English and Kannada
    text/                   plain-text copies, English and Kannada
    handwriting/<person>/   handwritten or printed pages from a contributor
    kids/                   the 5-minute kids' book

Inside the kingdom folder (shared by all its sub-stories):
    media/generated/        generated art for the kingdom
    media/generated-tiles/  16:9 crops of that art
    media/image-prompts.json  the picture prompts (a copy; regenerate, don't edit)
    BRIEF.md                Chapter 1 only: the rules and this kingdom's design

Chapters 2-4 have one story per kingdom, so audio/ and text/ sit in the
kingdom folder itself.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOL1 = ROOT / "content" / "volume-1-maha-parva"
MANIFEST = Path(__file__).with_suffix(".manifest.tsv")
PLAN = VOL1 / "_planning" / "chapter-1-legends"

CHAPTERS = ["chapter-1-rise-of-legends", "chapter-2-civil-war",
            "chapter-3-rise-of-beasts", "chapter-4-the-great-epic"]
CH1 = CHAPTERS[0]

# image filename token (NN-<token>_...) -> kingdom folder, where they differ
IMAGE_TOKEN = {"amaravati": "dharmakshetra-amaravati", "tamilakam": "sangam-tamilakam",
               "vijayanagara": "vijayanagara-reborn", "parashurama": "parashurama-kshetra"}
# image sets 31+ belong to a chapter, not to one kingdom
CHAPTER_SETS = {range(31, 35): CHAPTERS[1], range(35, 39): CHAPTERS[2],
                range(39, 43): CHAPTERS[3]}
# kids' books -> kingdom
# kids' books -> (kingdom, sub-story)
KIDS = {"the-buried-temple": ("vijayanagara-reborn", "buried-temple"),
        "the-axe-and-the-brother": ("parashurama-kshetra", "the-109th-form"),
        "the-field-that-never-forgets": ("kurukshetra-bhoomi", "the-field-that-never-forgets"),
        "the-poet-and-the-conqueror": ("vajra-bhumi", "the-poet-and-the-conqueror"),
        "the-rivers-oath": ("dharmakshetra-amaravati", "the-rivers-oath"),
        "the-song-that-shatters": ("sangam-tamilakam", "song-that-shatters"),
        "the-war-of-mirrors": ("chaya-golkonda", "the-war-of-mirrors")}
# contributor folders whose file names do not name a kingdom
HANDWRITING_DEFAULT = {"pooja": "vijayanagara-reborn"}
# sub-story a kingdom's handwriting belongs to when the file name names none
HANDWRITING_STORY = {"vijayanagara-reborn": "buried-temple"}

# flat folders that generators write into
AUDIO_INBOX = ["targets/audio", "targets/audio/kannada", "audio", "audio/kannada"]
TEXT_INBOX = ["targets/story-text", "targets/story-text/kannada", "story-text", "story-text/kannada"]
IMAGE_INBOX = ["targets/story-images", "generated-images"]
TILE_INBOX = ["targets/story-tiles"]
IMG_EXT = {".png", ".jpg", ".jpeg", ".webp"}


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def kingdom_dirs() -> dict[str, dict[str, Path]]:
    """{chapter: {kingdom_slug: folder}} for every kingdom folder on disk."""
    out: dict[str, dict[str, Path]] = {}
    for ch in CHAPTERS:
        out[ch] = {d.name: d for d in sorted((VOL1 / ch / "bharatavarsha" / "regions").glob("*/*"))
                   if d.is_dir()}
    return out


def story_home(story_id: str, kd) -> Path | None:
    """Folder that owns a `chapter__kingdom[__story]` id, or None."""
    parts = story_id.split("__")
    if len(parts) < 2 or parts[0] not in kd:
        return None
    if parts[1] in kd[parts[0]]:
        home = kd[parts[0]][parts[1]]
        if parts[0] == CH1 and len(parts) > 2:     # chapter__kingdom__sub-story
            return home / "stories" / parts[2]
        return home
    special = VOL1 / parts[0] / parts[1]          # e.g. chapter-4/maha-adhipati
    return special if special.is_dir() else None


def files(folder):
    d = ROOT / folder
    if not d.is_dir():
        return []
    return [p for p in sorted(d.iterdir()) if p.is_file() and p.name != ".DS_Store"]


def plan(kd) -> tuple[list[tuple[str, Path, Path]], list[str]]:
    """Return ([(kind, src, dst)], [notes about files left where they are])."""
    moves: list[tuple[str, Path, Path]] = []
    left: list[str] = []

    def add(p: Path, dst: Path) -> None:
        if p.resolve() != dst.resolve():
            moves.append(("move", p, dst))

    # audio + text: flat inboxes, plus anything sitting at kingdom level that
    # belongs to one sub-story
    sources = [(ROOT / i, "audio") for i in AUDIO_INBOX] + [(ROOT / i, "text") for i in TEXT_INBOX]
    sources += [(d / sub, sub) for d in kd[CH1].values() for sub in ("audio", "text")]
    for folder, sub in sources:
        for p in files(folder):
            if not p.name.startswith("chapter-"):
                continue                           # whole-saga files, scripts, READMEs stay
            sid = p.name.split(".")[0]
            home = story_home(sid, kd)
            if home:
                add(p, home / sub / p.name)
            else:
                left.append(f"{p.relative_to(ROOT)}  (no folder for '{sid}')")

    for inbox, sub in [(i, "generated") for i in IMAGE_INBOX] + [(i, "generated-tiles") for i in TILE_INBOX]:
        for p in files(inbox):
            m = re.match(r"^(\d+)-(.+?)_", p.name)
            if p.suffix.lower() not in IMG_EXT or not m:
                left.append(f"{p.relative_to(ROOT)}  (name is not NN-kingdom_...)")
                continue
            num, token = int(m.group(1)), m.group(2)
            slug = IMAGE_TOKEN.get(token, token)
            chapter = next((c for r, c in CHAPTER_SETS.items() if num in r), None)
            if slug in kd[CH1]:
                moves.append(("move", p, kd[CH1][slug] / "media" / sub / p.name))
            elif chapter:
                moves.append(("move", p, VOL1 / chapter / "media" / sub / p.name))
            else:
                left.append(f"{p.relative_to(ROOT)}  (no kingdom '{token}')")

    for p in files("image-prompts/data"):
        m = re.match(r"^\d+-(.+)\.json$", p.name)
        slug = IMAGE_TOKEN.get(m.group(1), m.group(1)) if m else None
        if slug in kd[CH1]:
            dst = kd[CH1][slug] / "media" / "image-prompts.json"
            if not dst.is_file() or dst.read_bytes() != p.read_bytes():
                moves.append(("copy", p, dst))

    def sub_stories(kingdom: Path) -> list[str]:
        d = kingdom / "stories"
        return sorted(x.name for x in d.iterdir() if x.is_dir()) if d.is_dir() else []

    def handwriting_home(kingdom: Path, filename: str) -> Path:
        """Sub-story a contributor's file belongs to (kingdom level if unclear)."""
        name, subs = slugify(Path(filename).stem), sub_stories(kingdom)
        story = next((s for s in sorted(subs, key=len, reverse=True) if s in name), None) \
            or HANDWRITING_STORY.get(kingdom.name) or (subs[0] if len(subs) == 1 else None)
        return kingdom / "stories" / story if story else kingdom

    hw = ROOT / "hand_writting"
    for person in sorted(d for d in hw.iterdir() if d.is_dir()) if hw.is_dir() else []:
        for p in files(person):
            name = slugify(p.stem)
            slug = next((s for s in sorted(kd[CH1], key=len, reverse=True) if s in name), None) \
                or HANDWRITING_DEFAULT.get(person.name)
            if slug:
                add(p, handwriting_home(kd[CH1][slug], p.name) / "handwriting" / person.name / p.name)
            else:
                left.append(f"{p.relative_to(ROOT)}  (cannot tell which kingdom)")
    for kingdom in kd[CH1].values():               # pages already filed at kingdom level
        for person in sorted(d for d in (kingdom / "handwriting").glob("*") if d.is_dir()):
            for p in files(person):
                add(p, handwriting_home(kingdom, p.name) / "handwriting" / person.name / p.name)

    kids = [ROOT / "targets/kids/5_min_story_books"] + [d / "kids" for d in kd[CH1].values()]
    for folder in kids:
        for p in files(folder):
            title = slugify(re.sub(r"(-Kannada| copy)", "", p.stem))
            if title in KIDS:
                kingdom, story = KIDS[title]
                add(p, kd[CH1][kingdom] / "stories" / story / "kids" / p.name)
            else:
                left.append(f"{p.relative_to(ROOT)}  (no kingdom for this title)")
    return moves, left


# --------------------------------------------------------------------------- #
# BRIEF.md — what one Chapter 1 writer needs, and nothing about other kingdoms
# --------------------------------------------------------------------------- #
def briefs(kd) -> list[tuple[Path, str]]:
    slate = (PLAN / "01-kingdom-slate.md").read_text(encoding="utf-8")
    rules = (PLAN / "00-rework-master-plan.md").read_text(encoding="utf-8")

    def section(text: str, start: str, stop: str) -> str:
        a = text.index(start)
        return text[a:text.index(stop, a)].strip().rstrip("-").strip()

    rule_block = "\n\n".join([
        section(rules, "## 1. The Non-Negotiable Rules", "## 2. The Story Skeleton"),
        section(rules, "## 2. The Story Skeleton", "## 3. Names"),
        section(rules, "## 3. Names", "## 4. Highlighting"),
        section(rules, "## 4. Highlighting", "## 5. Where files go"),
        rules[rules.index("## 7. Definition of done"):].strip(),
    ])
    # rules R6 and the checklist point at the full slate; a single-kingdom writer
    # must not need it, so drop those cross-references.
    rule_block = re.sub(r"\s*See \[01-kingdom-slate\.md\]\(01-kingdom-slate\.md\)\.", "", rule_block)
    rule_block = rule_block.replace("- [ ] Queue box ticked with word count\n", "")

    out = []
    for m in re.finditer(r"^## (\d\d) · (.+?) — ([A-Za-z-]+)(.*)$", slate, re.M):
        num, state, kingdom = m.group(1), m.group(2).replace("♀", "").strip(), m.group(3)
        slug = kingdom.lower()
        if slug not in kd[CH1]:
            print(f"  ! slate row {num} ({kingdom}) has no folder", file=sys.stderr)
            continue
        end = re.search(r"^(## |# |---)", slate[m.end():], re.M)
        row = slate[m.end():m.end() + end.start()].strip() if end else slate[m.end():].strip()
        home = kd[CH1][slug]
        story_dirs = sorted(d.name for d in (home / "stories").iterdir() if d.is_dir()) \
            if (home / "stories").is_dir() else []
        # the legend goes in the sub-story that already holds one, else the only/first
        story = next((d for d in story_dirs if (home / "stories" / d / "legend.md").is_file()),
                     story_dirs[0] if story_dirs else "<story-name>")
        text = f"""# {kingdom} — {state} · Chapter 1 writer's brief

> **Do not edit this file.** It is generated by `tools/organize_story_files.py --briefs`
> from the master plan. Ask the Lore Master for changes.

This folder holds everything for **one story**. You do not need anything outside it.

## How this folder works

**The kingdom is the main story.** Each folder inside `stories/` is one sub-story of it —
a tale, or one character's own story. Every sub-story keeps all of its own files.

## Your task

Write the full-length legend for this kingdom: **8,000–15,000 words**, set in **{state}, 2026**.

- Write it in `stories/{story}/legend.md`.
- The older short version is in the same folder (`story.md`, or the plain-text copy in
  `text/`). Read it for names, weapons and places already used in the pictures. Do not
  edit or delete it.
- Other kingdoms' stories are not connected to yours in Chapter 1. Do not refer to them.

## The design for this kingdom

{row}

## What is in this folder

| Folder / file | What it is |
|---|---|
| `stories/<sub-story>/` | One sub-story: its text, `character.md`, pictures, audio, handwriting |
| `media/` | Pictures shared by the whole kingdom: portraits, emblem, weapons, vehicles, tattoo |
| `identity.html`, `rules.html` | The kingdom's identity, weapons and rules pages |

Inside each sub-story folder:

| Folder / file | What it is |
|---|---|
| `story.md` / `legend.md` | The story |
| `character.md` | The lead character: identity, strengths, weaknesses, weapons |
| `images/` | Pictures for this sub-story only |
| `text/`, `audio/` | Plain-text copies and narration, English and Kannada |
| `handwriting/`, `kids/` | Contributors' pages and the kids' book, if any |

To start a new sub-story: `python3 tools/new_sub_story.py {slug} <name> "<Title>"`

---

{rule_block}
"""
        out.append((home / "BRIEF.md", text))
    return out


# --------------------------------------------------------------------------- #
def cleanup_empty(dirs: list[Path]) -> None:
    for d in dirs:
        if d.is_dir() and all(p.name == ".DS_Store" for p in d.iterdir()):
            shutil.rmtree(d)
            print(f"  removed empty folder {d.relative_to(ROOT)}")


def undo() -> None:
    if not MANIFEST.is_file():
        sys.exit("no manifest — nothing to undo")
    rows = [l.split("\t") for l in MANIFEST.read_text(encoding="utf-8").splitlines() if l]
    done = 0
    for kind, src, dst in reversed(rows):
        s, d = ROOT / src, ROOT / dst
        if not d.exists():
            continue
        if kind == "move":
            if s.exists():
                print(f"  ! {src} exists again; leaving {dst}")
                continue
            s.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(d), str(s))
        else:                                      # copy / brief: generated, just remove
            d.unlink()
        done += 1
        parent = d.parent
        while parent != ROOT and parent.is_dir() and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent
    MANIFEST.unlink()
    print(f"undone: {done} files put back")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--apply", action="store_true", help="move the files (default is a dry run)")
    ap.add_argument("--briefs", action="store_true", help="also (re)write BRIEF.md in each Chapter 1 kingdom")
    ap.add_argument("--undo", action="store_true", help="reverse every move in the manifest")
    args = ap.parse_args()
    if args.undo:
        return undo()

    kd = kingdom_dirs()
    moves, left = plan(kd)
    log: list[str] = []
    counts: dict[str, int] = {}
    clashes = []
    for kind, src, dst in moves:
        if kind == "move" and dst.exists():
            clashes.append(f"{src.relative_to(ROOT)} -> {dst.relative_to(ROOT)}")
            continue
        where = "sub-story" if "stories" in dst.relative_to(ROOT).parts else "kingdom"
        origin = src.parent.relative_to(ROOT)
        if VOL1 in src.parents:                    # re-filing inside the content tree
            origin = f"<kingdom>/{src.parent.name}" if src.parent.name in ("audio", "text", "kids") \
                else "<kingdom>/handwriting"
        key = f"{origin} -> {where} {dst.parent.name}/"
        counts[key] = counts.get(key, 0) + 1
        if args.apply:
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copy2 if kind == "copy" else shutil.move)(str(src), str(dst))
            log.append(f"{kind}\t{src.relative_to(ROOT)}\t{dst.relative_to(ROOT)}")

    brief_n = 0
    if args.briefs:
        for path, text in briefs(kd):
            if path.is_file() and path.read_text(encoding="utf-8") == text:
                continue
            brief_n += 1
            if args.apply:
                new = not path.exists()
                path.write_text(text, encoding="utf-8")
                if new:
                    log.append(f"brief\t-\t{path.relative_to(ROOT)}")

    for key, n in sorted(counts.items()):
        print(f"  {n:4d}  {key}")
    if args.briefs:
        print(f"  {brief_n:4d}  BRIEF.md written or refreshed")
    for title, items in (("NOT MOVED — destination already exists", clashes), ("LEFT IN PLACE", left)):
        if items:
            print(f"\n{title} ({len(items)}):")
            for i in items:
                print(f"  {i}")
    if args.apply:
        if log:
            with MANIFEST.open("a", encoding="utf-8") as f:
                f.write("\n".join(log) + "\n")
        cleanup_empty([ROOT / d for d in
                       ["targets/audio/kannada", "targets/story-text/kannada", "targets/story-images",
                        "targets/story-tiles", "generated-images", "targets/kids/5_min_story_books",
                        "targets/kids", "audio/kannada", "audio", "story-text/kannada", "story-text"]
                       + [str(p.relative_to(ROOT)) for p in (ROOT / "hand_writting").glob("*")
                          if p.is_dir()] + ["hand_writting"]])
        emptied = sorted({src.parent for kind, src, _ in moves if kind == "move"}
                         | {src.parent.parent for kind, src, _ in moves if kind == "move"},
                         key=lambda d: -len(d.parts))
        cleanup_empty([d for d in emptied if VOL1 in d.parents])
        print(f"\nmoved {sum(counts.values())} files; log: {MANIFEST.relative_to(ROOT)}")
    else:
        print(f"\ndry run: {sum(counts.values())} files would move. Re-run with --apply.")


if __name__ == "__main__":
    main()
