---
title: LLM Wiki
type: concept
aliases: [LLM Wiki, the pattern, second brain]
tags: [methodology, knowledge-management, llm]
created: 2026-06-30
updated: 2026-06-30
sources: [0001]
---

A pattern for personal knowledge bases in which an LLM **incrementally builds and
maintains a persistent, interlinked markdown wiki** between the user and their raw
sources — compiling knowledge once and keeping it current, rather than
re-deriving it on every query.

## Overview

Defined by source [[0001-llm-wiki-pattern|0001]]. The LLM Wiki contrasts with
[[rag|RAG]]: where RAG retrieves and re-synthesizes raw chunks at query time, the
LLM Wiki integrates each source into the wiki at *ingest* time, so the result is a
[[compounding-knowledge-artifact|compounding artifact]]. This wiki instantiates
the pattern; the concrete rules live in [[AGENT.md]].

## The three layers

1. **Raw sources** (`raw/`) — immutable source of truth; the LLM never edits them.
2. **The wiki** (`wiki/`) — LLM-generated, LLM-owned markdown pages.
3. **The schema** ([[AGENT.md]]) — the rules that make the LLM a disciplined
   maintainer rather than a generic chatbot.

## The four operations

- **Ingest** — read a new source, summarize it, and update every entity/concept
  page it touches (10–15 pages is typical). Update `index.md` and `log.md`.
- **Query** — read `index.md`, drill into relevant pages, answer with citations,
  and optionally file the answer back as a new page so explorations compound.
- **Lint** — health-check for contradictions, stale claims, orphans, missing
  pages, missing cross-references, and data gaps.
- **Maintain schema** — co-evolve [[AGENT.md]] as conventions prove themselves.

## Why it works

The bottleneck in knowledge bases is [[knowledge-base-maintenance|bookkeeping]],
not reading or thinking. LLMs don't get bored and can touch many files in one
pass, driving maintenance cost toward zero.

## Lineage

A modern realization of [[vannevar-bush|Vannevar Bush]]'s [[memex|Memex]] (1945),
solving the maintenance problem Bush could not.

## Related

- [[rag|RAG]] · [[compounding-knowledge-artifact]] · [[knowledge-base-maintenance]]
- [[obsidian|Obsidian]] · [[qmd]] · [[memex|Memex]]

## Sources

- [[0001-llm-wiki-pattern]]
