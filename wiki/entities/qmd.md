---
title: qmd
type: entity
aliases: [qmd]
tags: [tool, search, markdown, software]
created: 2026-06-30
updated: 2026-06-30
sources: [0001]
---

A local, on-device search engine for markdown files with hybrid BM25 + vector
search and LLM re-ranking. Suggested in the [[llm-wiki|LLM Wiki]] pattern for
searching the wiki once it outgrows the `index.md` catalog.

## Overview

Per source [[0001-llm-wiki-pattern|0001]], at small scale the [[llm-wiki|index
file]] is enough to navigate the wiki; as it grows you want proper search. qmd is
offered as a good option because it:

- runs entirely on-device,
- combines keyword (BM25) and semantic (vector) search with LLM re-ranking,
- exposes both a **CLI** (the LLM can shell out to it) and an **MCP server** (the
  LLM can use it as a native tool).

A simpler hand-rolled search script is mentioned as an alternative.

## Related

- [[obsidian|Obsidian]] — reading interface; pairs with qmd for retrieval.
- [[llm-wiki|LLM Wiki]] — the pattern qmd supports at scale.

## Sources

- [[0001-llm-wiki-pattern]]
