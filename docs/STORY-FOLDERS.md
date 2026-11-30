# Age of Mythos — Main Story, Sub-Stories, One Folder Each

> **The rule:** a kingdom is the **main story**. Every tale inside it is a
> **sub-story** with its own folder, and everything that belongs to a sub-story
> lives inside that folder. Nothing about one sub-story is kept with another.

This is what lets a sub-story be handed to one writer or artist on its own: give
them the folder, and they have all they need and nothing about any other story.

---

## The shape

```
content/volume-1-maha-parva/<chapter>/bharatavarsha/regions/<region>/
  vijayanagara-reborn/                 ← MAIN STORY (the kingdom)
    BRIEF.md                             rules + this kingdom's design (Chapter 1)
    identity.html  rules.html            the kingdom's identity, weapons, rules
    media/                               pictures shared by the whole kingdom
    stories/
      the-boy-who-carved-the-river-back/   ← SUB-STORY, kind: main (the kingdom's legend)
        legend.md  character.md  images/
      buried-temple/                   ← SUB-STORY, kind: side
        story.md / legend.md             the story
        character.md                     lead character: identity, strengths,
                                         weaknesses, weapons
        images/                          pictures for this sub-story only
        text/  audio/                    plain text and narration, EN + Kannada
        handwriting/<person>/  kids/     contributors' pages, kids' book
      kirthi-raj/                      ← SUB-STORY (same shape)
```

There is one kingdom folder **per chapter**, so access can be given chapter by
chapter. Chapters 2–4 currently have one story per kingdom, so its `text/` and
`audio/` sit directly in the kingdom folder; add a `stories/` folder there when a
kingdom grows sub-stories in a later chapter.

Chapter 4's saga-wide stories have their own folders directly under the chapter
(`maha-adhipati/`, `grand-council/`, `epilogue/`, `the-return-at-sagara-ratna/`,
and `bharatavarsha/` for the Void Maw and Kurukshetra pages).

## What belongs where

| Belongs to… | Put it in… |
|---|---|
| one sub-story (its text, its lead character, its scenes, its audio) | `stories/<sub-story>/` |
| the whole kingdom (emblem, kingdom hero and villain, weapons, vehicles, tattoo, deity) | the kingdom's `media/`, `identity.html`, `rules.html` |
| a whole chapter (Void Maw, Heralds, Council art) | `<chapter>/media/generated/` |

Inside the kingdom's `media/`: `kingdoms/` and `tiles/` (chosen art and its 16:9
crops), `generated/` and `generated-tiles/` (generated art not yet chosen),
`emblem/`, `portraits/`, `weapons/`, `vehicles/`, `tattoo/`, `god/`, and
`image-prompts.json` (a copy of the picture prompts — regenerate, do not edit).

## Starting a new sub-story

When a small character grows a story of their own:

```bash
python3 tools/new_sub_story.py vijayanagara-reborn kirthi-raj "Kirthi Raj" --lead "Kirthi Raj"
```

This creates the folder with `story.md`, `character.md` and `images/`.

**`story.md`** — the few lines at the top connect it to the main story:

| Line | Meaning |
|---|---|
| `title` | The name shown on the website |
| `kind` | `main` for the kingdom's own legend, `side` for a sub-story |
| `lead` | The character this sub-story follows |
| `order` | Its position among the kingdom's sub-stories |
| `status` | `draft`, `handwritten`, `review`, then `live` (or `reviewed` / `final` for legends) — **only `live`, `reviewed` and `final` can be read on the website** |
| `summary` | One line shown on the kingdom page |

**`character.md`** — the lead character's sheet: `name`, `role`, `title`,
`identity`, `strengths`, `weaknesses`, `weapons`, `portrait` (a file in
`images/`), then free notes underneath.

## How it shows on the website

- **The kingdom page is the main story's page.** It shows the kingdom's identity,
  cast, weapons, vehicles and art, then **"Stories of <kingdom>"** — one card per
  sub-story, in `order`, with the character it follows.
- A sub-story that is not `live` appears there as **"In progress"** and cannot be
  opened. It is not in the reading order.
- To read unfinished sub-stories yourself, start the site with `AOM_SHOW_DRAFTS=1`
  (for example `AOM_SHOW_DRAFTS=1 python -m aom.web.main`). They then open like
  any other story, labelled with their status.
- A sub-story's text is its `story.md`; a full-length legend may be kept in
  `legend.md` instead. The role colours used in the legends are shown on the site.
- **A sub-story's page** says which kingdom it is a story of, shows the lead
  character's sheet (identity, strengths, weaknesses, weapons, portrait), and
  links to the kingdom's other sub-stories.

After changing files, refresh the site: `curl -X POST http://localhost:5566/api/reload`.

## What stays outside story folders

These cover many stories at once. They are for the Lore Master, not for
individual writers.

| Place | What it holds |
|---|---|
| `content/volume-1-maha-parva/_planning/` | The master plans and task lists for all kingdoms |
| `project_planning/` | Strategy, team, status |
| `targets/` | Whole-volume outputs: the complete saga, chapter and region print PDFs, planning PDFs |
| `content/world/`, `media/maps/`, `media/volumes/` | World lore, maps, cover art |
| `image-prompts/` | The prompt generator and its data for all kingdoms |
| `app/`, `tools/`, `docker/`, `mcp-server/` | The website and the tools |

---

## Giving someone access

The repository itself cannot hide one folder from a person who can open it: anyone
with access to the repository sees every story. So access is given by sharing a
**folder**, not the repository.

- Share `stories/<sub-story>/` with someone who should know only that sub-story.
- Share the whole kingdom folder with someone who owns the main story and all its
  sub-stories.
- **Simplest way:** copy the folder to a shared drive (or zip it) and share only
  that. They write in it and send it back; copy their files into the same folder
  here.
- **For contributors who use git:** put each story in its own small repository and
  give access per repository.

Never share `_planning/`, `project_planning/`, `targets/` or the Kingdoms Index
with a story-level contributor — those describe every kingdom.

Chapter 1 stories do not refer to each other, so a Chapter 1 folder gives nothing
away. From Chapter 2 on, stories cross over; decide access story by story.

---

## Keeping it tidy

The audio, plain-text and image tools still write into flat folders (`audio/`,
`story-text/`, `generated-images/`, `targets/...`). After running any of them:

```bash
python3 tools/organize_story_files.py            # shows what would be filed
python3 tools/organize_story_files.py --apply    # files it into the story folders
python3 tools/organize_story_files.py --apply --briefs   # also refresh each BRIEF.md
```

Nothing is overwritten or deleted. Every move is logged in
`tools/organize_story_files.manifest.tsv`, and `--undo` puts everything back.

File names keep the story id (`chapter-1-rise-of-legends__kalinga-chakra__...`),
so a file is still identifiable if it is ever copied out of its folder.
