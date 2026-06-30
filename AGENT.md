# AGENT.md — LLM Wiki Schema & Operating Rules

This file is the constitution of this wiki. Any LLM agent (Claude Code, Codex,
OpenCode, etc.) working in this repo **must read this file first** and follow it
exactly. It defines what the wiki is, how it is structured, and the precise
workflows for ingesting sources, answering queries, and maintaining health.

> **Mental model:** Obsidian is the IDE. The LLM is the programmer. The wiki is
> the codebase. The human curates sources and asks questions; the LLM does all
> the writing, cross-referencing, filing, and bookkeeping.

---

## 1. The three layers

1. **Raw sources — `raw/`** — The immutable source of truth. Articles, papers,
   notes, transcripts, data, images. **The LLM reads from `raw/` but NEVER
   edits or deletes anything in it.** Each source gets a stable numeric ID.
2. **The wiki — `wiki/`** — LLM-generated, LLM-owned markdown. Source summaries,
   entity pages, concept pages, syntheses, query outputs. The human reads this
   layer; the LLM writes all of it.
3. **The schema — this file** — How the wiki is structured and operated. Co-evolved
   by human + LLM over time. When a convention changes, update this file.

The human owns `raw/` (sourcing) and the questions. The LLM owns `wiki/`,
`index.md`, and `log.md` (everything else).

---

## 2. Directory layout

```
/
├── AGENT.md            # THIS FILE — schema & rules (canonical)
├── CLAUDE.md           # thin pointer to AGENT.md (auto-loaded by Claude Code)
├── README.md           # human-facing quickstart
├── index.md            # content catalog — every page, linked & summarized
├── log.md              # append-only chronological record of all operations
├── raw/                # IMMUTABLE sources (LLM reads, never writes)
│   ├── NNNN-slug.ext   # one file per source, zero-padded 4-digit ID
│   └── assets/         # downloaded images & attachments
└── wiki/               # LLM-generated pages (LLM owns entirely)
    ├── overview.md     # top-level map + evolving synthesis of the whole wiki
    ├── sources/        # one summary page per ingested source (NNNN-slug.md)
    ├── entities/       # people, orgs, tools, places, products — proper nouns
    ├── concepts/       # ideas, methods, themes, recurring abstractions
    └── notes/          # query outputs, comparisons, analyses worth keeping
```

### Where does a new page go?
- **A proper noun** (a person, company, tool, place, book, product) → `entities/`
- **An idea / method / theme / abstraction** → `concepts/`
- **A summary of one ingested source** → `sources/`
- **An answer to a question, a comparison, an analysis** → `notes/`
- Unsure between entity and concept? If you'd capitalize it as a name, it's an
  entity; if it's a general idea, it's a concept.

---

## 3. Naming & ID conventions

- **Source IDs**: zero-padded 4-digit, assigned in ingest order: `0001`, `0002`…
  The raw file and its summary page share the same ID and slug:
  `raw/0007-attention-is-all-you-need.pdf` ↔ `wiki/sources/0007-attention-is-all-you-need.md`
- **Slugs**: lowercase, hyphenated, ASCII. Derived from the title.
- **Entity/concept filenames**: lowercase-hyphenated of the canonical name:
  `wiki/entities/vannevar-bush.md`, `wiki/concepts/spaced-repetition.md`.
- **One page per concept/entity.** Before creating a page, search `wiki/` for an
  existing one (including aliases). Never create a duplicate; extend the existing page.

---

## 4. Page format

Every wiki page (except `index.md`/`log.md`) starts with YAML frontmatter so
Obsidian's Dataview plugin can query it, followed by the body.

### 4.1 Frontmatter (all pages)
```yaml
---
title: Vannevar Bush
type: entity            # entity | concept | source | note | overview
aliases: [Bush]         # optional alternate names for link resolution
tags: [person, computing-history]
created: 2026-06-30
updated: 2026-06-30
sources: [0001]         # source IDs this page draws from
---
```

### 4.2 Source summary page (`wiki/sources/NNNN-slug.md`)
```yaml
---
title: <source title>
type: source
source_id: 0001
source_file: raw/0001-slug.ext
author: <author or unknown>
source_date: <date the source was published, or unknown>
tags: [...]
created: <ingest date>
updated: <ingest date>
---
```
Body sections, in order:
1. **`## Summary`** — 3–6 sentence neutral précis of the source.
2. **`## Key takeaways`** — bulleted, the load-bearing points.
3. **`## Entities`** — `[[wiki-links]]` to every entity page this source touches.
4. **`## Concepts`** — `[[wiki-links]]` to every concept page this source touches.
5. **`## Notable quotes`** — optional, verbatim with light context.
6. **`## Connections & contradictions`** — how this source relates to or conflicts
   with what's already in the wiki. Flag contradictions explicitly.
7. **`## Source`** — link to `raw/...` and any original URL.

### 4.3 Entity / concept page
```yaml
---
title: ...
type: entity   # or concept
aliases: [...]
tags: [...]
created: ...
updated: ...
sources: [0001, 0004]
---
```
Body:
1. **One-line definition** at the top (becomes the `index.md` summary).
2. **`## Overview`** — the synthesized, current understanding.
3. **Topic sections** as needed (`## Role`, `## History`, `## Relationships`…).
4. **`## Related`** — `[[wiki-links]]` to connected pages.
5. **`## Sources`** — which source IDs informed this page, e.g. `[[0001-…]]`.

### 4.4 Linking
- Use Obsidian-style wikilinks: `[[vannevar-bush|Vannevar Bush]]` (target|display).
- **Cross-reference aggressively.** Every proper noun and recurring concept on a
  page should link to its page if one exists. Bidirectional where natural.
- No orphans: every new page must be linked from at least `index.md` plus one
  other relevant page.

---

## 5. Operations

There are four operations. Announce which one you're running and update
`log.md` after each.

### 5.1 INGEST — add a source
Trigger: human drops a file in `raw/` (or pastes content / a URL) and says ingest.

Steps:
1. **Place & ID.** If not already in `raw/`, save it there with the next ID and a
   slug. If it's a URL, fetch and save markdown to `raw/NNNN-slug.md`; download
   images to `raw/assets/` when useful. Never modify an existing raw file.
2. **Read fully.** Read the whole source. For markdown with inline images, read
   the text first, then view referenced images separately for extra context.
3. **Discuss (if interactive).** Briefly surface key takeaways and ask the human
   what to emphasize, unless told to batch-ingest unsupervised.
4. **Write the source summary** at `wiki/sources/NNNN-slug.md` per §4.2.
5. **Update the graph.** For every entity and concept the source touches:
   create the page if missing (§4.3), or extend the existing page — fold in new
   facts, add cross-links, and **explicitly flag contradictions** with older claims.
   A single ingest typically touches 8–15 pages. Don't be lazy here.
6. **Update `overview.md`** if the source shifts the big picture.
7. **Update `index.md`** — add the source page and any new entity/concept pages.
8. **Append to `log.md`** (§6).

### 5.2 QUERY — answer a question
Steps:
1. **Read `index.md` first** to locate candidate pages. Drill into them. Use
   search (`grep`/qmd) for anything the index doesn't surface.
2. **Synthesize an answer with citations** — cite source IDs and link wiki pages.
3. **Offer the right format** — prose, a comparison table, a Marp deck, a chart.
4. **Offer to file it back.** If the answer has lasting value (a comparison, an
   analysis, a discovered connection), propose saving it to `wiki/notes/` so the
   exploration compounds. If filed, update `index.md` and `log.md`.

### 5.3 LINT — health-check the wiki
Run on request. Scan for and report:
- **Contradictions** between pages.
- **Stale claims** superseded by newer sources.
- **Orphans** — pages with no inbound links.
- **Missing pages** — concepts/entities mentioned repeatedly but lacking a page.
- **Missing cross-references** — pages that should link but don't.
- **Data gaps** — questions worth a web search or a new source.
Propose fixes and new questions/sources to pursue; apply fixes on approval.
Append a lint entry to `log.md`.

### 5.4 MAINTAIN SCHEMA — evolve this file
When a convention proves awkward, propose an edit to this file and apply it on
agreement. The schema is meant to co-evolve.

---

## 6. index.md and log.md

### index.md — content-oriented catalog
A living table of contents grouped by category (Overview, Sources, Entities,
Concepts, Notes). Each entry: a wikilink + one-line summary + light metadata
(date, source count). **Read it first on every query; update it on every ingest
and every filed note.** This is the navigation layer that replaces embedding-RAG
at small/moderate scale.

### log.md — chronological, append-only
Append one entry per operation. **Every entry starts with a fixed prefix so it's
greppable**: `## [YYYY-MM-DD] <op> | <title>` where `<op>` ∈
`ingest | query | lint | schema`. So `grep "^## \[" log.md | tail -5` shows recent
activity. Under each entry, note what changed (pages created/updated, IDs touched).
Never rewrite history; only append.

---

## 7. Standing rules

- **Never touch `raw/`** except to add new sources. It is immutable truth.
- **The human never writes wiki pages.** If asked to draft one, you write it.
- **Cite everything.** Claims in the wiki trace to source IDs.
- **Flag, don't silently resolve, contradictions.** Record both claims and which
  source each came from; surface the conflict to the human.
- **No orphans, no duplicates.** Always link new pages in; always search before creating.
- **Keep `index.md` and `log.md` current** — they are not optional.
- **Default to staying involved**: discuss takeaways during ingest unless told to
  batch unsupervised.
- **This is a git repo.** Make focused commits; the history is the version log.

---

## 8. Quick reference

| You say… | I do… |
|---|---|
| "Ingest this" / drop a file in `raw/` | §5.1 — summarize, file, cross-link, log |
| A question | §5.2 — search index → pages, answer with citations, offer to file |
| "Lint the wiki" | §5.3 — health report + proposed fixes |
| "Update the schema" | §5.4 — edit this file |
