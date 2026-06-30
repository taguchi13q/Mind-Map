---
title: LLM Wiki — A Pattern for Building Personal Knowledge Bases
type: source
source_id: 0001
source_file: raw/0001-llm-wiki-pattern.md
author: unknown (founding idea file)
source_date: 2026-06-30
tags: [llm, knowledge-management, second-brain, methodology]
created: 2026-06-30
updated: 2026-06-30
---

## Summary

The founding idea file for this wiki. It proposes an alternative to RAG: instead
of an LLM re-deriving answers from raw documents on every query, the LLM
incrementally builds and maintains a persistent, interlinked markdown wiki that
sits between the user and their sources. Knowledge is *compiled once* into the
wiki and then kept current as new sources arrive. The wiki is a compounding
artifact — cross-references, contradictions, and synthesis are already present
before any question is asked. The human curates sources and asks questions; the
LLM does all summarizing, cross-referencing, filing, and bookkeeping.

## Key takeaways

- **Compile, don't re-retrieve.** RAG rediscovers knowledge per query; an LLM Wiki
  accumulates it. The wiki gets richer with every source and every question.
- **Three layers:** immutable raw sources, the LLM-owned wiki, and a schema file
  (this repo's [[AGENT.md]]) that makes the LLM a disciplined maintainer.
- **Four operations:** [[llm-wiki|ingest, query, lint]], and co-evolving the schema.
  A single ingest can touch 10–15 wiki pages.
- **Two navigation files:** a content-oriented `index.md` (read first on queries)
  and a chronological, greppable `log.md`.
- **Division of labor:** the human curates, directs, and questions; the LLM does
  the [[knowledge-base-maintenance|bookkeeping]] that causes humans to abandon wikis.
- **Tooling is optional/modular:** [[obsidian|Obsidian]] as the reading IDE,
  [[qmd]] for search at scale, Dataview/Marp for views and decks.
- **Lineage:** the pattern is a realization of [[vannevar-bush|Vannevar Bush]]'s
  [[memex|Memex]] (1945) — the LLM finally solves the maintenance problem.

## Entities

- [[vannevar-bush|Vannevar Bush]] — originator of the Memex concept.
- [[memex|Memex]] — 1945 vision of a personal associative knowledge store.
- [[obsidian|Obsidian]] — markdown editor used as the reading/browsing IDE.
- [[qmd]] — local hybrid-search engine for markdown, suggested for scale.

## Concepts

- [[llm-wiki|LLM Wiki]] — the core pattern this document defines.
- [[rag|RAG]] — the retrieval-at-query-time baseline this pattern improves on.
- [[compounding-knowledge-artifact|Compounding knowledge artifact]] — why the wiki
  beats re-retrieval.
- [[knowledge-base-maintenance|Knowledge-base maintenance]] — the bookkeeping
  burden the LLM absorbs.

## Notable quotes

> "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."

> "Humans abandon wikis because the maintenance burden grows faster than the
> value… The wiki stays maintained because the cost of maintenance is near zero."

## Connections & contradictions

- Foundational source — no prior pages to contradict. Establishes the vocabulary
  for everything that follows.
- Directly informs this repo's [[AGENT.md]] schema, which instantiates the
  abstract pattern into concrete folder/page conventions.

## Source

- Raw file: `raw/0001-llm-wiki-pattern.md`
- Origin: pasted by the user as the founding idea file (2026-06-30).
