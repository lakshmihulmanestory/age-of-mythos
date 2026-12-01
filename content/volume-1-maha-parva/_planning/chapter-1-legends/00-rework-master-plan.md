# Chapter 1 — "Rise of Legends" Full Rework · MASTER PLAN

> **Purpose.** Replace the current short screenplay-style Chapter 1 files (500–3,200 words) with **30 standalone, full-length legend novellas** — one per kingdom — each set in **2026 India**, rooted in the real state that kingdom maps to, anchored to that state's ancient Hindu/epic history, and built around a hero who **rises from nothing to legend**.
>
> **Status:** Plan locked · Story 1 (Karnataka) written · 29 remaining.

---

## 1. The Non-Negotiable Rules

Every one of the 30 stories MUST satisfy all of these. If a draft breaks one, it gets rewritten.

### R1 — Set in 2026, in a real Indian state
The kingdom is the mythic name; the ground under it is the **real state**, in **2026**. Real districts, real rivers, real crops, real trains, real phone networks, real politics-shaped-pressures. A reader from that state must nod and say *yes, that is my place.*

### R2 — Ancient anchor, explicitly named
Each story carries a **named ancient reference** — a dynasty, an epic figure, a temple, a sage, a battle — belonging to that state. It is not decoration. The hero's rise **rhymes** with it, and at least one character says the connection out loud.
*Example: Karnataka → Vijayanagara Empire, Krishnadevaraya, sage Vidyaranya, the fall at Talikota (1565).*

### R3 — Ground Zero → Legend
The spine is always **the rise**. Three legal shapes:
- **(a) Born with nothing** — poor, orphaned, casteless, landless, unlettered.
- **(b) Had everything, lost it all** — falls to zero on the page, then climbs.
- **(c) Wins a place by contest** — a competition, trial, election, or ordeal makes them leader of a community.
No hero may start already powerful. **The reader must see them at zero.**

### R4 — Two villains, escalating
**Villain-1** is defeated at roughly the 70% mark. That victory **causes or reveals Villain-2**, who is *bigger, cleverer, and more respectable*. Story ends with Villain-2 standing — or newly risen — and the hero facing a challenge larger than the one they just won. This is what hands the reader into Chapter 2.

### R5 — The villain must genuinely look unbeatable
Somewhere in the middle third there is a **"we cannot win this" chapter** — the hero loses badly, publicly, and the reader believes it. Villains are competent, charming, and *right about something*. No cardboard.

### R6 — One unique animal totem per kingdom, and a unique *way* it appears
No two kingdoms share an animal. **And no two kingdoms use the animal the same way** — vary the mode: living companion / wild encounter / emblem carved in stone / tattoo / folk song / a machine named after it / an extinct one that returns / one that is hunted / one that is feared before it is loved. See [01-kingdom-slate.md](01-kingdom-slate.md).

### R7 — Thirty different lives
Every hero has a **different profession and starting station** — sculptor, fisherman, farmer, weaver, professor, athlete, coder, mahout, nurse, tribal forest-guard, truck driver, wrestler, student, beekeeper, ferryman… No repeats. Different ages too (17 to 62).

### R8 — All thirty male-led
**Changed 2026-11-30 by the Lore Master:** every one of the thirty heroes is male. (Before this date the rule was "25 male-led, 5 female-led", with Tamil Nadu, Uttarakhand, Andhra Pradesh, Himachal Pradesh and Meghalaya female-led.) The rules for the change are in `../08-all-male-heroes-rewrite.md`. The design rows for those five kingdoms in `01-kingdom-slate.md` still describe a woman and must be redesigned before their legends are written.

### R9 — Completely unrelated to each other
Chapter 1 stories **do not cross over**. No shared characters, no shared villains, no "meanwhile in Kerala." Each is a closed book. (They converge only in Chapter 2, when the 30 come under one roof.) The *only* permitted shared thread is a single unexplained sign in the sky/earth in the final pages — the seed of Chapter 2 — worded differently in every story.

### R10 — Indian sentiment, fully felt
Mother, father, siblings, food, festival, debt, marriage pressure, migration, the village that watches. The emotional weight is family, not spectacle. Give every hero a **mother-or-father scene that hurts.**

### R11 — Simple to read
Short sentences. Plain words. Tell it like a story told aloud. A twelve-year-old and a sixty-year-old should both follow it without stopping. **No dense literary paragraphs.**

### R12 — Length
**8,000–15,000 words** standard. Up to 30,000 permitted where the story earns it. Never below 8,000.

---

## 2. The Story Skeleton (12 movements)

Use this order every time; vary the flavour, never the function.

| # | Movement | What it does |
|---|---|---|
| 1 | **The Land** | Open on the kingdom itself — geography, season, smell, sound. Establish the real state. |
| 2 | **The Life** | Ordinary day. Work, food, family, money problems. Culture shown by living it, not describing it. |
| 3 | **The Festival** | A real festival of that state, fully staged. This is where the whole community is visible at once. |
| 4 | **The Old Story** | An elder tells the ancient reference (R2) as a bedtime story / temple story / school lesson. Plant the rhyme. |
| 5 | **The Wound** | The hero is knocked to zero. Death, loss, exile, humiliation, debt, betrayal. |
| 6 | **The Villain Revealed** | Villain-1 shown at full strength — and shown to be *liked* by many. |
| 7 | **The Totem** | The animal enters properly. Not as a mascot — as a turning point. |
| 8 | **The Crushing** | The hero tries and is destroyed. Publicly. The "we cannot win" chapter (R5). |
| 9 | **The Rebuilding** | Slow. Skill, allies, a plan. Earned, not gifted. The community starts to move. |
| 10 | **The Victory** | Villain-1 falls — by the hero's *specific* gift, never by luck or a lucky punch. |
| 11 | **The Naming** | The community gives the hero the **mythic title** (canon name). This is the legend-birth. |
| 12 | **The Bigger Shadow** | Villain-2 rises. Last line lands like a door opening. |

---

## 3. Names: modern person, earned legend-title

The canon names in `Volume-1-Kingdoms-Index.csv` (Tungabhadra, Vajramukha, Kasturinatha…) are **not birth names** — they are the **titles the people give the hero at movement 11.** Every hero therefore has:

- a **real modern regional birth name** (what the mother calls them), and
- the **canon mythic title** (what the kingdom calls them afterwards).

This keeps every existing CSV row, image filename, emblem, and website link valid. **Do not rename anything in the CSV.**

Same for villains: a modern name, plus the canon asura-title the frightened public gives them.

---

## 4. Highlighting & Print Format

Every story file opens with a **Cast Legend**, then uses colour spans + a role emoji throughout. Colours are chosen to stay legible in light mode, dark mode, and greyscale print; the emoji carries the meaning if colour is lost.

### Role palette (fixed across all 30 stories)

| Role | Emoji | Hex | Use |
|---|---|---|---|
| Hero | 🟥 | `#C1121F` | The rising legend |
| Villain-1 | 🟪 | `#6A2C91` | First antagonist |
| Villain-2 (bigger) | ⬛ | `#1B1B1B` | The shadow that rises at the end |
| Mother | 🟩 | `#2A9D3F` | |
| Father | 🟦 | `#1D6FB8` | |
| Sibling | 🟫 | `#8B5E3C` | Brother / sister |
| Heroine / partner | 🟨 | `#C99700` | |
| Mentor / elder | 🟧 | `#E07A1F` | Guru, grandmother, coach |
| Ally / crew | 🔷 | `#0E9594` | Friends, team, community leads |
| Totem animal | 🐾 | `#7A5C2E` | The kingdom's creature |

### Markup pattern

```markdown
🟥 <span style="color:#C1121F"><b>Chandrahasa Naik</b></span> was nineteen the year the river went quiet.
```

**First mention** of any character gets emoji + span + bold. **Later mentions** get emoji + span (no bold), so the page stays readable.

### Verify-lines

Any line containing a real-world fact that should be fact-checked before print — a date, a place name, a festival detail, a historical claim — is marked:

```markdown
> ⚠️ <u><b>VERIFY:</b></u> The Battle of Talikota is dated 1565; confirm the Kannada name used locally.
```

These sit as blockquotes so they stand out on paper and can be stripped in one pass later.

### Per-story file header

```markdown
---
title: "..."
subtitle: "<Kingdom> — <State>"
kingdom: <folder>
region: <region>
hero_birth_name: "..."
hero_title: "..."        # canon CSV name
villain_1: "..."
villain_2: "..."
totem: "..."
ancient_anchor: "..."
words: ~
status: draft | reviewed | final
---
```

---

## 5. Where files go

New long-form story is written to a **new file beside** the existing short one — the old draft is never deleted until you approve the replacement.

```
content/volume-1-maha-parva/chapter-1-rise-of-legends/bharatavarsha/regions/
  <region>/<kingdom>/stories/<story-slug>/
      story.md            <- OLD short version (untouched)
      story-deep-dive.md  <- OLD notes (untouched)
      legend.md           <- NEW full-length story
```

After all 30 are approved: delete the old `story.md` files, rename `legend.md` → `story.md`, then **re-run `tools/build_site.py`** so the nav/reading-order picks up the new pages.

---

## 6. How to run this across many sessions

The work queue lives in [02-resumable-queue.md](02-resumable-queue.md). It is a checklist of 30 atomic tasks in a fixed order.

**To continue in any future session, say:**

> "Continue the Chapter 1 legend rework. Read `_planning/chapter-1-legends/02-resumable-queue.md`, do the next N unchecked kingdoms."

Rules for the runner:
1. **One kingdom = one atomic task.** Never leave a story half-written at the end of a session.
2. Before writing, **read the slate row** for that kingdom in `01-kingdom-slate.md` and the existing `story.md` (for canon details worth keeping — weapons, emblems, place names already used in images).
3. **After finishing each story: tick the box in the queue** and write the final word count into it. That tick is the only source of truth for progress.
4. Do **not** batch more than **3 stories per session** — quality drops and the totems start repeating.
5. If a story would break a rule in §1, stop and flag it rather than shipping it.

---

## 7. Definition of done (per story)

- [ ] 8,000+ words
- [ ] Cast Legend present, all characters colour-coded
- [ ] All 12 movements present in order
- [ ] Named ancient anchor, said aloud by a character
- [ ] Real festival staged in full
- [ ] Villain-1 defeated; Villain-2 standing at the end
- [ ] A genuine "we cannot win" chapter
- [ ] Totem animal unique + used in a mode no other story uses
- [ ] Hero visibly at zero before rising
- [ ] Mother/father scene that hurts
- [ ] Canon title conferred on the page (movement 11)
- [ ] `⚠️ VERIFY` lines marked on every checkable real-world claim
- [ ] Queue box ticked with word count
