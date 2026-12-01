"""FastAPI application: the modern Age of Mythos reader + game-data API."""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from aom.core import config, get_catalog
from aom.web.api import router as api_router

HERE = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(HERE / "templates"))


def _asset_version() -> str:
    """Changes whenever aom.css or aom.js changes, so browsers never keep a stale copy."""
    static = HERE / "static"
    return str(int(max((static / f).stat().st_mtime for f in ("aom.css", "aom.js"))))


templates.env.globals["asset_version"] = _asset_version


def _artlabel(url: str) -> str:
    """Turn an art URL into a readable caption, for either naming scheme."""
    import os
    import re
    stem = os.path.splitext(os.path.basename(url or ""))[0]
    stem = stem.replace("_tile", "")
    stem = re.sub(r"__.*$", "", stem)  # drop __variant / finale markers
    m = re.match(r"^\d+-.+?_[a-z]+_(.+)$", stem)  # NN-slug_type_desc
    if m:
        stem = m.group(1)
    else:
        stem = re.sub(r"^[a-z]+-", "", stem)  # freeform type-desc
    # collapse a leading duplicated "scene scene" etc.
    stem = re.sub(r"^(scene|env|environment)[ _-]+", "", stem)
    return stem.replace("_", " ").replace("-", " ").strip().title()


templates.env.filters["artlabel"] = _artlabel
templates.env.filters["to_item"] = lambda url: {"url": url, "name": _artlabel(url)}

app = FastAPI(title="Age of Mythos", version="0.1.0")
app.include_router(api_router)

# --- static + media mounts (story content stays at the repo root) ---------- #
app.mount("/static", StaticFiles(directory=str(HERE / "static")), name="static")
if config.AUDIO_DIR.is_dir():
    app.mount("/media/audio", StaticFiles(directory=str(config.AUDIO_DIR)), name="audio")
if config.MEDIA_DIR.is_dir():
    app.mount("/media/video", StaticFiles(directory=str(config.MEDIA_DIR)), name="video")
if config.IMAGES_DIR.is_dir():
    app.mount("/media/gallery", StaticFiles(directory=str(config.IMAGES_DIR)), name="gallery")
if config.TILES_DIR.is_dir():
    app.mount("/media/tiles", StaticFiles(directory=str(config.TILES_DIR)), name="tiles")
if config.MAPS_DIR.is_dir():
    app.mount("/media/maps", StaticFiles(directory=str(config.MAPS_DIR)), name="maps")
if config.VOL_COVERS_DIR.is_dir():
    app.mount("/media/volumes", StaticFiles(directory=str(config.VOL_COVERS_DIR)), name="volumes")


def _ctx(request: Request, **extra) -> dict:
    c = get_catalog()
    base = {"request": request, "catalog": c,
            "volumes": c.volumes, "region_label": config.REGION_LABEL}
    base.update(extra)
    return base


# Hand-picked full-bleed hero art for the landing page. Swap this (slug, file)
# to feature a different image; it falls back to an auto-pick if the file is gone.
HOME_HERO = ("maru-maya", "27-maru-maya_environment_jaisalmer_golden_city.png")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    c = get_catalog()
    # Kingdoms that have cover art, for the Apple-TV-style artwork shelves.
    featured = [k for k in c.kingdoms.values() if k.card_image]
    featured.sort(key=lambda k: (k.region or "zz", k.name))

    # Preferred hand-picked hero art.
    hero_kingdom = hero_img = None
    slug, fname = HOME_HERO
    hk = c.kingdoms.get(slug)
    mdir = c.kingdom_media_dirs.get(slug)
    if hk and mdir and (mdir / fname).is_file():
        hero_kingdom, hero_img = hk, f"/kingdom-media/{slug}/{fname}"

    # Fallback: first featured kingdom with a wide environment banner.
    if not hero_img:
        hero_kingdom = next((k for k in featured if k.banner_image), None) or \
            (featured[0] if featured else None)
        hero_img = (hero_kingdom.banner_image or hero_kingdom.card_image) if hero_kingdom else None

    return templates.TemplateResponse(request, "home.html", _ctx(
        request, featured=featured, hero_img=hero_img, hero_kingdom=hero_kingdom))


@app.get("/v/{number}", response_class=HTMLResponse)
def volume_page(request: Request, number: int):
    v = get_catalog().volume(number)
    if not v:
        raise HTTPException(404, "volume not found")
    return templates.TemplateResponse(request, "volume.html", _ctx(request, vol=v))


@app.get("/v/{number}/c/{chapter}", response_class=HTMLResponse)
def chapter_page(request: Request, number: int, chapter: int):
    c = get_catalog()
    v = c.volume(number)
    ch = next((x for x in v.chapters if x.number == chapter), None) if v else None
    if not ch:
        raise HTTPException(404, "chapter not found")
    stories = [c.story_meta(s) for s in ch.story_ids]
    kingdoms = [c.kingdom(s) for s in ch.kingdom_slugs if c.kingdom(s)]
    from aom.core import cast
    story_cast = {s.id: cast.for_story(s) for s in stories if s}
    return templates.TemplateResponse(request, "chapter.html", _ctx(
        request, vol=v, ch=ch, stories=stories, kingdoms=kingdoms, story_cast=story_cast))


@app.get("/k/{slug}", response_class=HTMLResponse)
def kingdom_page(request: Request, slug: str):
    c = get_catalog()
    k = c.kingdom(slug)
    if not k:
        raise HTTPException(404, "kingdom not found")
    chars = c.characters_for(slug)
    heroes = [x for x in chars if x.role == "hero"]
    villains = [x for x in chars if x.role == "villain"]
    stories = [c.story_meta(s) for s in k.story_ids if c.story_meta(s)]
    stories.sort(key=lambda s: (s.chapter, s.order, s.title))
    from aom.core import cast
    portraits = {x.id: cast.portrait(slug, x.role, x.name) for x in heroes + villains}
    return templates.TemplateResponse(request, "kingdom.html", _ctx(
        request, k=k, heroes=heroes, villains=villains, stories=stories,
        cast=cast.for_kingdom(slug), portraits=portraits))


@app.get("/read/{sid}", response_class=HTMLResponse)
def read(request: Request, sid: str):
    c = get_catalog()
    story = c.load_story(sid)
    if not story:
        raise HTTPException(404, "story not found")
    prev, nxt = c.neighbours(sid)
    return templates.TemplateResponse(request, "reader.html", _ctx(
        request, story=story,
        kingdom=c.kingdom(story.kingdom_slug),
        gallery=c.story_gallery(sid),
        siblings=c.siblings(sid),
        own_images=bool(c.own_images(sid)),
        prev=c.story_meta(prev) if prev else None,
        nxt=c.story_meta(nxt) if nxt else None,
    ))


@app.get("/characters", response_class=HTMLResponse)
def characters_page(request: Request):
    c = get_catalog()
    chars = sorted(c.characters.values(), key=lambda x: (x.role, x.name))
    from aom.core import cast
    art = {x.id: cast.portrait(x.kingdom_slug, x.role, x.name) for x in chars}
    kingdom_names = {k.slug: k.name for k in c.kingdoms.values()}
    actors = {x.id: cast.for_character(x.kingdom_slug, x.role, x.name) for x in chars}
    return templates.TemplateResponse(request, "characters.html", _ctx(
        request, characters=chars, art=art, kingdom_names=kingdom_names, actors=actors))


@app.get("/search", response_class=HTMLResponse)
def search_page(request: Request, q: str = ""):
    res = get_catalog().search(q) if q else {"stories": [], "kingdoms": [], "characters": []}
    return templates.TemplateResponse(request, "search.html", _ctx(request, q=q, res=res))


@app.get("/story-asset/{sid}/{filename}")
def story_asset(sid: str, filename: str):
    """Serve an image/video that lives inside a story's own folder."""
    from aom.core import assets
    story_dir = get_catalog().story_folder(sid)
    if story_dir is None or story_dir.is_file():
        raise HTTPException(404, "no assets for this story")
    path = assets.story_asset_path(story_dir, filename)
    if not path:
        raise HTTPException(404, "asset not found")
    return FileResponse(path)


@app.get("/kingdom-media/{slug}/{filename}")
def kingdom_media(slug: str, filename: str):
    """Serve a kingdom's curated art from its content ``media/kingdoms`` folder."""
    base = get_catalog().kingdom_media_dirs.get(slug)
    if base is None:
        raise HTTPException(404, "no media for this kingdom")
    target = (base / filename).resolve()
    if base.resolve() not in target.parents or not target.is_file():
        raise HTTPException(404, "asset not found")
    return FileResponse(target)


@app.get("/kingdom-tile/{slug}/{filename}")
def kingdom_tile(slug: str, filename: str):
    """Serve a kingdom's 16:9 face-framed tile crop from its ``media/tiles`` folder."""
    base = get_catalog().kingdom_tile_dirs.get(slug)
    if base is None:
        raise HTTPException(404, "no tiles for this kingdom")
    target = (base / filename).resolve()
    if base.resolve() not in target.parents or not target.is_file():
        raise HTTPException(404, "asset not found")
    return FileResponse(target)


def _serve_from(base, filename: str):
    if base is None:
        raise HTTPException(404, "no media for this kingdom")
    target = (base / filename).resolve()
    if base.resolve() not in target.parents or not target.is_file():
        raise HTTPException(404, "asset not found")
    return FileResponse(target)


@app.get("/kingdom-generated/{slug}/{filename}")
def kingdom_generated(slug: str, filename: str):
    """Serve generated art from a kingdom's ``media/generated`` folder."""
    return _serve_from(get_catalog().kingdom_generated_dirs.get(slug), filename)


@app.get("/kingdom-generated-tile/{slug}/{filename}")
def kingdom_generated_tile(slug: str, filename: str):
    """Serve a 16:9 crop from a kingdom's ``media/generated-tiles`` folder."""
    return _serve_from(get_catalog().kingdom_generated_tile_dirs.get(slug), filename)


@app.get("/cast/{filename}")
def cast_photo(filename: str):
    """Serve a proposed-cast photo from ``media/cast/``."""
    from aom.core import cast
    path = cast.photo_path(filename)
    if not path:
        raise HTTPException(404, "photo not found")
    return FileResponse(path)


@app.get("/story-audio/{filename}")
def story_audio(filename: str):
    """Serve narration that lives in a story's own ``audio/`` folder."""
    from aom.core import assets
    path = assets.story_audio_path(filename)
    if not path:
        raise HTTPException(404, "audio not found")
    return FileResponse(path)


@app.get("/kingdom-art/{slug}/{path:path}")
def kingdom_art(slug: str, path: str):
    """Serve any curated art (emblem/weapons/vehicles/tattoo/…) from a kingdom's
    ``media/`` root, with a path-traversal guard."""
    root = get_catalog().kingdom_media_roots.get(slug)
    if root is None:
        raise HTTPException(404, "no media for this kingdom")
    target = (root / path).resolve()
    if root.resolve() not in target.parents or not target.is_file():
        raise HTTPException(404, "asset not found")
    return FileResponse(target)


@app.get("/connections", response_class=HTMLResponse)
def connections(request: Request):
    """The interactive family/connection tree for Volume I.

    The tree itself (data, drawing code, styles) lives with the story in
    ``connections.html``. Here it is lifted into the normal site page — top bar,
    theme, picture viewer — and handed each character's portrait.
    """
    import json
    import re
    p = (config.CONTENT_DIR /
         "volume-1-maha-parva/chapter-1-rise-of-legends/connections.html")
    if not p.is_file():
        raise HTTPException(404, "no connection map")
    src = p.read_text(encoding="utf-8")
    style = "\n".join(re.findall(r"<style>(.*?)</style>", src, re.S))
    # keep the tree's colours and rules inside its own box, not the whole site
    style = style.replace(":root{", ".ct-page{").replace("body{", ".ct-page{")
    body = re.search(r'(<div class="ct-head">.*?</aside>)', src, re.S)
    script = re.search(r"<script>(.*?)</script>", src, re.S)
    if not (body and script):
        raise HTTPException(500, "connection map is not in the expected shape")
    c = get_catalog()
    from aom.core import cast
    art: dict = {}
    for ch in c.characters.values():
        a = cast.portrait(ch.kingdom_slug, ch.role, ch.name)
        if a:
            art.setdefault(ch.kingdom_id, {})["hero" if ch.role == "hero" else "vill"] = a
    links = {k.id: f"/k/{k.slug}" for k in c.kingdoms.values()}
    return templates.TemplateResponse(request, "connections.html", _ctx(
        request, tree_style=style, tree_body=body.group(1), tree_script=script.group(1),
        art_json=json.dumps(art), links_json=json.dumps(links)))


@app.get("/healthz")
def healthz():
    return {"ok": True, "counts": get_catalog().export()["counts"]}


def run() -> None:
    """Entry point for ``aom-web`` and ``python -m aom.web.main``."""
    import uvicorn
    uvicorn.run("aom.web.main:app", host=config.WEB_HOST, port=config.WEB_PORT,
                reload=bool(__import__("os").environ.get("AOM_RELOAD")))


if __name__ == "__main__":
    run()
