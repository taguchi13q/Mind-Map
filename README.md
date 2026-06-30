# 🧠 Mind-Map — an LLM Wiki

A personal **second brain**: a structured, interlinked wiki that an LLM agent
builds and maintains for you. Instead of re-deriving knowledge on every question
(RAG-style), the LLM compiles each source once into a persistent, compounding
wiki — and keeps it current as you add more.

> **You** curate sources and ask questions. **The LLM** does all the
> summarizing, cross-referencing, filing, and bookkeeping.

## How it works

Three layers (full spec in **[AGENT.md](./AGENT.md)**):

| Layer | Directory | Owner |
|---|---|---|
| **Raw sources** (immutable truth) | `raw/` | You (add only) |
| **The wiki** (generated pages) | `wiki/` | The LLM |
| **The schema** (rules) | `AGENT.md` | You + LLM together |

Navigation files:
- **[index.md](./index.md)** — catalog of every page, linked & summarized.
- **[log.md](./log.md)** — chronological, greppable record of every operation.

## The four operations

- **Ingest** — drop a file in `raw/` (or paste text/a URL) and say *"ingest this."*
  The LLM reads it, writes a summary, and updates every entity/concept page it touches.
- **Query** — ask a question. The LLM searches the index, answers with citations,
  and offers to file good answers back into `wiki/notes/`.
- **Lint** — say *"lint the wiki."* The LLM finds contradictions, stale claims,
  orphans, missing pages, and gaps.
- **Maintain schema** — co-evolve `AGENT.md` as you learn what works.

## Recommended setup

Open this folder in **[Obsidian](https://obsidian.md)** alongside your LLM agent.
The LLM edits; you browse the results live — follow `[[wikilinks]]`, check the
graph view, read updated pages. Optional plugins: **Dataview** (queries over
frontmatter), **Marp** (slide decks), **Web Clipper** (web → markdown into `raw/`).

It's just a git repo of markdown — you get version history for free.

## Getting started

```
# 1. Add a source
cp ~/Downloads/some-article.md raw/0002-some-article.md   # or paste a URL

# 2. Tell the agent
"Ingest raw/0002-some-article.md"

# 3. Browse the wiki in Obsidian, then ask questions
"What does the wiki say about X?"
```

The first source (`0001`, the LLM Wiki pattern itself) is already ingested —
see [`wiki/sources/0001-llm-wiki-pattern.md`](./wiki/sources/0001-llm-wiki-pattern.md)
and the [index](./index.md) for a worked example.
