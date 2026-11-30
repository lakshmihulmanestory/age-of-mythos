"""Render a story's markdown body to safe, reader-friendly HTML.

Scene headings (``## ...``) become ``<h2>`` automatically. Inline media written
as ``![](images/x.png)`` is rewritten to a served URL; image links that point at
a video file (``.mp4`` / ``.webm``) become a ``<video>`` element so the reader
supports video wherever the story provides it.
"""
from __future__ import annotations

import re

from markdown_it import MarkdownIt

_md = MarkdownIt("commonmark", {"html": False, "linkify": True, "typographer": True})
_md.enable(["table", "strikethrough"])

_VIDEO_EXT = (".mp4", ".webm", ".ogg", ".mov")


# Raw HTML in a story is escaped (html=False above). The Chapter 1 legends mark
# every character with a role colour — <span style="color:#C1121F"><b>Name</b></span>
# — and fact-check notes with <u>. Only those exact, harmless forms are let through.
_CAST_MARKUP = [
    (re.compile(r'&lt;span style=&quot;color:\s*(#[0-9A-Fa-f]{3,8})&quot;&gt;'),
     r'<span class="cast" style="color:\1">'),
    (re.compile(r'&lt;/span&gt;'), '</span>'),
    (re.compile(r'&lt;(/?)(b|u)&gt;'), r'<\1\2>'),
]


def _allow_cast_markup(html: str) -> str:
    for pattern, repl in _CAST_MARKUP:
        html = pattern.sub(repl, html)
    return html


def render(body_md: str, asset_base: str) -> tuple[str, list[str], int]:
    """Return ``(html, image_urls, word_count)``.

    ``asset_base`` is the URL prefix that local ``images/...`` references resolve
    against (e.g. ``/story-asset/<story_id>``).
    """
    word_count = len(re.findall(r"\b\w+\b", body_md))
    html = _allow_cast_markup(_md.render(body_md))
    image_urls: list[str] = []

    def fix_src(match: re.Match) -> str:
        attr, url = match.group(1), match.group(2)
        if not re.match(r"^(https?:|/|data:)", url):
            url = f"{asset_base}/{url.lstrip('./')}"
        if url.lower().endswith(_VIDEO_EXT):
            return None  # handled below
        if attr == "src":
            image_urls.append(url)
        return f'{attr}="{url}"'

    # Rewrite <img src="..."> produced by markdown image syntax.
    def img_repl(m: re.Match) -> str:
        url = m.group(1)
        alt = re.search(r'\balt="([^"]*)"', m.group(0))
        caption = alt.group(1).strip() if alt else ""
        if not re.match(r"^(https?:|/|data:)", url):
            # stories write ![](images/x.png); the asset route serves the
            # images/ folder itself, so the folder name is not part of the URL
            url = f"{asset_base}/{re.sub(r'^(\./)?(images/)?', '', url)}"
        if url.lower().endswith(_VIDEO_EXT):
            return (f'<video controls preload="metadata" class="story-video">'
                    f'<source src="{url}"></video>')
        image_urls.append(url)
        img = (f'<img loading="lazy" class="story-img" src="{url}" '
               f'data-full="{url}" alt="{caption}">')
        if caption:   # ![caption](images/x.png) -> picture with its caption under it
            return f'<figure class="story-fig">{img}<figcaption>{caption}</figcaption></figure>'
        return img

    html = re.sub(r'<img[^>]*\bsrc="([^"]+)"[^>]*>', img_repl, html)
    html = re.sub(r'<p>\s*(<figure class="story-fig">.*?</figure>)\s*</p>', r'\1', html, flags=re.S)
    return html, image_urls, word_count
