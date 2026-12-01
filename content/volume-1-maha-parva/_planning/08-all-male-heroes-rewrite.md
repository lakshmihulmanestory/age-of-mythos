# Volume I — All Thirty Heroes Male · Rewrite Rules

**Decision (Lore Master, 2026-11-30):** the fourteen kingdoms that had a female hero are rewritten with a male hero, in Chapter 1 and Chapter 2. After this, all thirty heroes of Volume I are male.

This overrides rule R8 of `chapter-1-legends/00-rework-master-plan.md` ("25 male-led, 5 female-led").

Chapters 3 and 4 were brought in line on the same day, by the same rules (see §7 and §8).

---

## 1. The fourteen heroes

> **Renamed 2026-12-01.** Ten of these heroes now carry a masculine name — see §9. This sheet keeps the old names in §1–§8 because picture, audio and data file names still use them.

| Kingdom folder | State | Hero (name stays) | Epithet |
|---|---|---|---|
| dharmakshetra-amaravati | Andhra Pradesh | Krishnaveni | The River's Daughter → **The River's Son** |
| ganda-kshetra | Assam | Kamalavarna | The Lotus Shield |
| dandakaranya | Chhattisgarh | Dandakarni | The Forest Fury |
| kurukshetra-bhoomi | Haryana | Kurukshetraa | The Battleground |
| hima-chhaya | Himachal Pradesh | Himavati | The Snow Ghost |
| vijayanagara-reborn | Karnataka | Tungabhadra | The River Queen → **The River King** |
| swarajya-sahyadri | Maharashtra | Shivagati | The Mountain Dancer |
| megha-maata | Meghalaya | Meghanadi | Cloud Thunder |
| dzukou-rashtra | Nagaland | Dzulevira | The Valley Spirit |
| kalinga-chakra | Odisha | Jagannathi | The Wheel Keeper |
| maru-maya | Rajasthan | Mrigatrishna | The Desert Mirage |
| sangam-tamilakam | Tamil Nadu | Kurinjiselvi | The Mountain Bloom |
| deva-bhumi | Uttarakhand | Kasturika | The Musk Bearer |
| sundara-vana | West Bengal | Sundarvani | The Sundarban's Voice |

**All fourteen are men wherever they are mentioned — including when one kingdom's story mentions another kingdom's hero.**

## 2. What does not change

- **The hero's name** *(superseded on 2026-12-01 for ten heroes — see §9)*. These names are titles the people give the hero. Every picture, link, data row and later chapter uses them. Do not rename, respell or masculinise them.
- **Every other character's gender.** Villains, allies, gurus, family, successors and the other sixteen heroes stay exactly as they are.
- **The plot.** Events, deaths, successions, faction splits, dates, places, Void Maw signs, weapons, animals, new characters — all unchanged. A hero who dies in Chapter 2 still dies; the same successor still takes over.
- **Voice, structure and length.** Same headings, same scene order, same sentence style (including the hyphenated "standing-" style of Chapter 2). Length within about 5% of the original. Change only what the gender change requires.
- **Markup.** HTML tags, classes, ids, links, front matter keys and file names stay as they are.

## 3. What changes

- Pronouns and gendered nouns for the hero: she → he, her → his / him, queen → king, daughter → son, sister → brother, mother → father, priestess → priest, matriarch → elder / patriarch, heroine → hero, and so on.
- The two epithets in bold in the table above.
- Physical description, dress and ornament: rewrite to what a man of that region and role would wear. Keep the detail level and the regional accuracy.
- Ritual and social role: where the original role is one only a woman holds, use the nearest real male role in that culture. Do not invent customs.

## 4. Relationships — how to convert them

| Original | Becomes |
|---|---|
| Hero is someone's sister / daughter / mother / aunt / niece | brother / son / father / uncle / nephew |
| Hero has a husband who is a minor or unnamed character | the hero has a wife; keep the role in the plot the same |
| Hero has a husband or lover who is a **named, important** character (a villain, another hero, a successor) | keep that character male; turn the bond into brotherhood — brother-in-law, sworn brother, foster-brother — whichever keeps the betrayal or loyalty in the plot intact |
| Hero is pregnant or gives birth | the hero is the father; the child and the timing stay |
| A matrilineal clan or line | the custom stays matrilineal (descent through mothers). The male hero holds his place as his mother's son, or as the clan's maternal uncle, which is the real seat of male authority in such clans. Adjust a rival's grievance only as far as needed for it to still make sense. |
| Two heroes from the list who were sisters / mother and daughter | brothers / father and son |

Where none of these fits, choose the smallest change that keeps the plot working, and report it.

## 5. Files

Each kingdom has one folder per chapter under `content/volume-1-maha-parva/<chapter>/bharatavarsha/regions/<region>/<kingdom>/`.

**Chapter 1** — edit:
- `stories/<sub-story>/story.md` (the story; where there is none, `stories/<sub-story>.html` is the story)
- `stories/<sub-story>/text/*.txt` (plain copy — make the same changes) and `*.kn.txt` (Kannada)
- `stories/<sub-story>/story-deep-dive.md`, `character.md` if present
- `identity.html`, `rules.html`, `index.html`, `story.html` in the kingdom folder — only where they describe the hero

**Chapter 2** — edit:
- `story.html` (the story), then make the same changes in `story.txt`, then copy `story.txt` over `text/chapter-2-civil-war__<kingdom>.txt` (the two must stay identical)
- `text/chapter-2-civil-war__<kingdom>.kn.txt` (Kannada)
- `identity.html`, `rules.html`, `index.html`, `story-deep-dive.md`

**Kannada:** the Kannada text is a retelling, not a line-by-line translation. Change the hero's pronouns (ಅವಳು → ಅವನು, ಆಕೆ → ಆತ), the verb endings that agree with them (-ಳು → -ನು), and gendered nouns (ರಾಣಿ → ರಾಜ, ಅರ್ಚಕಿ → ಅರ್ಚಕ, ಮಗಳು → ಮಗ …), and apply the same relationship changes as in English.

**Do not touch:** anything in `audio/`, `media/`, `images/`, `kids/`, `handwriting/`; `BRIEF.md`; `legend.md`; `stories/<sub-story>/index.html` (generated); any other kingdom's folder; any shared data file (`data/*.csv`, `js/*.js`, `connections.html`, the Kingdoms Index); anything under `_planning/`. Do not run git.

## 6. Decisions made in each kingdom (2026-11-30)

Stories for all fourteen kingdoms, Chapter 1 and Chapter 2, English and Kannada, are rewritten. These are the choices the writers made; shared data and every other mention must follow them.

| Kingdom · hero | What changed beyond pronouns |
|---|---|
| **Andhra Pradesh · Krishnaveni** | Epithet "The River's Son". Villain Kalaniksha stays female: the twins are **brother and sister** (was twin sisters). 1989 birth record: "a son and a daughter". Addressed "Krishnaveni-garu" (was -amma). Younger brother Bhimavaram calls him "Brother". |
| **Assam · Kamalavarna** | **High Priest of Kamakhya** (was High Priestess); "Cosmic Priest". Kama-Mara stays female: **half-brother and half-sister**; "sister-bond" → **"sibling-bond"**; "sister-pair" → "sibling-pair". Elder and maternal uncle of the matrilineal Chandravamsha line. His mother calls him "Bopai" (was "Maa"). Red dhoti and gold-bordered chador (was sari). Meghanadi is his younger brother, Dzulevira his nephew. |
| **Chhattisgarh · Dandakarni** | Clan role **"forest-father"** (was forest-mother); adoptive **father** of the girl Aranya-Putri, who calls him "Baba". Step-back title **"Aranya-Pita"** (was Aranya-Mata-the-Second). "Buffalo-priest". "Jai Baba Dandakarni". |
| **Haryana · Kurukshetraa** | The marriage to the villain Kuru-Bhasma is now a **sworn brotherhood** sealed by a pagdi-badal (turban-exchange) ceremony; Kuru-Bhasma is his "cousin sworn-brother". Divorce → "dissolution". Yajna-Devi is his **"dharma-mother"** (was mother-in-law). Story title **"The Brotherhood Fire"** (was The Marriage Fire); bond **"Void-Brotherhood Bond"**. Court cites the Specific Relief Act 1963 s.34 (was Hindu Marriage Act). Addressed "Sri Kurukshetraa". Kurta-dhoti and pagdi. |
| **Himachal Pradesh · Himavati** | Addressed **"Deva Himavati"** (was Devi); grave reads "Deva-Hima-Chhaya". "Snow-priest". The mountaineer's son (was daughter). Dies in Chapter 2 as before. |
| **Karnataka · Tungabhadra** | Epithet **"The River King"**. Foster-**father** of the girl Hampi-of-the-Bronze. Villain Bhoomi-Takshaka stays a woman and his cousin: "a king and a queen of the same animal". Bronze armour, gold kanthi necklace, armlets and the brocade kullayi cap (was jewellery and jasmine in the hair). Dies in Chapter 2; succession to Krishnadevaraya-Bhrata unchanged. |
| **Maharashtra · Shivagati** | Younger **brother** of the villain. Chapter 1 title **"The War of Two Brothers"** (folder name unchanged). "The Wall-Climber King". Sleeveless bandi and short dhoti. Nephew of Sagaradeva. |
| **Meghalaya · Meghanadi** | The clan's **maternal uncle (u kñi)** — "the man who speaks for a line he does not hold"; the house is held by Ka-Sngi, with Ka-Sienlyngdoh next. "U Meghanadi", addressed "Bah" (was Ka). Chapter 1's daughter is now **his sister's daughter (niece)**. "Uncle-father" (was Aunt-mother). Jymphong coat (was jainsem). Successor U-Khrawkmen is now "first inheritor from **outside the matrilineal bloodline**" (was "first male inheritor"). Calls Kamalavarna "Kamalavarna-Mama". Dies in Chapter 2 as before. |
| **Nagaland · Dzulevira** | Younger **brother** of Ka-Memcha (she stays Moirangthem's wife); he and Moirangthem are **brothers-in-law**. Chapter 1 premise: the father "wanted a warrior son … got a **dreamer** instead" (was: wanted a son, got a daughter). "Uncle-without-a-tribe". Youngest of three siblings. |
| **Odisha · Jagannathi** | **Engineer-priest** (was engineer-priestess). Jagannath-Bandhu calls him **"Guru-deva"** (was Guru-amma); others "Jagannathi-babu". **Father** of the twin daughters. "Builder-king". |
| **Rajasthan · Mrigatrishna** | Addressed "-Bhai" (was -Ben / -Behen), "-Bapji" (was -Maa), "-Kunwar" (was -Bahu). Where "desert-queen" meant the hero it is "desert-king"; the ancestor stays the Desert-Queen. Saffron angarkha and vermillion safa (was ghagra). Foster-grandson of Maru-Yama. Birth name "Padmavati" left unchanged pending a decision. |
| **Tamil Nadu · Kurinjiselvi** | Pronouns only. Mentor's letter opens "Son." |
| **Uttarakhand · Kasturika** | The **boy** who survived the mountain. **Warrior-priest**. Addressed **"Deva Kasturika"** (was Devi). The women's healing tradition and its elder Bhairavi-Mata stay as they are; she calls him "Son". |
| **West Bengal · Sundarvani** | **Widower and father** of the boy Suryamukha, who calls him "Baba". The late husband Pradip Choudhury is now a late **wife, Dipa Choudhury** (1985–2023). Rohini Choudhury, Adharma-Kendra's sister, is the boy's **maternal** grandmother (was paternal). Villain Kala-Nadi stays female: **brother-and-sister "mirror-twins"** (was identical twins); the boy calls her **"Kala-Pishi"** (was Kala-Mashi). **Engineer-priest**. Addressed "Sundarvani-Babu", "Dada-babu". "Parent-imitation discipline" (was mother-imitation). |

**Left unchanged on purpose:** the Mahabharata-parallel labels (Draupadi, Kunti, Gandhari) on these heroes; the old placeholder hero names on several Chapter 1 kingdom pages; every villain's name and gender.

## 7. Status (2026-11-30)

**Done**
- Chapter 1 and Chapter 2 stories for all fourteen kingdoms, English and Kannada, with their identity, rules, overview and deep-dive pages.
- Mentions of these heroes in the other sixteen kingdoms' Chapter 2 files, the Void Maw catalogue (`maw-signs.md`) and the Chapter 2 landing page.
- Shared data: `heroes.csv` (all thirty heroes male), `villains.csv`, the reference CSVs, the three Chapter 2 CSVs, `kingdom-identity-data.js`, `characters-data.js`, `state-stories-data.js`, `connections.html`, `tattoo-system.html`.
- Root documents: `Volume-1-Family-Tree.md`, `Volume-1-Maha-Parva-Summary.md`, `Story-Workbook-Index.md`.
- Planning files `00` to `07` and `Volume-1-Kingdoms-Index.csv` (hero gender; Chapter 3 lead heroes for Karnataka and Odisha).
- Chapter 3: the six Dominant stories (English, Kannada, overview pages, the Manipur narration script) and the chapter landing and Aftermath pages. Chapter 4: all six stories and the landing page, English and Kannada.

**Not done**
- **Narration audio** (deferred by the Lore Master — task W5 in `06-resumable-tasks.md`), English and Kannada, for the 28 rewritten Chapter 1–2 stories and for Chapters 3 and 4 still reads the old text.
- **Pictures** of these fourteen heroes still show women.
- **Older Chapter 1 plot data** in `state-stories-data.js`, `characters-data.js`, `heroes.csv` and `villains.csv` was changed for gender only; it still carries the older plots and villain names, not the plots of the rewritten stories.
- **Generated pages** `stories/<sub-story>/index.html` are stale until the static site is rebuilt.
- **Kannada** was edited by rule, not read by a native speaker. Coined terms (sworn brotherhood, dharma-mother, uncle-father, jymphong, Bopai) need a native read.

**Waiting on the Lore Master** — see `project_planning/RESUME.md` §4.

## 8. Chapters 3 and 4 — choices made (2026-11-30)

| Where | Was | Now |
|---|---|---|
| Manipur Ch 3 | Kamalavarna is Moirangthem's wife ("Chandravamsha marriage-tie", "a husband and wife story") | Kamalavarna is Moirangthem's cousin ("kinship-tie", "a story of two cousins"), as in Chapter 2 Assam |
| Kamakhya seat, Ch 3–4 | co-High-Priestess seat; dual-priestess | Kamalavarna is High Priest, Kama-Mara stays High Priestess; "co-priesthood seat", "dual-priesthood" |
| Meghanadi, Ch 3 | Kamalavarna's younger sister; "sister-bond" | younger brother; "brother-bond" |
| Dzulevira, Ch 3 | niece of Kamalavarna | nephew |
| Shivagati and Vanaraksha, Ch 3–4 | "Duel of Sister and Brother"; "The sister witnesses" | "Duel of Two Brothers"; "The fallen brother witnesses" |
| Dandakarni's step-back title | Aranya-Mata-the-Second | Aranya-Pita |
| Kurinjiselvi's address | Kurinjiselvi-Mata-of-the-Sangam | Kurinjiselvi-Ayya-of-the-Sangam |
| Kurukshetraa, Ch 3 | Kurukshetraa-Aunt; void-marriage-bond | Kurukshetraa-Uncle; void-brotherhood-bond |
| Krishnaveni | foster-cousin-sister of Krishnadevaraya-Bhrata | foster-cousin-brother |
| Kamalavarna's dress, Ch 3 | vermillion saree | vermillion chador |
| Chapter 3 landing page | "female heroes step back to counsellor seats" | "many / other heroes step back" |

**Contradictions found, not changed (plot, not gender)**
- Who is older, Shivagati or Vanaraksha: Chapter 2 and Chapter 4 say Vanaraksha; the Chapter 3 story gives Shivagati 47 and Vanaraksha 43, and its Kannada calls Shivagati the elder.
- Bhoomi-Takshaka: a woman in Chapter 2; a man (twin brother of Krishnadevaraya-Bhrata, father of Hampi) in Chapter 4 and the Aftermath page.
- Hampi-of-the-Bronze: a girl of eleven in the Karnataka Chapter 3 story; a boy of fifteen on the Aftermath page.
- Meghanadi dies in Chapter 2 but appears alive in the Manipur and Karnataka Chapter 3 stories.
- Krishnaveni's death: twin mutual-kill on 23 January 2027 in the Karnataka story; 4 November 2026 by Pulakeshi-Babu on the Aftermath page.
- Sundarvani and Kala-Nadi: twins born 1988 in Chapter 2; aged 41 and 47 in the Odisha Chapter 3 story. The Aftermath page calls Kala-Nadi "him".
- Kama-Mara: Kamalavarna's half-sister in Chapter 2; "dark-cousin" in the Manipur Chapter 3 story.
- Notes saying "male-led succession per restructure §1" remain on the Chapter 3 pages and imply the earlier heroes were women.
- The squirrel Sahyadri-Shivagati stays "she", and is still called "the Eleven-Year-Old Sister" in two Gujarat headings.

## 9. Hero names (2026-12-01)

Decision by the Lore Master: the ten names that were feminine in form are replaced everywhere — stories in all four chapters (English and Kannada), data sheets, website data, Connection Tree, planning files and the Kingdoms Index.

| State | Old name | New name | Kannada |
|---|---|---|---|
| Andhra Pradesh | Krishnaveni | **Krishnavenu** | ಕೃಷ್ಣವೇಣು |
| Chhattisgarh | Dandakarni | **Dandakarna** | ದಂಡಕರ್ಣ |
| Haryana | Kurukshetraa | **Kurukshetrapala** | ಕುರುಕ್ಷೇತ್ರಪಾಲ |
| Himachal Pradesh | Himavati | **Himavan** | ಹಿಮವಾನ್ |
| Meghalaya | Meghanadi | **Meghanada** | ಮೇಘನಾದ |
| Odisha | Jagannathi | **Jagannatha** | ಜಗನ್ನಾಥ |
| Rajasthan | Mrigatrishna | **Mrigatrishnu** | ಮೃಗತೃಷ್ಣು |
| Tamil Nadu | Kurinjiselvi | **Kurinjiselvan** | ಕುರಿಂಜಿಸೆಲ್ವನ್ |
| Uttarakhand | Kasturika | **Kasturinatha** | ಕಸ್ತೂರಿನಾಥ |
| West Bengal | Sundarvani | **Sundarvak** | ಸುಂದರ್‌ವಾಕ್ |

Unchanged: Kamalavarna, Shivagati, Dzulevira, Tungabhadra.

**Not renamed:** file names, folder names and ids (pictures, audio, data ids) keep the old lowercase names, so links still work. On the website a portrait whose file carries the old name is labelled with that old name.

**To check**
- Odisha: the hero *Jagannatha* now shares his name with Lord Jagannatha, and sits beside his successor Jagannath-Bandhu. In Kannada both are ಜಗನ್ನಾಥ.
- Compounds were renamed as they stood (for example *Himavan-death*, *Jagannatha-babu*); derived titles and epithets were not rethought.
- Kannada case endings were regenerated by rule and need a native read (task W7).
- Narration audio speaks the old names (task W5, deferred).
