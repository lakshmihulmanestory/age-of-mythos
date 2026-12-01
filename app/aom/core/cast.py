"""Proposed cast — the actors named in ``Volume-1-Kingdoms-Index.csv``.

The index has one row per kingdom per chapter, with ``main_actor`` for the hero
and ``main_villain_actor`` for the villain. Photos live in ``media/cast/`` and
``media/cast/credits.csv`` says which file belongs to which name and who must
be credited for it. An actor with no photo is still listed, without a picture.

This is a wish-list: nobody named here has agreed to take part.
"""
from __future__ import annotations

import csv
import re
from functools import lru_cache
from pathlib import Path

from . import config

INDEX = config.REPO_ROOT / "Volume-1-Kingdoms-Index.csv"
CAST_DIR = config.MEDIA_DIR / "cast"
CREDITS = CAST_DIR / "credits.csv"


def _rows(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def _key(name: str) -> str:
    return re.sub(r"\s+", " ", (name or "").strip().lower())


def _chapter_no(label: str) -> int:
    m = re.search(r"Chapter\s+(\d+)", label or "")
    return int(m.group(1)) if m else 0


@lru_cache(maxsize=1)
def _credits() -> dict[str, dict]:
    out = {}
    for r in _rows(CREDITS):
        photo = (r.get("photo_file") or "").strip()
        out[_key(r.get("name_in_index", ""))] = {
            "display": (r.get("wikipedia_page") or "").split(" (")[0].strip(),
            "photo": f"/cast/{photo}" if photo and (CAST_DIR / photo).is_file() else None,
            "licence": (r.get("licence") or "").strip(),
            "photo_by": (r.get("photo_by") or "").strip(),
            "source": (r.get("source_page") or "").strip(),
        }
    return out


def _actor(name: str) -> dict | None:
    name = (name or "").strip()
    if not name:
        return None
    c = _credits().get(_key(name), {})
    return {"name": c.get("display") or name.title(), "photo": c.get("photo"),
            "licence": c.get("licence", ""), "photo_by": c.get("photo_by", ""),
            "source": c.get("source", "")}


@lru_cache(maxsize=1)
def _by_kingdom() -> dict[str, list[dict]]:
    """slug -> [{role, character, chapters:[n], actor:{...}}], merged across chapters."""
    out: dict[str, list[dict]] = {}
    for r in _rows(INDEX):
        slug = (r.get("kingdom_folder") or "").strip()
        ch = _chapter_no(r.get("chapter", ""))
        for role, who, actor in (("hero", r.get("main_character"), r.get("main_actor")),
                                 ("villain", r.get("main_villain"), r.get("main_villain_actor"))):
            a = _actor(actor or "")
            who = (who or "").strip()
            if not a or not who:
                continue
            entries = out.setdefault(slug, [])
            same = next((e for e in entries if e["role"] == role
                         and e["actor"]["name"] == a["name"]
                         and _key(e["character"]).split(" (")[0] == _key(who).split(" (")[0]), None)
            if same:
                if ch not in same["chapters"]:
                    same["chapters"].append(ch)
            else:
                entries.append({"role": role, "character": who, "chapters": [ch], "actor": a})
    return out


def for_kingdom(slug: str) -> list[dict]:
    return _by_kingdom().get(slug, [])


def for_character(slug: str, role: str, name: str, loose: bool = True) -> dict | None:
    """The actor proposed for a character card, matched by name within the kingdom.

    With ``loose``, a kingdom that casts one actor for the role in every chapter
    gives that actor even when the name does not match (canon names on the
    characters page differ from some chapter names). Story cards pass
    ``loose=False`` so a sub-story's own lead is never shown as the kingdom hero.
    """
    n = _key(name)
    entries = [e for e in for_kingdom(slug) if e["role"] == role]
    for test in (lambda k: k == n,
                 lambda k: k.split(" (")[0] == n,
                 lambda k: k.startswith(n) or n in k):
        for e in entries:
            if test(_key(e["character"])):
                return e["actor"]
    if not loose or not n:
        return None
    # no name match, but the kingdom casts one actor for this role in every chapter
    actors = {e["actor"]["name"] for e in entries}
    return entries[0]["actor"] if len(actors) == 1 else None


def portrait(slug: str, role: str, name: str) -> dict:
    """The picture shown for a hero or villain: the proposed actor's photo.

    Returns ``{tile, full, actor, credit}``, or ``{}`` when no actor is named or
    the actor has no photo (the page then shows a placeholder).
    """
    a = for_character(slug, role, name)
    if not a or not a.get("photo"):
        return {}
    credit = ", ".join(x for x in (a.get("photo_by"), a.get("licence")) if x)
    return {"tile": a["photo"], "full": a["photo"], "actor": a["name"],
            "credit": credit, "source": a.get("source", "")}


def photo_path(filename: str) -> Path | None:
    p = CAST_DIR / Path(filename).name
    return p if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"} else None


def reset() -> None:
    _credits.cache_clear()
    _by_kingdom.cache_clear()


def for_story(meta) -> dict:
    """``{hero, villain}`` actors (or None) for a story card, by the story's own names."""
    out = {}
    ch = getattr(meta, "chapter", None)
    for role, who in (("hero", getattr(meta, "hero", None)), ("villain", getattr(meta, "villain", None))):
        if who:
            a = for_character(meta.kingdom_slug, role, who, loose=False)
        elif getattr(meta, "lead", None) and getattr(meta, "kind", "") != "main":
            a = None  # a sub-story with its own lead: not the kingdom's main cast
        else:
            # the story names nobody: use the index row for this kingdom and chapter
            rows = [e for e in for_kingdom(meta.kingdom_slug) if e["role"] == role and ch in e["chapters"]]
            a = rows[0]["actor"] if len(rows) == 1 else None
        out[role] = a if a and a.get("photo") else None
    return out
