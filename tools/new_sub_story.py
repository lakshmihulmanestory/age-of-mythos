#!/usr/bin/env python3
"""Start a new sub-story inside a kingdom (Chapter 1).

A kingdom is the main story. A sub-story is one tale inside it — often one
character's own story. This creates its folder with everything it needs:

    python3 tools/new_sub_story.py vijayanagara-reborn kirthi-raj "Kirthi Raj" --lead "Kirthi Raj"

    <kingdom>/stories/<name>/
        story.md        the story (status: draft — hidden from readers until 'live')
        character.md    the lead character: identity, strengths, weaknesses, weapons
        images/         pictures for this sub-story only

Nothing existing is overwritten.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGIONS = ROOT / "content/volume-1-maha-parva/chapter-1-rise-of-legends/bharatavarsha/regions"

STORY = """---
title: "{title}"
subtitle: "A story of {kingdom_name}"
kind: side            # main = the kingdom's own legend · side = a sub-story
lead: "{lead}"
order: {order}              # position among this kingdom's sub-stories
status: {status}         # draft | handwritten | review | live   (only 'live' can be read on the site)
summary: ""
region: {region}
kingdom: {kingdom}
---

Write the story here.
"""

CHARACTER = """---
name: "{lead}"
role: hero            # hero | villain | ally | elder | guru
title: ""             # the name people give them, if any
identity: ""          # who they are, in one or two lines
strengths: []         # e.g. ["Reads stone by touch", "Never forgets a face"]
weaknesses: []        # e.g. ["Cannot read", "Trusts too quickly"]
weapons: []           # e.g. ["Chisel and mallet — ancient", "Phone camera — modern"]
portrait: ""          # a file name inside images/, e.g. kirthi-raj-portrait.png
---

Notes about this character: family, habits, how they speak, what they want.
"""

README = """{title}
{line}

This folder is ONE sub-story of {kingdom_name}. Everything for it stays here.

  story.md       the story. Change 'status' to 'live' at the top when it is
                 ready to be shown on the website.
  character.md   the lead character: identity, strengths, weaknesses, weapons.
  images/        pictures for this story. Use one in the story by writing
                     ![](images/your-picture.png)
  text/, audio/, handwriting/, kids/   appear when those files are added.
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("kingdom", help="kingdom folder name, e.g. vijayanagara-reborn")
    ap.add_argument("name", help="short folder name for the sub-story, e.g. kirthi-raj")
    ap.add_argument("title", help='display title, e.g. "Kirthi Raj"')
    ap.add_argument("--lead", default="", help="lead character's name")
    ap.add_argument("--status", default="draft", choices=["draft", "handwritten", "review", "live"])
    args = ap.parse_args()

    slug = re.sub(r"[^a-z0-9]+", "-", args.name.lower()).strip("-")
    homes = [d for d in REGIONS.glob(f"*/{args.kingdom}") if d.is_dir()]
    if not homes:
        sys.exit(f"no Chapter 1 kingdom folder named '{args.kingdom}'")
    kingdom = homes[0]
    folder = kingdom / "stories" / slug
    existing = [d for d in (kingdom / "stories").glob("*") if d.is_dir() and d != folder]
    fields = dict(title=args.title, lead=args.lead or args.title, kingdom=args.kingdom,
                  kingdom_name=args.kingdom.replace("-", " ").title(), region=kingdom.parent.name,
                  order=len(existing) + 1, status=args.status, line="=" * len(args.title))
    (folder / "images").mkdir(parents=True, exist_ok=True)
    for name, text in (("story.md", STORY), ("character.md", CHARACTER), ("README.txt", README)):
        path = folder / name
        if path.exists():
            print(f"  kept     {path.relative_to(ROOT)}")
            continue
        path.write_text(text.format(**fields), encoding="utf-8")
        print(f"  created  {path.relative_to(ROOT)}")
    keep = folder / "images" / ".gitkeep"
    keep.touch()
    print(f"\nSub-story folder: {folder.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
