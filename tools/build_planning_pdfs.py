#!/usr/bin/env python3
"""Render the Volume I planning documents as printable A4 PDFs — one PDF per plan file.

Source of truth: content/volume-1-maha-parva/_planning/*.md
Output:          targets/story-text/print-pdf/planning/

Each PDF gets a cover page, a contents page built from the document's own headings,
and the full document typeset for paper: tables, ASCII diagrams and callouts are kept
whole across page breaks, and every major section starts on a fresh page.

    python3 tools/build_planning_pdfs.py            # all six plan files
    python3 tools/build_planning_pdfs.py 03 05      # only the files whose names start with these
"""

from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN_DIR = ROOT / "content/volume-1-maha-parva/_planning"
OUT_DIR = ROOT / "targets/story-text/print-pdf/planning"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# filename stem -> (PDF stem, cover kicker line)
DOCS = {
    "00-master-plan": ("Volume-1-00-Master-Plan", "Chapters 2 → 4 · Overview & Ground Rules"),
    "01-foundation-kingdoms": ("Volume-1-01-Foundation-Kingdoms", "Reference Card · The 30 Kingdoms"),
    "02-relationship-graph": ("Volume-1-02-Relationship-Graph", "Bloodlines, Alliances & Family Trees"),
    "03-chapter-2-civil-war": ("Volume-1-03-Chapter-2-Civil-War", "Chapter 2 · Master Plan"),
    "04-chapter-3-rise-of-beasts": ("Volume-1-04-Chapter-3-Rise-of-Beasts", "Chapter 3 · Master Plan"),
    "05-chapter-4-the-great-epic": ("Volume-1-05-Chapter-4-The-Great-Epic", "Chapter 4 · Master Plan"),
}


# ---------------------------------------------------------------- inline markdown

def inline(md: str) -> str:
    """Inline markdown -> HTML. Code spans are protected before emphasis is applied."""
    spans: list[str] = []

    def stash(m: re.Match) -> str:
        spans.append(html.escape(m.group(1)))
        return f"\x00{len(spans) - 1}\x00"

    out = re.sub(r"`([^`]+)`", stash, md)
    out = html.escape(out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    out = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<i>\1</i>", out)
    out = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{spans[int(m.group(1))]}</code>", out)
    return out


def plain(md: str) -> str:
    """Heading text as plain unescaped text — for the contents page, anchors and titles."""
    return html.unescape(re.sub(r"<[^>]+>", "", inline(md)))


def slug(text: str, seen: dict[str, int]) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "s"
    seen[base] = seen.get(base, 0) + 1
    return base if seen[base] == 1 else f"{base}-{seen[base]}"


# ---------------------------------------------------------------- block markdown

def render(lines: list[str]) -> tuple[str, str, list[tuple[int, str, str]]]:
    """Markdown lines -> (title, body HTML, contents entries as (level, text, anchor))."""
    title = ""
    out: list[str] = []
    toc: list[tuple[int, str, str]] = []
    anchors: dict[str, int] = {}
    i = 0
    n = len(lines)
    first_section = True

    def flush_para(buf: list[str]) -> None:
        if buf:
            out.append(f"<p>{inline(' '.join(buf))}</p>")
            buf.clear()

    para: list[str] = []

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # fenced code / ASCII diagram
        if stripped.startswith("```"):
            flush_para(para)
            i += 1
            block: list[str] = []
            while i < n and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            out.append("<pre>" + html.escape("\n".join(block).rstrip()) + "</pre>")
            continue

        # blockquote (a run of > lines) — rendered as a callout
        if stripped.startswith(">"):
            flush_para(para)
            quote: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            paras, cur = [], []
            for q in quote:
                if q.strip():
                    cur.append(q.strip())
                elif cur:
                    paras.append(" ".join(cur))
                    cur = []
            if cur:
                paras.append(" ".join(cur))
            warn = " warn" if any("⚠" in p for p in paras) else ""
            inner = "".join(f"<p>{inline(p)}</p>" for p in paras)
            out.append(f'<blockquote class="note{warn}">{inner}</blockquote>')
            continue

        # table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            flush_para(para)
            head = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            tb = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows
            )
            out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>")
            continue

        # headings
        if m := re.match(r"^(#{1,6})\s+(.*)$", stripped):
            flush_para(para)
            level, text = len(m.group(1)), m.group(2).strip()
            if level == 1 and not title:
                title = plain(text)
                i += 1
                continue
            a = slug(plain(text), anchors)
            if level <= 4:
                toc.append((level, plain(text), a))
            cls = "" if level > 2 else (' class="first"' if first_section else ' class="brk"')
            if level == 2:
                first_section = False
            out.append(f'<h{level} id="{a}"{cls}>{inline(text)}</h{level}>')
            i += 1
            continue

        # horizontal rule
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            flush_para(para)
            out.append('<hr>')
            i += 1
            continue

        # lists
        if re.match(r"^([-*+]|\d+\.)\s+", stripped):
            flush_para(para)
            ordered = bool(re.match(r"^\d+\.\s", stripped))
            items: list[str] = []
            while i < n:
                s = lines[i].strip()
                if m2 := re.match(r"^([-*+]|\d+\.)\s+(.*)$", s):
                    if bool(re.match(r"^\d+\.\s", s)) != ordered:
                        break
                    items.append(m2.group(2))
                elif s and items and not re.match(r"^(#{1,6}\s|\||>|```)", s):
                    items[-1] += " " + s  # continuation line
                else:
                    break
                i += 1
            body = "".join(f"<li>{inline(it)}</li>" for it in items)
            out.append(f"<{'ol' if ordered else 'ul'}>{body}</{'ol' if ordered else 'ul'}>")
            continue

        if not stripped:
            flush_para(para)
            i += 1
            continue

        para.append(stripped)
        i += 1

    flush_para(para)
    return title, "".join(out), toc


# ---------------------------------------------------------------- page furniture

def cover(title: str, kicker: str, source: Path, toc: list[tuple[int, str, str]]) -> str:
    rows = "".join(
        f'<div class="toci l{lvl}"><span class="tt">{html.escape(text)}</span></div>'
        for lvl, text, _ in toc
    )
    return f"""
<section class="cover">
  <div class="kicker">Age of Mythos · Volume I — Maha Parva</div>
  <h1 class="covertitle">{html.escape(title)}</h1>
  <div class="coversub">{html.escape(kicker)}</div>
  <div class="coversrc">{html.escape(str(source.relative_to(ROOT)))}</div>
  <div class="tochead">Contents</div>
  <div class="toc">{rows}</div>
</section>
"""


CSS = """
@page { size: A4; margin: 16mm 15mm 16mm; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
  color: #1a1714; background: #fff; font-size: 10pt; line-height: 1.5;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
}

/* running footer — Chrome repeats fixed elements on every printed page */
.runfoot {
  position: fixed; bottom: 0; left: 0; right: 0;
  display: flex; justify-content: space-between;
  font-family: ui-sans-serif, "Helvetica Neue", Arial, sans-serif;
  font-size: 6.5pt; letter-spacing: 0.6pt; text-transform: uppercase; color: #a8998a;
  border-top: 0.4pt solid #e2d9cc; padding-top: 1.5mm;
}

/* ---- cover ---- */
.cover { break-after: page; page-break-after: always; }
.kicker {
  font-family: ui-sans-serif, "Helvetica Neue", Arial, sans-serif; font-size: 8pt;
  letter-spacing: 2pt; text-transform: uppercase; color: #b0724a; font-weight: 700;
}
.covertitle { font-size: 28pt; line-height: 1.08; margin: 4mm 0 0; letter-spacing: -0.6pt; font-weight: 700; }
.coversub { font-size: 11.5pt; font-style: italic; color: #8a5a3a; margin-top: 3mm; }
.coversrc {
  font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: 7.5pt; color: #9c8b78;
  margin-top: 2.5mm; padding-bottom: 6mm; border-bottom: 1.6pt solid #1a1714;
}
.tochead {
  font-family: ui-sans-serif, "Helvetica Neue", Arial, sans-serif; font-size: 7pt;
  letter-spacing: 1.6pt; text-transform: uppercase; font-weight: 700; color: #9c8b78; margin: 7mm 0 3mm;
}
.toci { padding: 1.1mm 0; border-bottom: 0.4pt solid #ece4d8; font-size: 9pt; }
.toci.l3 { padding-left: 6mm; color: #4a4038; font-size: 8.4pt; }
.toci.l4 { padding-left: 12mm; color: #6d5c4d; font-size: 8pt; border-bottom: none; }
.toci.l2 { font-weight: 700; }

/* ---- headings ---- */
h2, h3, h4 { break-after: avoid; page-break-after: avoid; margin: 0; font-weight: 700; }
h2 {
  font-size: 16pt; letter-spacing: -0.2pt; padding-bottom: 2mm; margin-bottom: 4mm;
  border-bottom: 1.2pt solid #1a1714;
  break-before: page; page-break-before: always;
}
h2.first { break-before: auto; page-break-before: auto; }
h3 { font-size: 11.5pt; color: #8a5a3a; margin: 6mm 0 2mm; }
h4 {
  font-family: ui-sans-serif, "Helvetica Neue", Arial, sans-serif; font-size: 7.6pt;
  letter-spacing: 1.2pt; text-transform: uppercase; color: #9c8b78; margin: 4.5mm 0 1.5mm;
}

/* ---- body ---- */
p { margin: 0 0 2.6mm; orphans: 2; widows: 2; }
b { font-weight: 700; }
i { color: #4a4038; }
code {
  font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: 8.2pt;
  background: #f4efe6; border: 0.4pt solid #e2d9cc; border-radius: 0.8mm; padding: 0 0.8mm;
}
hr { border: none; border-top: 0.4pt solid #e2d9cc; margin: 5mm 0; }

ul, ol { margin: 0 0 3mm; padding-left: 5.5mm; }
li { margin-bottom: 1.4mm; break-inside: avoid; page-break-inside: avoid; }
li::marker { color: #b0724a; }

pre {
  font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: 7.8pt; line-height: 1.42;
  background: #fdfbf7; border: 0.6pt solid #d9cec0; border-left: 2.2pt solid #b0724a;
  border-radius: 1.5mm; padding: 3mm 3.5mm; margin: 0 0 4mm; white-space: pre-wrap;
  break-inside: avoid; page-break-inside: avoid;
}

blockquote.note {
  margin: 0 0 4mm; padding: 3mm 4mm; background: #fdfbf7;
  border: 0.6pt solid #d9cec0; border-left: 2.2pt solid #b6a795; border-radius: 1.5mm;
  font-size: 9.4pt; break-inside: avoid; page-break-inside: avoid;
}
blockquote.note p { margin: 0 0 2mm; font-style: italic; color: #4a4038; }
blockquote.note p:last-child { margin-bottom: 0; }
blockquote.warn { border-left-color: #b0724a; background: #fbf3ea; }
blockquote.warn p { font-style: normal; color: #2f2822; }

table {
  width: 100%; border-collapse: collapse; margin: 0 0 4mm; font-size: 8.4pt;
  break-inside: avoid; page-break-inside: avoid;
}
th {
  font-family: ui-sans-serif, "Helvetica Neue", Arial, sans-serif; font-size: 6.8pt;
  letter-spacing: 1.1pt; text-transform: uppercase; color: #9c8b78; text-align: left;
  border-bottom: 0.6pt solid #b6a795; padding: 0 2mm 1.5mm 0; vertical-align: bottom;
}
td { padding: 1.4mm 2mm 1.4mm 0; border-bottom: 0.4pt solid #ece4d8; vertical-align: top; }
tr:last-child td { border-bottom: none; }
td:first-child, th:first-child { width: 1%; white-space: nowrap; padding-right: 3mm; }
"""


def build(md_path: Path, pdf_stem: str, kicker: str) -> Path:
    title, body, toc = render(md_path.read_text(encoding="utf-8").splitlines())
    title = title or md_path.stem
    foot = (
        f'<div class="runfoot"><span>Age of Mythos · Volume I Maha Parva</span>'
        f"<span>{html.escape(title)}</span></div>"
    )
    doc = (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<title>{html.escape(title)}</title><style>{CSS}</style></head>"
        f"<body>{foot}{cover(title, kicker, md_path, toc)}<main>{body}</main></body></html>"
    )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp_html = OUT_DIR / f".{pdf_stem}.html"
    tmp_html.write_text(doc, encoding="utf-8")
    out_pdf = OUT_DIR / f"{pdf_stem}.pdf"

    subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={out_pdf}", tmp_html.as_uri()],
        check=True, capture_output=True,
    )
    tmp_html.unlink()
    return out_pdf


def main(argv: list[str]) -> int:
    wanted = [k for k in DOCS if not argv or any(k.startswith(a) for a in argv)]
    if not wanted:
        sys.exit(f"no plan files matched {argv}; known: {', '.join(DOCS)}")

    for stem in wanted:
        src = PLAN_DIR / f"{stem}.md"
        if not src.exists():
            sys.exit(f"missing source: {src}")
        pdf_stem, kicker = DOCS[stem]
        pdf = build(src, pdf_stem, kicker)
        print(f"{src.name:34s} → {pdf.relative_to(ROOT)}  ({pdf.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
