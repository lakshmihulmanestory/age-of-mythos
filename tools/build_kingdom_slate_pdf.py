#!/usr/bin/env python3
"""Render the Chapter 1 kingdom slate as a printable workbook PDF — one page per kingdom.

Source of truth: content/volume-1-maha-parva/_planning/chapter-1-legends/01-kingdom-slate.md
Output:          targets/story-text/print-pdf/Chapter-1-Kingdom-Slate-Workbook.pdf

Every page carries the full design row for one kingdom (hero, both villains, totem,
anchor, festival, winning gift) plus a ruled block at the bottom for handwritten work.

    python3 tools/build_kingdom_slate_pdf.py
"""

from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLATE = ROOT / "content/volume-1-maha-parva/_planning/chapter-1-legends/01-kingdom-slate.md"
OUT_DIR = ROOT / "targets/story-text/print-pdf"
OUT_PDF = OUT_DIR / "Chapter-1-Kingdom-Slate-Workbook.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# One-line logline per kingdom. Written for this workbook — the slate itself has no
# single-sentence pitch, and a page needs one at the top to be usable at a glance.
LOGLINES = {
    "01": "A crushed quarry boy who cannot read teaches a dead empire's stones to carry water again — and takes the two-headed eagle back from the men selling it.",
    "02": "An old gurukkal, stripped of his school, his students and even his elephant, must give up his last illusion about the boy he raised in order to win them all back.",
    "03": "A half-deaf honey gatherer sings one imperfect pitch — the swarms answer it, and no machine can copy it.",
    "04": "A widowed health worker counts her poisoned district door to door until the numbers become a verdict that legal crime cannot survive.",
    "05": "A blind sound engineer, trapped inside a scam farm, becomes the one man alive who can hear the difference between a person and their forgery.",
    "06": "An exiled cane cutter climbs the one fort wall nobody can climb, then hauls up every indebted cutter behind him.",
    "07": "A forest guard jailed for a poaching he did not do hunts the hunters of the lioness he hand-raised, one pugmark at a time.",
    "08": "A seventeen-year-old water diviner, left behind in an emptied desert village, fights to keep the last nine bustards and the last well alive together.",
    "09": "A blacklisted fisherman shields the whale shark his own village came to kill — and it carries him back to the sea that banned him.",
    "10": "An evicted tracker must read twelve signs to spare a man-eater and expose the mining lease that emptied his forest.",
    "11": "Nine years jailed for nothing, a Bastar blacksmith comes home to a village that fears him and arms it with tools instead of guns.",
    "12": "A chariot carpenter who lost his wife and both children to one cyclone builds the rath that carries everybody else's grief.",
    "13": "A one-armed crab collector holding the last living map of the Sundarbans stands between the mangrove and the men selling its drowning.",
    "14": "A Musahar stone-breaker who taught himself to read from discarded newspaper builds a free library and breaks the mafia that sells futures.",
    "15": "A sacked schoolteacher whose consent signature was forged wins a forest back with a minute book and a bird that learned a dead man's voice.",
    "16": "A tsunami orphan never once allowed into the water dives without gear to prove that a dugong nobody believes in is still there.",
    "17": "A boatman who walked nine hundred kilometres home reads the river floor by sound and raises what the award-winning cleaners dumped.",
    "18": "A girl pulled out of school to fetch water becomes the fastest person on the mountain, and outruns the men hunting her musk deer.",
    "19": "An athlete everyone buried in an avalanche walks back down a ghost, and reads snow well enough to break the cartel that priced out her family.",
    "20": "Banned on a lie and disowned at his own father's akhara gate, a wrestler re-enters through the one door nobody guards — the open village dangal.",
    "21": "A bankrupt farmer, newly clean, sows the one old seed he never sold and grows a crop where nothing grows any more.",
    "22": "A sixty-two-year-old exile returns to a house that is no longer his with forty salvaged manuscripts and a script only eleven living people can read.",
    "23": "A flood refugee from an island no map admits raises an orphaned rhino calf, and has to release it to prove that he himself exists.",
    "24": "A young man mocked into silence for his stammer, forbidden the hornbill headdress that is his by right, carves a beak so perfect the tradition survives without the killing.",
    "25": "A kneecapped footballer, blamed by his own village, turns a youth league into a government — and measures his victory by whether the falcons return.",
    "26": "A dancer who buried his wife and his troupe in one riot steps back into the arena to make two sides stand on the same ground.",
    "27": "The clan's youngest daughter, who signed away its ancestral land on a forged translation, measures the water until the acid's path names its owner.",
    "28": "A bamboo farmer ruined by the rat flood, physically unable to refuse anyone, watches his village turn that same virtue into a weapon.",
    "29": "A dropout whose one invention was patented by his own college builds a better one out of bamboo and junk — and gives the design away free.",
    "30": "An expelled monk carrying other people's bags up his own sacred mountain is the last man who knows the way into the hidden valley, and he will not sell it.",
}

FIELDS = ("Hero", "Zero", "Work", "Totem", "Ancient anchor", "Festival", "V1", "V2", "Winning gift")


def parse_slate(text: str) -> list[dict]:
    kingdoms: list[dict] = []
    region = ""
    current: dict | None = None

    for line in text.splitlines():
        if m := re.match(r"^# ([A-Z][A-Z &]+)\s*$", line):
            region = m.group(1).strip()
            continue

        if m := re.match(r"^## (\d+) · (.+?) — (\S+)(.*)$", line):
            current = {
                "num": m.group(1),
                "state": m.group(2).strip(),
                "mythic": m.group(3).strip(),
                "written": "WRITTEN" in m.group(4),
                "region": region,
            }
            kingdoms.append(current)
            continue

        if current and (m := re.match(r"^- \*\*(.+?):\*\* (.+)$", line)):
            current[m.group(1)] = m.group(2).strip()

    return kingdoms


def split_hero(raw: str) -> tuple[str, str, str]:
    """'Name → **Title** · ♂ · 19' -> (name, title, '♂ · 19')."""
    name, _, rest = raw.partition("→")
    parts = [p.strip() for p in rest.split("·")]
    title = parts[0].replace("**", "") if parts else ""
    return name.strip(), title, " · ".join(parts[1:])


def split_villain(raw: str) -> tuple[str, str]:
    """'Name → *Epithet* — description' -> ('Name → Epithet', description)."""
    head, sep, tail = raw.partition("—")
    return (head.strip(), tail.strip()) if sep else ("", raw.strip())


def inline(md: str) -> str:
    """Markdown emphasis -> HTML, everything else escaped."""
    out = html.escape(md)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    out = re.sub(r"\*(.+?)\*", r"<i>\1</i>", out)
    return out


def strip_md(md: str) -> str:
    return inline(md).replace("<b>", "").replace("</b>", "").replace("<i>", "").replace("</i>", "")


def page(k: dict) -> str:
    hero_name, hero_title, hero_meta = split_hero(k["Hero"])
    v1_name, v1_desc = split_villain(k["V1"])
    v2_name, v2_desc = split_villain(k["V2"])
    logline = LOGLINES.get(k["num"], "")
    badge = '<span class="written">WRITTEN</span>' if k["written"] else ""

    def row(label: str, value: str) -> str:
        return f'<div class="row"><div class="lbl">{label}</div><div class="val">{inline(value)}</div></div>'

    villain = lambda tag, name, desc: (
        f'<div class="vil"><div class="vtag">{tag}</div>'
        f'<div><div class="vname">{strip_md(name)}</div>'
        f'<div class="vdesc">{inline(desc)}</div></div></div>'
    )

    return f"""
<section class="page">
  <header class="head">
    <div class="num">{k['num']}</div>
    <div class="titles">
      <h1>{html.escape(k['state'])}</h1>
      <div class="mythic">{html.escape(k['mythic'])}</div>
    </div>
    <div class="tags"><span class="region">{html.escape(k['region'])}</span>{badge}</div>
  </header>

  <p class="logline">{html.escape(logline)}</p>

  <div class="cols">
    <div class="card hero">
      <div class="cardtag">Hero</div>
      <div class="hname">{html.escape(hero_name)}</div>
      <div class="htitle">→ {html.escape(hero_title)}<span class="hmeta">{inline(hero_meta)}</span></div>
      {row("Zero", k["Zero"])}
      {row("Work", k["Work"])}
      {row("Gift", k["Winning gift"])}
    </div>

    <div class="card villains">
      <div class="cardtag">Villains</div>
      {villain("V1", v1_name, v1_desc)}
      {villain("V2", v2_name, v2_desc)}
    </div>
  </div>

  <div class="card wide">
    {row("Totem", k["Totem"])}
    {row("Anchor", k["Ancient anchor"])}
    {row("Festival", k["Festival"])}
  </div>

  <div class="notes">
    <div class="noteshead">Notes</div>
    <div class="rules"></div>
  </div>

  <footer class="foot">Age of Mythos · Volume I Maha Parva · Chapter 1 — The 30-Kingdom Slate · {k['num']} / 30</footer>
</section>
"""


def contents(kingdoms: list[dict]) -> str:
    rows = []
    for k in kingdoms:
        hero_name, hero_title, _ = split_hero(k["Hero"])
        mark = "✓" if k["written"] else ""
        rows.append(
            f"<tr><td class=\"c-n\">{k['num']}</td><td class=\"c-k\">{html.escape(k['state'])}"
            f"<span class=\"c-m\">{html.escape(k['mythic'])}</span></td>"
            f"<td class=\"c-h\">{html.escape(hero_name)}</td>"
            f"<td class=\"c-t\">{html.escape(hero_title)}</td>"
            f"<td class=\"c-w\">{mark}</td></tr>"
        )
    return f"""
<section class="page cover">
  <div class="coverwrap">
    <div class="kicker">Age of Mythos · Volume I — Maha Parva</div>
    <h1 class="covertitle">Chapter 1<br><span>The 30-Kingdom Slate</span></h1>
    <p class="coversub">A working sheet. One page per kingdom — hero, villains, totem, anchor,
    festival and the winning gift — with room to write.</p>
  </div>
  <table class="toc">
    <thead><tr><th>#</th><th>Kingdom</th><th>Hero</th><th>Canon title</th><th></th></tr></thead>
    <tbody>{''.join(rows)}</tbody>
  </table>
  <footer class="foot">Contents</footer>
</section>
"""


# Print-legibility rules for this sheet: body copy never below 10.5pt, label caps never
# below 7.5pt, and every ink colour at least mid-tone — light tan on cream reads as blur
# on paper and on screen. Cards sit on white so text keeps maximum contrast.
CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
  color: #14110e; background: #fff;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
  text-rendering: geometricPrecision;
}
.page {
  width: 210mm; height: 297mm; padding: 13mm 14mm 9mm;
  page-break-after: always; break-after: page;
  display: flex; flex-direction: column; position: relative;
}
.page:last-child { page-break-after: auto; break-after: auto; }

/* ---- header ---- */
.head { display: flex; align-items: flex-start; gap: 5mm; border-bottom: 2pt solid #14110e; padding-bottom: 2.5mm; }
.num { font-size: 27pt; font-weight: 700; letter-spacing: -1pt; color: #9c5f36; line-height: 1; padding-top: 1mm; }
.titles { flex: 1; }
.head h1 { margin: 0; font-size: 22pt; line-height: 1.05; letter-spacing: -0.3pt; }
.mythic { font-size: 11.5pt; font-style: italic; color: #4a4038; margin-top: 0.8mm; }
.tags { text-align: right; padding-top: 1.5mm; white-space: nowrap; }
.region, .written {
  display: inline-block; font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: 7.5pt; letter-spacing: 0.9pt; text-transform: uppercase; font-weight: 700;
  padding: 1mm 2mm; border: 0.9pt solid #6b5c4b; color: #3d3428; border-radius: 1mm;
}
.written { border-color: #3c6642; color: #fff; background: #3c6642; margin-left: 1.5mm; }

.logline { margin: 3.5mm 0; font-size: 12.5pt; line-height: 1.38; font-style: italic; color: #14110e;
  border-left: 3pt solid #9c5f36; padding-left: 4mm; }

/* ---- cards ---- */
.cols { display: flex; gap: 3.5mm; }
.cols > .card { flex: 1; }
.card { border: 0.9pt solid #a8998a; border-radius: 1.5mm; padding: 2.8mm 3.2mm; background: #fff; }
.card.wide { margin-top: 3.5mm; }
.cardtag {
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 7.5pt;
  letter-spacing: 1.1pt; text-transform: uppercase; font-weight: 700; color: #9c5f36; margin-bottom: 1.8mm;
}
.hname { font-size: 14.5pt; font-weight: 700; line-height: 1.15; }
.htitle { font-size: 11pt; color: #7d4a25; font-style: italic; margin: 0.6mm 0 2.4mm; }
.hmeta { color: #3d3428; font-style: normal; font-size: 9.5pt; margin-left: 2mm; }

.row { display: flex; gap: 2.5mm; margin-top: 1.7mm; }
.lbl {
  flex: 0 0 16mm; font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: 7.5pt; letter-spacing: 0.6pt; text-transform: uppercase; font-weight: 700;
  color: #5c4e3e; padding-top: 1mm;
}
.val { flex: 1; font-size: 10.6pt; line-height: 1.38; }
.val i { color: #3d3428; }

.vil { display: flex; gap: 2.5mm; margin-bottom: 2.6mm; }
.vil:last-child { margin-bottom: 0; }
.vtag {
  flex: 0 0 7mm; height: 7mm; border-radius: 50%; background: #241f1a; color: #fff;
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 8pt; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}
.vname { font-size: 11pt; font-weight: 700; line-height: 1.2; }
.vdesc { font-size: 10.6pt; line-height: 1.38; color: #14110e; margin-top: 0.7mm; }

/* ---- handwriting space ---- */
.notes { flex: 1; margin-top: 4mm; display: flex; flex-direction: column; min-height: 46mm; }
.noteshead {
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 7.5pt;
  letter-spacing: 1.1pt; text-transform: uppercase; font-weight: 700; color: #5c4e3e;
  border-top: 0.9pt solid #a8998a; padding-top: 2mm;
}
.rules {
  flex: 1; margin-top: 2mm;
  background-image: repeating-linear-gradient(to bottom, transparent 0, transparent 8.2mm, #bdb0a0 8.2mm, #bdb0a0 8.45mm);
}

.foot {
  margin-top: 2.5mm; font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: 7.5pt; letter-spacing: 0.5pt; color: #6b5c4b; text-transform: uppercase;
}

/* ---- cover + contents ---- */
.coverwrap { border-bottom: 2pt solid #14110e; padding-bottom: 5mm; }
.kicker { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 8.5pt;
  letter-spacing: 1.8pt; text-transform: uppercase; color: #9c5f36; font-weight: 700; }
.covertitle { font-size: 27pt; line-height: 1.05; margin: 2.5mm 0 0; letter-spacing: -0.6pt; }
.covertitle span { color: #7d4a25; font-style: italic; }
.coversub { font-size: 11pt; line-height: 1.4; color: #14110e; max-width: 135mm; margin: 3mm 0 0; }
.toc { width: 100%; border-collapse: collapse; margin-top: 4.5mm; font-size: 9.2pt; line-height: 1.25; }
.toc th {
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 7.5pt;
  letter-spacing: 0.9pt; text-transform: uppercase; color: #5c4e3e; text-align: left;
  border-bottom: 0.9pt solid #6b5c4b; padding-bottom: 1.5mm;
}
.toc td { padding: 1.1mm 1.5mm 1.1mm 0; border-bottom: 0.5pt solid #cfc4b4; vertical-align: baseline; }
.c-n { color: #9c5f36; font-weight: 700; width: 8mm; }
.c-k { font-weight: 700; width: 70mm; }
.c-m { color: #5c4e3e; font-style: italic; font-weight: 400; margin-left: 2mm; }
.c-h { width: 44mm; }
.c-t { font-style: italic; color: #7d4a25; }
.c-w { text-align: right; color: #3c6642; font-weight: 700; width: 6mm; }
.cover .foot { margin-top: auto; }
"""


def main() -> int:
    if not SLATE.exists():
        sys.exit(f"slate not found: {SLATE}")

    kingdoms = parse_slate(SLATE.read_text(encoding="utf-8"))
    if not kingdoms:
        sys.exit("parsed 0 kingdoms — has the slate format changed?")

    missing = [f"{k['num']} {k['state']}: {f}" for k in kingdoms for f in FIELDS if f not in k]
    if missing:
        sys.exit("incomplete rows:\n  " + "\n  ".join(missing))

    body = contents(kingdoms) + "".join(page(k) for k in kingdoms)
    doc = (
        "<!doctype html><html><head><meta charset='utf-8'>"
        "<title>Chapter 1 — The 30-Kingdom Slate</title>"
        f"<style>{CSS}</style></head><body>{body}</body></html>"
    )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp_html = OUT_DIR / ".kingdom-slate-workbook.html"
    tmp_html.write_text(doc, encoding="utf-8")

    subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={OUT_PDF}", tmp_html.as_uri()],
        check=True, capture_output=True,
    )
    tmp_html.unlink()

    print(f"{len(kingdoms)} kingdoms → {OUT_PDF.relative_to(ROOT)}  ({OUT_PDF.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
