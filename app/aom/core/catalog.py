"""Assemble the whole story world into one in-memory :class:`Catalog`.

Source of truth is the filesystem at the repo root. Nothing here writes; the
catalog is built once, cached, and rebuildable via :meth:`Catalog.reload` so a
writer can edit a ``story.md`` on disk and just refresh the page.
"""
from __future__ import annotations

import csv
import re
import threading
from pathlib import Path
from typing import Optional

import frontmatter
import json5

from aom.core import assets, config
from aom.core.markdown import render
from aom.core.models import (
    AudioTrack, Chapter, Character, Kingdom, Story, Vehicle, Volume, Weapon,
)
from aom.core.config import kingdom_slug_from_name, slugify


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _extract_array_literal(text: str, anchor: str) -> str:
    """Extract the ``[...]`` literal that follows ``anchor`` in JS source,
    balancing brackets while ignoring those inside strings."""
    start = text.find(anchor)
    if start == -1:
        raise ValueError(f"anchor {anchor!r} not found")
    i = text.find("[", start)
    depth, in_str, quote, esc = 0, False, "", False
    for j in range(i, len(text)):
        c = text[j]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == quote:
                in_str = False
            continue
        if c in "'\"":
            in_str, quote = True, c
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    raise ValueError("unbalanced array literal")


_TYPE_ALIASES = {"env": "environment", "people": "crowd", "char": "hero",
                 "characters": "hero", "story": "scene", "guru": "ally"}
_KNOWN_TYPES = {"hero", "villain", "ally", "animal", "environment", "scene", "relic",
                "weapon", "crowd", "operative"} | set(_TYPE_ALIASES)


def _image_type(name: str) -> str:
    """Infer an art type from a filename in either naming convention."""
    m = re.match(r"^\d+-.+?_([a-z]+)_", name)  # NN-token_<type>_desc.png
    if m:
        return m.group(1)
    parts = re.split(r"[-_]", name.rsplit(".", 1)[0].lower())
    prefix = parts[0]                                                 # <type>-desc.png
    if prefix not in _KNOWN_TYPES and len(parts) > 1 and parts[1] in _KNOWN_TYPES:
        prefix = parts[1]                                             # <state>-<type>-desc.png
    return _TYPE_ALIASES.get(prefix, prefix or "misc")


def _csv_rows(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# --------------------------------------------------------------------------- #
# catalog
# --------------------------------------------------------------------------- #
class Catalog:
    def __init__(self) -> None:
        self.kingdoms: dict[str, Kingdom] = {}          # by slug
        self.kingdom_by_id: dict[str, Kingdom] = {}     # by state id
        self.characters: dict[str, Character] = {}
        self.stories: dict[str, Story] = {}
        self.volumes: list[Volume] = []
        self.spine: list[str] = []                       # ordered story ids
        self._story_dirs: dict[str, Path] = {}           # story_id -> folder/file
        self._story_folders: dict[str, Path] = {}        # story_id -> sub-story folder
        self._story_md: dict[str, Path] = {}             # story_id -> story.md / legend.md
        self._bodies: dict[str, Story] = {}              # lazy body cache
        self.kingdom_media_dirs: dict[str, Path] = {}    # slug -> content media/kingdoms dir
        self.kingdom_tile_dirs: dict[str, Path] = {}     # slug -> content media/tiles dir
        self.kingdom_media_roots: dict[str, Path] = {}   # slug -> content media/ root
        self.kingdom_generated_dirs: dict[str, Path] = {}       # slug -> media/generated
        self.kingdom_generated_tile_dirs: dict[str, Path] = {}  # slug -> media/generated-tiles
        assets.reset_index()
        from . import cast
        cast.reset()
        self.build()

    # -- build ------------------------------------------------------------- #
    def build(self) -> None:
        self._load_kingdoms()
        self._load_characters()
        self._load_stories()
        self._load_images()
        self._build_volumes()

    def reload(self) -> None:
        self.__init__()  # cheap: a few hundred files

    def _load_kingdoms(self) -> None:
        if not config.KINGDOM_IDENTITY_JS.is_file():
            return
        text = config.KINGDOM_IDENTITY_JS.read_text(encoding="utf-8")
        try:
            data = json5.loads(_extract_array_literal(text, "KINGDOM_IDENTITY"))
        except Exception:
            data = []
        for row in data:
            name = row.get("kingdomName") or row.get("state") or row.get("id", "")
            slug = kingdom_slug_from_name(name)
            k = Kingdom(
                id=row.get("id", slug),
                slug=slug,
                name=name,
                state=row.get("state"),
                region=row.get("region"),
                theme=row.get("theme"),
                landscape=row.get("landscape"),
                color_primary=(row.get("colors") or {}).get("primary"),
                color_secondary=(row.get("colors") or {}).get("secondary"),
                emblem=row.get("emblem"),
                culture=row.get("culture"),
                food=row.get("food") or [],
                raw=row,
            )
            self.kingdoms[slug] = k
            self.kingdom_by_id[k.id] = k

    def _ensure_kingdom(self, slug: str, *, state_id: str = "",
                        name: str = "", region: str = "") -> Kingdom:
        if slug in self.kingdoms:
            return self.kingdoms[slug]
        k = Kingdom(id=state_id or slug, slug=slug,
                    name=name or slug.replace("-", " ").title(), region=region or None)
        self.kingdoms[slug] = k
        if k.id not in self.kingdom_by_id:
            self.kingdom_by_id[k.id] = k
        return k

    def _load_characters(self) -> None:
        for row in _csv_rows(config.DATA_DIR / "heroes.csv"):
            self._add_character(row, role="hero")
        for row in _csv_rows(config.DATA_DIR / "villains.csv"):
            self._add_character(row, role="villain")

    def _add_character(self, row: dict, role: str) -> None:
        sid = row.get("id")
        if not sid:
            return
        name = row.get(f"{role}_name") or row.get("hero_name") or sid
        cid = f"{sid}-{role}"
        weapons, vehicles = [], []
        if role == "hero":
            if row.get("ancient_weapon_name"):
                weapons.append(Weapon(name=row["ancient_weapon_name"],
                                      type=row.get("ancient_weapon_type"),
                                      ability=row.get("ancient_weapon_ability"), era="ancient"))
            if row.get("modern_weapon_name"):
                weapons.append(Weapon(name=row["modern_weapon_name"],
                                      type=row.get("modern_weapon_type"),
                                      ability=row.get("modern_weapon_ability"), era="modern"))
            if row.get("ancient_vehicle_name"):
                vehicles.append(Vehicle(name=row["ancient_vehicle_name"],
                                        description=row.get("ancient_vehicle_description"), era="ancient"))
            if row.get("modern_vehicle_name"):
                vehicles.append(Vehicle(name=row["modern_vehicle_name"],
                                        description=row.get("modern_vehicle_description"), era="modern"))
            deity = row.get("primary_deity")
            echo = row.get("mb_primary")
            motivation = row.get("kingdom_theme")
        else:
            if row.get("ancient_weapon_name"):
                weapons.append(Weapon(name=row["ancient_weapon_name"],
                                      ability=row.get("ancient_weapon_ability"), era="ancient"))
            if row.get("modern_weapon_name"):
                weapons.append(Weapon(name=row["modern_weapon_name"],
                                      ability=row.get("modern_weapon_ability"), era="modern"))
            if row.get("ancient_vehicle_name"):
                vehicles.append(Vehicle(name=row["ancient_vehicle_name"],
                                        description=row.get("ancient_vehicle_description"), era="ancient"))
            if row.get("modern_vehicle_name"):
                vehicles.append(Vehicle(name=row["modern_vehicle_name"],
                                        description=row.get("modern_vehicle_description"), era="modern"))
            deity = row.get("dark_deity")
            echo = row.get("mb_villain_parallel")
            motivation = row.get("villain_motivation")

        kingdom = self.kingdom_by_id.get(sid)
        kingdom_slug = kingdom.slug if kingdom else kingdom_slug_from_name(row.get("kingdom_name", sid))
        tags = [t.strip() for t in (row.get("tags") or "").split("@") if t.strip()]

        char = Character(
            id=cid, name=name, title=row.get(f"{role}_title"), role=role,
            gender=row.get("gender"), kingdom_id=sid, kingdom_slug=kingdom_slug,
            region=row.get("region"), sacred_animal=row.get("sacred_animal"),
            sacred_bird=row.get("sacred_bird"), deity=deity, mahabharata_echo=echo,
            motivation=motivation, weapons=weapons, vehicles=vehicles, tags=tags, raw=row,
        )
        self.characters[cid] = char
        k = self._ensure_kingdom(kingdom_slug, state_id=sid,
                                 name=row.get("kingdom_name", ""), region=row.get("region", ""))
        (k.heroes if role == "hero" else k.villains).append(cid)

    def _load_stories(self) -> None:
        for path in sorted(config.CONTENT_DIR.glob("**/stories/*/story.md")):
            self._add_story_md(path)
        # a sub-story may keep its text in legend.md instead (full-length legends)
        for path in sorted(config.CONTENT_DIR.glob("**/stories/*/legend.md")):
            if not (path.parent / "story.md").is_file():
                self._add_story_md(path)
        # Fill gaps from plain-text sources (chapters 2-4, one file per story:
        # chapter__kingdom[__story].txt). They live in each kingdom's own text/
        # folder; the old flat targets/story-text/ is still read as a fallback.
        in_folder = [p for n, p in sorted(assets.story_files("text").items())
                     if n.endswith(".txt") and not n.endswith(".kn.txt")]
        flat = sorted(config.STORY_TEXT_DIR.glob("chapter-*__*.txt"))
        for path in in_folder + flat:
            sid = path.stem
            if sid not in self.stories:
                self._add_story_txt(path, sid)

    def _vol_from_path(self, path: Path) -> int:
        for part in path.parts:
            if part in config.SLUG_VOL:
                return config.SLUG_VOL[part]
        return 1

    def _add_story_md(self, path: Path) -> None:
        try:
            post = frontmatter.load(path)
        except Exception:
            return
        meta = post.metadata
        story_slug = path.parent.name
        # path: .../<chapter-slug>/.../<region>/<kingdom-slug>/stories/<story-slug>/story.md
        parts = path.parts
        chapter_slug = next((p for p in parts if p in config.CHAPTER_SLUG_NUM),
                            "chapter-1-rise-of-legends")
        kingdom_slug = path.parents[2].name  # .../<kingdom>/stories/<story>/story.md
        chapter = config.CHAPTER_SLUG_NUM.get(chapter_slug, 1)
        volume = self._vol_from_path(path)
        sid = f"{chapter_slug}__{kingdom_slug}__{story_slug}"
        title = meta.get("title", story_slug.replace("-", " ").title())
        sheet = assets.character_sheet(path.parent)
        lead = meta.get("lead") or (sheet or {}).get("name")
        status = str(meta.get("status") or "live").strip().lower()
        if status not in config.LIVE_STATUSES and not config.SHOW_DRAFTS:
            # still being written: listed on the kingdom page, not readable yet
            k = self._ensure_kingdom(kingdom_slug, region=meta.get("region", ""))
            k.upcoming.append({"title": title, "lead": lead, "status": status,
                               "summary": meta.get("summary") or "",
                               "order": int(meta.get("order") or 100)})
            k.upcoming.sort(key=lambda u: (u["order"], u["title"]))
            return
        story = Story(
            id=sid, title=title, kind=str(meta.get("kind") or "side"), lead=lead,
            summary=meta.get("summary") or None, order=int(meta.get("order") or 100),
            character=sheet, status=status,
            subtitle=meta.get("subtitle"), motto=meta.get("motto"),
            context=meta.get("context"), volume=volume, chapter=chapter,
            region=meta.get("region"), kingdom_slug=kingdom_slug, story_slug=story_slug,
            hero=meta.get("hero"), villain=meta.get("villain"), source="story.md",
            image_count=len(assets.story_images(path.parent)),
            has_audio=assets.find_audio(sid) is not None,
        )
        self.stories[sid] = story
        self._story_dirs[sid] = path.parent
        self._story_folders[sid] = path.parent
        self._story_md[sid] = path
        k = self._ensure_kingdom(kingdom_slug, region=meta.get("region", ""))
        if sid not in k.story_ids:
            k.story_ids.append(sid)

    def _add_story_txt(self, path: Path, sid: str) -> None:
        parts = sid.split("__")
        chapter_slug = parts[0]
        kingdom_slug = parts[1] if len(parts) > 1 else ""
        story_slug = parts[2] if len(parts) > 2 else kingdom_slug
        chapter = config.CHAPTER_SLUG_NUM.get(chapter_slug, 1)
        k = self.kingdoms.get(kingdom_slug)
        first = path.read_text(encoding="utf-8", errors="ignore").lstrip().split("\n", 1)[0].strip()
        if first.startswith("#"):
            title = first.lstrip("# ").strip()
        elif k:
            import re
            title = re.split(r"\s+[—–-]\s+", k.name, maxsplit=1)[0]
        elif first and len(first) <= 80 and not first.endswith((".", ",", "!", "?", ";", ":")):
            title = first
        else:
            title = (story_slug or kingdom_slug).replace("-", " ").title()
        region = k.region if k else None
        # a plain-text story filed in <kingdom>/stories/<sub-story>/text/ still
        # belongs to that sub-story folder (its character.md, images/ …)
        folder = path.parent.parent if (path.parent.name == "text"
                                        and path.parent.parent.parent.name == "stories") else None
        sheet = assets.character_sheet(folder)
        if folder:
            self._story_folders[sid] = folder
        story = Story(
            character=sheet, lead=(sheet or {}).get("name"),
            id=sid, title=title, subtitle=(k.theme if k else None),
            volume=1, chapter=chapter, region=region,
            kingdom_slug=kingdom_slug, story_slug=story_slug or kingdom_slug,
            source="story-text", has_audio=assets.find_audio(sid) is not None,
        )
        self.stories[sid] = story
        self._story_dirs[sid] = path
        kk = self._ensure_kingdom(kingdom_slug, region=region or "")
        if sid not in kk.story_ids:
            kk.story_ids.append(sid)

    def _match_kingdom(self, token: str) -> Optional[Kingdom]:
        """Best-effort match of an image filename token to a kingdom slug."""
        if token in self.kingdoms:
            return self.kingdoms[token]
        cands = [k for k in self.kingdoms.values()
                 if token in k.slug or k.slug in token
                 or token in slugify(k.state or "") or token in slugify(k.name)]
        return max(cands, key=lambda k: len(k.slug)) if cands else None

    def _load_images(self) -> None:
        """Attach art to kingdoms, preferring each kingdom's own media folder.

        A kingdom keeps its curated art in ``<kingdom>/media/kingdoms/`` inside
        the content tree; those are used first. Only kingdoms with no such art
        fall back to the kingdom's own ``media/generated/`` art. Files follow either
        ``NN-<token>_<type>_<desc>.png`` or a freeform ``<type>-<desc>.png`` name.
        """
        _IMG_EXT = (".png", ".jpg", ".jpeg", ".webp")

        # 1) per-kingdom content art: <kingdom-slug>/media/kingdoms/*
        for mdir in sorted(config.CONTENT_DIR.glob("**/media/kingdoms")):
            slug = mdir.parent.parent.name  # .../<slug>/media/kingdoms
            k = self.kingdoms.get(slug) or self._match_kingdom(slug)
            if not k:
                continue
            self.kingdom_media_dirs[k.slug] = mdir
            for p in sorted(mdir.iterdir()):
                if p.suffix.lower() not in _IMG_EXT:
                    continue
                url = f"/kingdom-media/{k.slug}/{p.name}"
                k.images.append(url)
                k.images_by_type.setdefault(_image_type(p.name), []).append(url)

        # 1b) per-kingdom 16:9 face-framed tile crops: <kingdom>/media/tiles/*
        for tdir in sorted(config.CONTENT_DIR.glob("**/media/tiles")):
            slug = tdir.parent.parent.name  # .../<slug>/media/tiles
            k = self.kingdoms.get(slug) or self._match_kingdom(slug)
            if not k:
                continue
            self.kingdom_tile_dirs[k.slug] = tdir
            for p in sorted(tdir.iterdir()):
                if p.suffix.lower() not in _IMG_EXT:
                    continue
                url = f"/kingdom-tile/{k.slug}/{p.name}"
                k.tiles.append(url)
                k.tiles_by_type.setdefault(_image_type(p.name), []).append(url)

        # 1c) curated reference art: emblem / weapons / vehicles / tattoo folders
        #     that sit beside media/kingdoms inside each kingdom's media/ root.
        def _era(name: str) -> str:
            n = name.lower()
            return "modern" if "modern" in n else ("ancient" if "ancient" in n else "")

        def _pretty(name: str, drop: str) -> str:
            stem = name.rsplit(".", 1)[0]
            stem = re.sub(r"^[a-z]+-", "", stem)          # strip state prefix
            stem = re.sub(rf"-?{drop}-?", "-", stem)      # strip 'weapon'/'vehicle'
            stem = re.sub(r"-(ancient|modern|mk-?ii|mk-?i)\b", "", stem)
            return stem.replace("-", " ").strip().title()

        def _imgs(d: Path) -> list[Path]:
            return ([p for p in sorted(d.iterdir()) if p.suffix.lower() in _IMG_EXT]
                    if d.is_dir() else [])

        for mroot in sorted(config.CONTENT_DIR.glob("**/media")):
            slug = mroot.parent.name  # .../<slug>/media
            k = self.kingdoms.get(slug) or self._match_kingdom(slug)
            if not k:
                continue
            emb = _imgs(mroot / "emblem")
            wpn = _imgs(mroot / "weapons")
            veh = _imgs(mroot / "vehicles")
            tat = _imgs(mroot / "tattoo")
            god = _imgs(mroot / "god")
            if not (emb or wpn or veh or tat or god):
                continue  # empty per-chapter media root (chapters 2-4)
            if k.slug in self.kingdom_media_roots:
                continue  # first chapter that actually has art wins
            self.kingdom_media_roots[k.slug] = mroot
            art = lambda sub, p: f"/kingdom-art/{k.slug}/{sub}/{p.name}"

            k.emblems = [art("emblem", p) for p in emb]
            k.weapons_art = sorted(
                [{"era": _era(p.name) or "ancient", "url": art("weapons", p),
                  "name": _pretty(p.name, "weapon")} for p in wpn],
                key=lambda w: (w["era"] != "ancient", w["name"]))
            k.vehicles_art = sorted(
                [{"era": _era(p.name) or "ancient", "url": art("vehicles", p),
                  "name": _pretty(p.name, "vehicle")} for p in veh],
                key=lambda v: (v["era"] != "ancient", v["name"]))
            stages = []
            for p in tat:
                m = re.search(r"stage-(\d+)-([a-z-]+)", p.name.lower())
                stages.append({"stage": int(m.group(1)) if m else 99,
                               "label": (m.group(2).replace("-", " ").title()
                                         if m else p.stem),
                               "url": art("tattoo", p)})
            k.tattoo_stages = sorted(stages, key=lambda s: s["stage"])
            for p in god:  # deity.png / dark-deity.png
                if "dark" in p.name.lower():
                    k.dark_deity_image = art("god", p)
                else:
                    k.deity_image = art("god", p)

        # 2) generated art — only for kingdoms that got nothing above. It lives
        #    in <kingdom>/media/generated/ (crops in media/generated-tiles/).
        has_content_art = {k.slug for k in self.kingdoms.values() if k.images}
        has_content_tiles = {k.slug for k in self.kingdoms.values() if k.tiles}
        for sub, skip, dirs, route, into, by_type in (
            ("generated", has_content_art, self.kingdom_generated_dirs,
             "kingdom-generated", "images", "images_by_type"),
            ("generated-tiles", has_content_tiles, self.kingdom_generated_tile_dirs,
             "kingdom-generated-tile", "tiles", "tiles_by_type"),
        ):
            for gdir in sorted(config.CONTENT_DIR.glob(f"**/media/{sub}")):
                k = self.kingdoms.get(gdir.parent.parent.name)
                if not k or k.slug in skip:   # chapter-level art, or has its own
                    continue
                dirs[k.slug] = gdir
                for p in sorted(gdir.iterdir()):
                    if p.suffix.lower() not in _IMG_EXT:
                        continue
                    url = f"/{route}/{k.slug}/{p.name}"
                    getattr(k, into).append(url)
                    getattr(k, by_type).setdefault(_image_type(p.name), []).append(url)

        # 2-old) the former flat pool in targets/ — kept only as a fallback
        has_content_art = {k.slug for k in self.kingdoms.values() if k.images}
        if config.IMAGES_DIR.is_dir():
            for p in sorted(config.IMAGES_DIR.glob("*")):
                if p.suffix.lower() not in _IMG_EXT:
                    continue
                m = re.match(r"^\d+-(.+?)_", p.name)
                if not m:
                    continue
                k = self._match_kingdom(m.group(1))
                if not k or k.slug in has_content_art:  # kingdom has its own art
                    continue
                url = f"/media/gallery/{p.name}"
                k.images.append(url)
                k.images_by_type.setdefault(_image_type(p.name), []).append(url)

        # 2b) face-framed crops of that shared pool (tools/build_tiles.py)
        has_content_tiles = {k.slug for k in self.kingdoms.values() if k.tiles}
        if config.TILES_DIR.is_dir():
            for p in sorted(config.TILES_DIR.glob("*")):
                if p.suffix.lower() not in _IMG_EXT:
                    continue
                m = re.match(r"^\d+-(.+?)_", p.name)
                if not m:
                    continue
                k = self._match_kingdom(m.group(1))
                if not k or k.slug in has_content_tiles:
                    continue
                url = f"/media/tiles/{p.name}"
                k.tiles.append(url)
                k.tiles_by_type.setdefault(_image_type(p.name), []).append(url)

        for k in self.kingdoms.values():
            k.hero_image = (k.images_by_type.get("hero") or [None])[0]
            k.banner_image = (k.images_by_type.get("environment")
                              or k.images_by_type.get("scene")
                              or k.images_by_type.get("hero") or [None])[0]
            # 16:9 face-framed tiles for card display (much better than cropping
            # a tall portrait into a landscape box). Prefer the base portrait over
            # ``__variant`` finale/alt crops.
            _base_first = lambda urls: (sorted(urls, key=lambda u: ("__" in u, u))[0]
                                        if urls else None)
            k.hero_tile = _base_first(k.tiles_by_type.get("hero"))
            k.villain_tile = _base_first(k.tiles_by_type.get("villain"))
            # Art for an Apple-TV shelf card: a character tile reads best; fall
            # back to the environment/scene banner, then the raw hero portrait.
            k.card_image = k.hero_tile or k.banner_image or k.hero_image

    def _build_volumes(self) -> None:
        self.volumes = []
        for num in range(1, 7):
            pal = config.VOL_PALETTE[num]
            vol = Volume(
                number=num, slug=config.VOL_SLUG[num], title=config.VOL_TITLE[num],
                subtitle=config.VOL_SUBTITLE[num], roman=config.ROMAN[num],
                color_primary=pal[0], color_secondary=pal[1],
                map_image=assets.volume_map_url(num),
            )
            for cnum, (cslug, ctitle) in config.CHAPTERS.items():
                ch_stories = sorted(
                    [s for s in self.stories.values()
                     if s.volume == num and s.chapter == cnum],
                    key=lambda s: (config.REGION_ORDER.index(s.region)
                                   if s.region in config.REGION_ORDER else 99, s.title),
                )
                if not ch_stories:
                    continue
                regions = []
                for s in ch_stories:
                    if s.region and s.region not in regions:
                        regions.append(s.region)
                kingdoms_in = []
                for s in ch_stories:
                    if s.kingdom_slug not in kingdoms_in:
                        kingdoms_in.append(s.kingdom_slug)
                vol.chapters.append(Chapter(
                    number=cnum, slug=cslug, title=ctitle, volume=num,
                    accent=_shade(pal[0], cnum),
                    cover_image=assets.chapter_cover_url(cnum),
                    regions=regions, kingdom_slugs=kingdoms_in,
                    story_ids=[s.id for s in ch_stories],
                ))
            vol.available = bool(vol.chapters)
            self.volumes.append(vol)
        self.spine = [sid for v in self.volumes for c in v.chapters for sid in c.story_ids]

    # -- access ------------------------------------------------------------ #
    def volume(self, num: int) -> Optional[Volume]:
        return next((v for v in self.volumes if v.number == num), None)

    def kingdom(self, slug: str) -> Optional[Kingdom]:
        return self.kingdoms.get(slug)

    def story_meta(self, sid: str) -> Optional[Story]:
        return self.stories.get(sid)

    def load_story(self, sid: str) -> Optional[Story]:
        """Return a Story with body_html / image_urls / audio populated (cached)."""
        if sid in self._bodies:
            return self._bodies[sid]
        meta = self.stories.get(sid)
        src = self._story_dirs.get(sid)
        if not meta or not src:
            return None
        story = meta.model_copy(deep=True)
        if meta.source == "story.md":
            post = frontmatter.load(self._story_md.get(sid, src / "story.md"))
            body = post.content
        else:
            body = src.read_text(encoding="utf-8", errors="ignore")
        html, imgs, wc = render(body, f"/story-asset/{sid}")
        story.body_md = body
        story.body_html = html
        story.image_urls = imgs
        story.word_count = wc
        story.audio_tracks = [AudioTrack(**t) for t in assets.find_audio_tracks(sid)]
        story.audio_url = story.audio_tracks[0].url if story.audio_tracks else None
        # Optional Kannada translation of the prose (mirrors the audio tracks).
        kn_path = assets.find_story_text_kn(sid, src if src.is_dir() else src.parent)
        if kn_path:
            kn_post = frontmatter.load(kn_path)
            kn_body = kn_post.content if kn_path.name.endswith(".md") else kn_path.read_text(encoding="utf-8", errors="ignore")
            story.body_html_kn = render(kn_body, f"/story-asset/{sid}")[0]
            story.has_text_kn = True
        self._bodies[sid] = story
        return story

    def story_dir(self, sid: str) -> Optional[Path]:
        return self._story_dirs.get(sid)

    def story_folder(self, sid: str) -> Optional[Path]:
        """The sub-story's own folder (holds images/, character.md …), if any."""
        return self._story_folders.get(sid)

    def siblings(self, sid: str) -> list[Story]:
        """Other sub-stories of the same kingdom in the same chapter, in order."""
        meta = self.stories.get(sid)
        k = self.kingdoms.get(meta.kingdom_slug) if meta else None
        if not k:
            return []
        sibs = [self.stories[i] for i in k.story_ids
                if i != sid and i in self.stories and self.stories[i].chapter == meta.chapter]
        return sorted(sibs, key=lambda s: (s.order, s.title))

    def neighbours(self, sid: str) -> tuple[Optional[str], Optional[str]]:
        if sid not in self.spine:
            return None, None
        i = self.spine.index(sid)
        prev = self.spine[i - 1] if i > 0 else None
        nxt = self.spine[i + 1] if i < len(self.spine) - 1 else None
        return prev, nxt

    def own_images(self, sid: str) -> list[str]:
        """URLs of the pictures in a sub-story's own ``images/`` folder (no crops)."""
        folder = self._story_folders.get(sid)
        if not folder:
            return []
        return [f"/story-asset/{sid}/{n}" for n in assets.story_images(folder)
                if not n.rsplit(".", 1)[0].endswith("_tile")]

    def story_gallery(self, sid: str, limit: int = 6) -> list[str]:
        """Art to illustrate a story: its own pictures that are not already placed
        in the text, or — when it has none — scene art from its kingdom."""
        own = self.own_images(sid)
        if own:
            story = self.load_story(sid)
            placed = set(story.image_urls) if story else set()
            return [u for u in own if u not in placed]
        meta = self.stories.get(sid)
        k = self.kingdoms.get(meta.kingdom_slug) if meta else None
        if not k:
            return []
        gallery: list[str] = []
        for typ in ("scene", "environment", "hero", "villain"):
            gallery += k.images_by_type.get(typ, [])
        return gallery[:limit]

    def story_tiles(self, sid: str, limit: int = 6) -> list[str]:
        """Face-framed 16:9 tiles for a story card, in rotation order.

        The card shows these one at a time so a shelf slowly cycles through a
        kingdom's cast instead of freezing on one portrait. Lead with the
        story's own hero, then its villain, then the rest of the cast; hold the
        ``__variant`` crops (finale forms, alternates) back to the tail so the
        first thing a reader sees is the character's canonical look.
        """
        meta = self.stories.get(sid)
        folder = self._story_folders.get(sid)
        if folder:   # a sub-story with its own crops shows its own cast, lead first
            own = [n for n in assets.story_images(folder) if n.rsplit(".", 1)[0].endswith("_tile")]
            if own:
                own.sort(key=lambda n: ("hero" not in n, "portrait" not in n, n))
                return [f"/story-asset/{sid}/{n}" for n in own[:limit]]
        k = self.kingdoms.get(meta.kingdom_slug) if meta else None
        if not k:
            return []

        def token_of(name: Optional[str]) -> str:
            return slugify(name.split("—")[0]) if name else ""

        hero_tok = token_of(meta.hero if meta else None)
        villain_tok = token_of(meta.villain if meta else None)
        by_url = {u: t for t, urls in k.tiles_by_type.items() for u in urls}

        def rank(url: str) -> int:
            """Cast billing: lead, antagonist, supporting, extras."""
            slug, typ = slugify(url), by_url.get(url, "")
            # some art is named freeform (``karnataka-hero-vikram…``), so the
            # role can hide in the filename rather than the type token
            if (hero_tok and hero_tok in slug) or typ == "hero" or "-hero-" in slug:
                return 0
            if (villain_tok and villain_tok in slug) or typ == "villain" or "-villain-" in slug:
                return 1
            if typ in ("ally", "operative"):
                return 2
            if typ == "crowd":
                return 4  # a street scene is the least interesting card face
            return 3

        # within a rank: an explicit hero/villain portrait wins over art that
        # merely mentions the name, and base crops come before finale variants
        billing = {"hero": 0, "villain": 1}
        return sorted(k.tiles,
                      key=lambda u: (rank(u), billing.get(by_url.get(u, ""), 2),
                                     "__" in u or "_alt_" in u, u))[:limit]

    def story_card_images(self, sid: str, limit: int = 6) -> list[str]:
        """Art for a story card — face-framed tiles, else the old portrait."""
        tiles = self.story_tiles(sid, limit)
        if tiles:
            return tiles
        one = self.story_hero_image(sid)
        return [one] if one else []

    def story_hero_image(self, sid: str) -> Optional[str]:
        """Best hero portrait to illustrate a story card.

        Prefer a hero image whose filename matches the story's own hero name;
        otherwise fall back to the kingdom's first hero image, then its banner.
        """
        meta = self.stories.get(sid)
        k = self.kingdoms.get(meta.kingdom_slug) if meta else None
        if not k:
            return None
        hero_imgs = k.images_by_type.get("hero", [])
        if meta and meta.hero and hero_imgs:
            token = slugify(meta.hero.split("—")[0])
            for url in hero_imgs:
                if token and token in slugify(url):
                    return url
        return (hero_imgs[0] if hero_imgs else None) or k.hero_image or k.banner_image

    def characters_for(self, kingdom_slug: str) -> list[Character]:
        k = self.kingdoms.get(kingdom_slug)
        if not k:
            return []
        ids = k.heroes + k.villains
        return [self.characters[c] for c in ids if c in self.characters]

    def character_art(self, c: Character) -> dict:
        """Portrait for a hero or villain: ``{tile, full, shown_as}``.

        ``tile`` is the 16:9 face crop for cards, ``full`` the whole picture. The
        art is the kingdom's hero / villain art. Where the picture was drawn for a
        differently-named character (the Chapter 1 short stories name many villains
        differently from the canon list), ``shown_as`` carries that name so the
        page can say so instead of mislabelling the picture.
        """
        k = self.kingdoms.get(c.kingdom_slug)
        if not k:
            return {}
        norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
        key = norm(c.name)
        name_of = lambda u: norm(u.rsplit("/", 1)[-1])
        tiles = sorted(k.tiles_by_type.get(c.role, []), key=lambda u: ("__" in u, u))
        fulls = sorted(k.images_by_type.get(c.role, []), key=lambda u: ("__" in u, u))
        pick = lambda urls: next((u for u in urls if key and key in name_of(u)), None)
        tile, full = pick(tiles), pick(fulls)
        matched = bool(tile or full)
        tile = tile or (tiles[0] if tiles else None)
        full = full or (fulls[0] if fulls else None)
        if not (tile or full):
            return {}
        shown_as = None
        if not matched:
            # the kingdom's Chapter 1 story names the character the art was made for
            for sid in k.story_ids:
                s = self.stories.get(sid)
                other = (s.hero if c.role == "hero" else s.villain) if s and s.chapter == 1 else None
                if other and norm(other) != key and norm(other) in name_of(tile or full):
                    shown_as = other
                    break
            if not shown_as:   # no story names them: read the name off the picture file
                m = re.match(r"^\d+-.+?_[a-z]+_(.+?)(?:__.*)?(?:_tile)?\.\w+$",
                             (tile or full).rsplit("/", 1)[-1])
                if m:
                    shown_as = m.group(1).replace("_", " ").title()
        return {"tile": tile or full, "full": full or tile, "shown_as": shown_as}

    def search(self, query: str, limit: int = 50) -> dict:
        q = query.lower().strip()
        if not q:
            return {"stories": [], "kingdoms": [], "characters": []}
        stories = [s for s in self.stories.values()
                   if q in s.title.lower() or q in (s.subtitle or "").lower()
                   or q in (s.hero or "").lower() or q in (s.villain or "").lower()][:limit]
        kingdoms = [k for k in self.kingdoms.values()
                    if q in k.name.lower() or q in (k.state or "").lower()
                    or q in (k.theme or "").lower()][:limit]
        chars = [c for c in self.characters.values()
                 if q in c.name.lower() or q in (c.title or "").lower()][:limit]
        return {"stories": stories, "kingdoms": kingdoms, "characters": chars}

    def export(self) -> dict:
        return {
            "volumes": [v.model_dump() for v in self.volumes],
            "kingdoms": [k.model_dump() for k in self.kingdoms.values()],
            "characters": [c.model_dump() for c in self.characters.values()],
            "stories": [s.model_dump(exclude={"body_md", "body_html"})
                        for s in self.stories.values()],
            "counts": {
                "volumes": sum(1 for v in self.volumes if v.available),
                "kingdoms": len(self.kingdoms),
                "characters": len(self.characters),
                "stories": len(self.stories),
            },
        }


def _shade(hex_color: str, ch: int) -> str:
    """A distinct accent per chapter, kept within the volume's colour family."""
    import colorsys
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    hh = (hh + (ch - 1) * 0.045) % 1.0
    ll = max(0.0, min(1.0, ll - (ch - 1) * 0.04))
    r, g, b = colorsys.hls_to_rgb(hh, ll, ss)
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))


# --------------------------------------------------------------------------- #
# singleton
# --------------------------------------------------------------------------- #
_catalog: Optional[Catalog] = None
_lock = threading.Lock()


def get_catalog(force: bool = False) -> Catalog:
    global _catalog
    with _lock:
        if _catalog is None or force:
            _catalog = Catalog()
        return _catalog
