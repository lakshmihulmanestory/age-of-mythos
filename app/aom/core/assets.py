"""Resolve on-disk media (images / audio) for stories and kingdoms.

Keeps all filesystem knowledge in one place so the web routes stay thin.
"""
from __future__ import annotations

from pathlib import Path

from aom.core import config

_IMG_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg")
_VID_EXT = (".mp4", ".webm", ".ogg", ".mov")


def story_images(story_dir: Path) -> list[str]:
    """Image file names inside a story's ``images/`` folder, sorted."""
    img_dir = story_dir / "images"
    if not img_dir.is_dir():
        return []
    return sorted(p.name for p in img_dir.iterdir()
                  if p.suffix.lower() in _IMG_EXT + _VID_EXT)


def story_asset_path(story_dir: Path, filename: str) -> Path | None:
    """Safe lookup of a single asset within a story's ``images/`` folder."""
    base = (story_dir / "images").resolve()
    target = (base / filename).resolve()
    if base in target.parents and target.is_file():
        return target
    return None


def character_sheet(story_dir: Path | None) -> dict | None:
    """A sub-story's ``character.md``: the lead's identity, strengths, weaknesses
    and weapons. Returns None when the file is missing or has no name."""
    if story_dir is None or not (story_dir / "character.md").is_file():
        return None
    import frontmatter
    try:
        post = frontmatter.load(story_dir / "character.md")
    except Exception:
        return None
    m = post.metadata

    def items(key: str) -> list[str]:
        v = m.get(key) or []
        v = [v] if isinstance(v, str) else v
        return [str(x).strip() for x in v if str(x).strip()]

    name = str(m.get("name") or "").strip()
    if not name:
        return None
    notes = post.content.strip()
    if notes.startswith("Notes about this character:"):   # untouched template text
        notes = ""
    return {
        "name": name, "role": str(m.get("role") or "hero").strip(),
        "title": str(m.get("title") or "").strip(),
        "identity": str(m.get("identity") or "").strip(),
        "strengths": items("strengths"), "weaknesses": items("weaknesses"),
        "weapons": items("weapons"), "portrait": str(m.get("portrait") or "").strip(),
        "notes": notes,
    }


def volume_map_url(vol_num: int) -> str | None:
    """Served URL of the continent map art for a volume, if the file exists."""
    stem = config.VOL_MAP.get(vol_num)
    if not stem:
        return None
    for ext in _IMG_EXT:
        if (config.MAPS_DIR / f"{stem}{ext}").is_file():
            return f"/media/maps/{stem}{ext}"
    return None


def chapter_cover_url(chapter_num: int) -> str | None:
    """Served URL of a chapter's cover art from ``media/volumes/``.

    The cover files are named ``volume-<chapter>-<title>.png`` (the first four
    covers belong to Volume I's four chapters). We glob by the leading number so
    a stray filename typo (e.g. ``volume-4-1he-great-epic.png``) still resolves.
    """
    if not config.VOL_COVERS_DIR.is_dir():
        return None
    for p in sorted(config.VOL_COVERS_DIR.glob(f"volume-{chapter_num}-*")):
        if p.suffix.lower() in _IMG_EXT:
            return f"/media/volumes/{p.name}"
    return None


# Story files that live inside the story's own folder (docs/STORY-FOLDERS.md):
#   <kingdom>/audio/<story-id>.m4a | .kn.mp3      <kingdom>/text/<story-id>.txt | .kn.txt
# Indexed once by file name, because story ids are unique across the whole tree.
_story_files: dict[str, dict[str, Path]] = {}


def reset_index() -> None:
    """Forget the in-folder file index (called when the catalog rebuilds)."""
    _story_files.clear()


def story_files(sub: str) -> dict[str, Path]:
    """``{file name: path}`` for every ``content/**/<sub>/chapter-*`` file."""
    if sub not in _story_files:
        _story_files[sub] = {
            p.name: p for p in sorted(config.CONTENT_DIR.glob(f"**/{sub}/chapter-*"))
            if p.is_file()}
    return _story_files[sub]


def story_audio_path(filename: str) -> Path | None:
    """On-disk path of an in-folder narration file, by file name."""
    return story_files("audio").get(filename)


def _first_existing(candidates: list[tuple]) -> str | None:
    """candidates: list of (path, served_url). Return the first url that exists."""
    for path, url in candidates:
        if path.is_file():
            return url
    return None


def find_audio_en(story_id: str) -> str | None:
    """English narration URL for a story, if any exists."""
    short = "__".join(story_id.split("__")[:2])
    in_folder = story_files("audio")
    for base in (story_id, short):     # the story's own audio/ folder comes first
        for ext in (".m4a", ".mp3"):
            if f"{base}{ext}" in in_folder:
                return f"/story-audio/{base}{ext}"
    cands: list[tuple] = []
    for ext in (".m4a", ".mp3"):
        cands.append((config.AUDIO_DIR / f"{story_id}{ext}", f"/media/audio/{story_id}{ext}"))
        cands.append((config.AUDIO_DIR / "story-text" / f"{story_id}{ext}",
                      f"/media/audio/story-text/{story_id}{ext}"))
    for ext in (".m4a", ".mp3"):  # chapter 2+ narration is keyed by chapter__kingdom
        cands.append((config.AUDIO_DIR / "story-text" / f"{short}{ext}",
                      f"/media/audio/story-text/{short}{ext}"))
    return _first_existing(cands)


def find_audio_kn(story_id: str) -> str | None:
    """Kannada narration URL for a story, if any exists."""
    short = "__".join(story_id.split("__")[:2])
    in_folder = story_files("audio")
    for base in (story_id, short):
        if f"{base}.kn.mp3" in in_folder:
            return f"/story-audio/{base}.kn.mp3"
    cands = [
        (config.AUDIO_DIR / "kannada" / f"{story_id}.kn.mp3",
         f"/media/audio/kannada/{story_id}.kn.mp3"),
        (config.AUDIO_DIR / "kannada" / f"{short}.kn.mp3",
         f"/media/audio/kannada/{short}.kn.mp3"),
    ]
    return _first_existing(cands)


def find_audio(story_id: str) -> str | None:
    """Primary (English) narration URL — kept for convenience / has_audio checks."""
    return find_audio_en(story_id) or find_audio_kn(story_id)


def find_story_text_kn(story_id: str, story_dir: Path | None) -> Path | None:
    """Kannada prose source for a story, if one has been provided.

    Mirrors the audio convention: a translation may live beside the English
    ``story.md`` (as ``story.kn.md``), in the kingdom's own ``text/`` folder, or
    in the old flat ``targets/story-text/kannada/``, keyed by full story id or
    the ``chapter__kingdom`` short id.
    """
    short = "__".join(story_id.split("__")[:2])
    cands: list[Path] = []
    if story_dir is not None and story_dir.is_dir():
        cands += [story_dir / "story.kn.md", story_dir / "story-kn.md"]
    in_folder = story_files("text")
    for base in (story_id, short):
        for ext in (".kn.txt", ".kn.md"):
            if f"{base}{ext}" in in_folder:
                cands.append(in_folder[f"{base}{ext}"])
    kn_dir = config.STORY_TEXT_DIR / "kannada"
    for base in (story_id, short):
        cands += [kn_dir / f"{base}.kn.txt", kn_dir / f"{base}.kn.md"]
    for p in cands:
        if p.is_file():
            return p
    return None


def find_audio_tracks(story_id: str) -> list[dict]:
    """All narration tracks for a story, English first then Kannada."""
    tracks: list[dict] = []
    en = find_audio_en(story_id)
    if en:
        tracks.append({"lang": "en", "label": "English", "url": en})
    kn = find_audio_kn(story_id)
    if kn:
        tracks.append({"lang": "kn", "label": "ಕನ್ನಡ", "url": kn})
    return tracks
