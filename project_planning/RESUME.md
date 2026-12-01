# Age of Mythos — Where We Are and What Is Next

**Checked against the files on disk: 2026-11-29; hero-gender section updated 2026-11-30.**
This page replaces the old May 2026 checkpoint, which described a folder layout (`data/heroes.csv`, `karnataka-portrait.html`, 28 kingdoms) that no longer exists.

The detailed task lists live in `content/volume-1-maha-parva/_planning/`. This page is the plain-language summary of them.

---

## 1. The short version

- **Volume I (Maha Parva, India) is written from start to end as a first draft.** All four chapters can be read on the website, in English and Kannada, with audio.
- **None of it has been signed off.** Five review points are waiting for the Lore Master.
- **The Chapter 1 rewrite into full-length legends has barely started: 1 of 30.**
- **Work restarted on 29 November 2026** after three idle months: every story now has its own folder, and on 30 November all thirty heroes were made male across all four chapters.
- **Open questions remain** on wording, kingdom animals and plot contradictions between chapters. See §4.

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

**Audio and pictures after the male rewrite** — narration in English and Kannada is deferred (task W5); pictures of the fourteen heroes (W6) and a native read of the Kannada edits (W7) are open.

**Git** — the reorganisation and the male rewrite are committed on the branch `all-male-heroes-and-story-folders`. It is not merged into `main` and not pushed.

---

## 4. Decisions needed from the Lore Master

### A. Hero gender — decided 2026-11-30; follow-ups open

**Decided:** all thirty heroes are male. The fourteen kingdoms that had a female hero were rewritten in all four chapters, English and Kannada, and the shared data, the planning files and the Kingdoms Index now match. Rules, per-kingdom decisions and status are in `content/volume-1-maha-parva/_planning/08-all-male-heroes-rewrite.md`.

**Renamed 2026-12-01:** ten of the fourteen now carry a masculine name everywhere (Krishnavenu, Dandakarna, Kurukshetrapala, Himavan, Meghanada, Jagannatha, Mrigatrishnu, Kurinjiselvan, Kasturinatha, Sundarvak) — table in §9 of the rule sheet. File names keep the old names.

Still open after that rewrite:

- **Audio and pictures** for the fourteen still belong to the old versions, in all four chapters. Audio is deferred.
- **Kingdoms Index:** the `main_actor` and `my_ref` columns for the fourteen still name actresses; Chapter 3 rows for Karnataka, Odisha and Gujarat still list villains who die in Chapter 2.
- **Dzulevira's step-back title** "Naga-Pita" (was "Naga-Mata") was coined for the planning files and needs approval.
- **Chapter 3–4 wording to approve:** Kamalavarna as Moirangthem's cousin (was wife); the Kamakhya "co-priesthood seat"; "The fallen brother witnesses"; Aranya-Pita; Kurinjiselvan-Ayya. Listed in §8 of the rule sheet.
- **Plot contradictions between chapters** found during the rewrite and left as they are: which of Shivagati and Vanaraksha is older; Hampi-of-the-Bronze (girl of 11 or boy of 15); Meghanada alive in Chapter 3 after dying in Chapter 2; the date and manner of Krishnavenu's death; Sundarvak and Kala-Nadi's ages. Also in §8.
- **Plot changes to approve:** Haryana (marriage to the villain → sworn brotherhood), Nagaland (father "wanted a warrior son, got a dreamer"), Meghalaya (successor is now "first inheritor from outside the bloodline"), West Bengal (late husband → late wife Dipa Choudhury; the sister passing as her brother).
- **Names to decide:** Mrigatrishnu's birth name "Padmavati"; forms of address "Bopai", "Kunwar", "Deva", "-babu"; the Mahabharata parallels (Draupadi, Kunti, Gandhari) on heroes who are now men.
- **Other characters to decide:** Saraswati of Gujarat (still a female state-hero in Chapter 2), Himgarbha (female regional leader, "once the Snow Ghost"), Kamalavarna's daughter Padmini, Bhoomi-Takshaka (a woman in Chapter 2, a man in the new Karnataka legend).
- **Still unresolved from before:** the kingdom animals differ between the Chapter 1 legend designs and Chapters 2–4 (Karnataka: Gandabherunda against elephant), and the Chapter 1 short stories name most villains differently from Chapters 2–4.
- **Stale Chapter 1 kingdom pages:** nine kingdoms' overview, identity and rules pages name a placeholder hero and kingdom — Assam (Joymati), Haryana (Yodhini), Himachal Pradesh (Pahari), Meghalaya (Tirot), Nagaland (Angami), Odisha (Ashoka), Rajasthan (Padmavati), Uttarakhand (Hima), West Bengal (Tagore).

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
- **Task 4E has the wrong names.** It lists Jagannatha, Shivagati and Kamalavarna. By the locked cast, the stories belong to Jagannath-Bandhu (Odisha), Simhavikrama (Gujarat) and Moirangthem (Manipur). Confirm and the task will be corrected.

---

## 5. What to do next, in order

1. **Merge the branch `all-male-heroes-and-story-folders` into `main` and push.**
2. **Answer the open items in §4A** — wording to approve and the plot contradictions.
3. **Redesign the five legend designs that were female-led** (Tamil Nadu, Andhra Pradesh, Uttarakhand, Himachal Pradesh, Meghalaya) before those legends are written.
4. **Write the next legends** — Kerala, then Tamil Nadu, then Andhra Pradesh. No more than three per session. The South batch (five stories) is the first real milestone.
5. **Give the five reviews in §4B**, starting with 2A.5, because the pilot sets the voice for everything after it.
6. **Fix task 4E, then write 4E and 4F** — nine short stories that complete Chapter 4.
7. **Write the Chapter 3 fold pages** — one region at a time, six sessions.
8. **Maps, missing images, then the Volume I wrap.**

### Weekend-sized goals

- Weekend 1: merge and push; answers on §4A.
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
| How story folders are laid out, and how to share one | `docs/STORY-FOLDERS.md` |
