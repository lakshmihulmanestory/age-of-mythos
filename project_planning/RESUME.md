# Age of Mythos — Where We Are and What Is Next

**Checked against the files on disk: 2026-11-29.**
This page replaces the old May 2026 checkpoint, which described a folder layout (`data/heroes.csv`, `karnataka-portrait.html`, 28 kingdoms) that no longer exists.

The detailed task lists live in `content/volume-1-maha-parva/_planning/`. This page is the plain-language summary of them.

---

## 1. The short version

- **Volume I (Maha Parva, India) is written from start to end as a first draft.** All four chapters can be read on the website, in English and Kannada, with audio.
- **None of it has been signed off.** Five review points are waiting for the Lore Master.
- **The Chapter 1 rewrite into full-length legends has barely started: 1 of 30.**
- **The project has been idle for three months.** Last commit: 4 August 2026. Last file added: 29 August 2026.
- **One decision blocks the main writing work** — the Chapter 1 rewrite changes heroes and animals that Chapters 2–4 depend on. See §4.

---

## 2. What is done

### Story

| Chapter | What exists | Words (English) | State |
|---|---|---:|---|
| 1 — Rise of Legends (original) | Short story for each of the 30 kingdoms | about 25,000 in the 27 `story.md` files; Tamil Nadu and Assam are HTML only | Complete, but being replaced by the rewrite |
| 1 — Rise of Legends (rewrite) | Karnataka only — *The Boy Who Carved the River Back* | about 13,500 | **1 of 30**, draft |
| 2 — Civil War | Story, identity, rules and index page for all 30 kingdoms; catalogue of 30 Void Maw signs; closing image | 178,468 | All written; not reviewed |
| 3 — Rise of Beasts | Stories for the 6 Regional Dominants; Sanctuary, Aftermath and Fourth Herald pages | 27,147 | Spine written; absorbed kingdoms not written |
| 4 — The Great Epic | Maha-Adhipati story, Void Maw page, Kurukshetra page, Grand Council, Epilogue, The Return at Sagara-Ratna | 13,962 | Spine written; side stories not written |

Master checklist for Chapters 2–4: **165 tasks done, 43 open.**

### Everything built around the story

| Item | Count |
|---|---|
| Kannada translations | 72 stories (30 + 30 + 6 + 6) and the complete saga |
| English audio | 75 files |
| Kannada audio | 74 files |
| Print PDFs | 8 chapter books (English and Kannada), 38 by-region booklets, 6 planning PDFs, a 31-page Chapter 1 kingdom workbook |
| Kids' 5-minute story books | 7 titles, each in English and Kannada |
| Images | 270 kingdom pictures on disk; 491 picture prompts written |
| Website | Running app with a reader, light and dark mode, audio, search, characters page |
| Planning | Master plan, kingdom reference, relationship graph, a plan per chapter, cast restructure, Chapter 1 rewrite plan with all 30 stories designed |
| Volumes II–VI | Placeholder pages only |

---

## 3. What is not done

**Chapter 1 rewrite** — 29 legends (8,000–15,000 words each), then 8 final-pass tasks. Next in the queue: Kerala, Tamil Nadu, Andhra Pradesh.

**Chapter 3** — the pages showing how the 24 other kingdoms fall under the six Dominants (tasks 3A.2 to 3F.2), six CSV updates, the council page (3H), the six-region map (3I).

**Chapter 4** — five stories for the other Dominants (4E), four Herald redemption stories (4F), the Sanctuary seat-forging page (4B).

**Maps** — Kashmir and Andaman have never been drawn onto the global map (BF.4, BF.8). The Chapter 2 faction map (2Z.4) is also missing. Deferred since 18 May 2026.

**Images** — 13 kingdoms have no kingdom pictures: Arunodaya-Kshetra, Beyul-Kshetra, Dandakaranya, Dzukou-Rashtra, Hridaya-Sthana, Kalinga-Chakra, Megha-Maata, Sagara-Ratna, Sangai-Nata, Sundara-Vana, Tlawmngaihna-Desh, Tri-Pura, Vana-Agni.

**Volume I wrap** — root page update, cover or poster, final check for broken links (W1 to W4).

**Not saved in git** — the `hand_writting/` folders, the kingdom workbook PDF, the six planning PDFs, two PDF build tools, `image-prompts/GOD-PROMPTS.md`, and changes to `Volume-1-Kingdoms-Index.csv` and `.gitignore`.

---

## 4. Decisions needed from the Lore Master

### A. The Chapter 1 rewrite contradicts Chapters 2–4 — decide this first

The rewrite makes Chapter 1 **25 male heroes and 5 female heroes**, each kingdom with **its own animal**. Chapters 2–4 were written on the older Chapter 1, which has **14 female heroes** and shared animals.

- **Nine heroes change from female to male:** Karnataka, Maharashtra, Rajasthan, West Bengal, Odisha, Haryana, Assam, Nagaland, Chhattisgarh.
- **Many animals change.** Karnataka goes from elephant to Gandabherunda, Tamil Nadu from Nilgiri tahr to rock bee, Uttar Pradesh from barasingha to Gangetic dolphin.
- **It is already visible.** In the finished Karnataka legend, "Tungabhadra" is the title given to a quarry boy whose sign is the Gandabherunda. In Chapter 2, Tungabhadra is a woman who dies and passes her *elephant* bond to Krishnadevaraya-Bhrata.

The choice:

1. **The new legends are canon.** Chapters 2–4 then need a continuity rewrite, and the Kannada text, audio and PDFs need to be made again.
2. **The old Chapter 1 stays canon.** The legends become a separate "2026 retelling" and must be adjusted to keep the old genders and animals.

**Recommendation:** option 1, tested on Karnataka before committing. Rewrite the Chapter 2 Karnataka story to match the new legend and see how much has to change. That one test tells us the cost for the other 29.

### B. Five reviews waiting

| Task | What needs your yes or no |
|---|---|
| BF.10 | Chapter 1 back-fill (Kashmir and Andaman) accepted |
| 2A.5 | Karnataka Chapter 2 pilot — voice, pace, length |
| 2Z.5 | Chapter 2 complete |
| 3K | Chapter 3 complete |
| 4I | Volume I complete |

### C. Smaller questions

- **Maps:** draw Kashmir and Andaman now, or leave until the wrap?
- **Task 4E has the wrong names.** It lists Jagannathi, Shivagati and Kamalavarna. By the locked cast, the stories belong to Jagannath-Bandhu (Odisha), Simhavikrama (Gujarat) and Moirangthem (Manipur). Confirm and the task will be corrected.

---

## 5. What to do next, in order

1. **Save the unsaved work to git.** Ten minutes. Nothing written since August is protected.
2. **Decide §4A.** Everything in the Chapter 1 rewrite waits on this.
3. **Run the Karnataka test** if option 1 is chosen: bring Chapter 2 Karnataka in line with the new legend.
4. **Write the next legends** — Kerala, then Tamil Nadu, then Andhra Pradesh. No more than three per session. The South batch (five stories) is the first real milestone.
5. **Give the five reviews in §4B**, starting with 2A.5, because the pilot sets the voice for everything after it.
6. **Fix task 4E, then write 4E and 4F** — nine short stories that complete Chapter 4.
7. **Write the Chapter 3 fold pages** — one region at a time, six sessions.
8. **Maps, missing images, then the Volume I wrap.**

### Weekend-sized goals

- Weekend 1: git save; decision on §4A; Karnataka test.
- Weekend 2: Kerala legend.
- Weekend 3: Tamil Nadu legend.
- Weekend 4: Andhra Pradesh legend; review of the Karnataka Chapter 2 pilot.
- Weekend 5: Telangana legend — South batch complete.

---

## 6. Where to look

| For | Open |
|---|---|
| Chapter 1 rewrite queue | `content/volume-1-maha-parva/_planning/chapter-1-legends/02-resumable-queue.md` |
| Design of each Chapter 1 legend | `content/volume-1-maha-parva/_planning/chapter-1-legends/01-kingdom-slate.md` |
| Chapters 2–4 task list | `content/volume-1-maha-parva/_planning/06-resumable-tasks.md` |
| Contradictions found so far | the last section of `06-resumable-tasks.md` |
| Fresh numbers at any time | run `python3 tools/mythos_status.py` |
