---
title: Compounding Knowledge Artifact
type: concept
aliases: [compounding artifact, compounding knowledge]
tags: [knowledge-management, methodology]
created: 2026-06-30
updated: 2026-06-30
sources: [0001]
---

The central property of the [[llm-wiki|LLM Wiki]]: a persistent artifact that gets
**richer with every source added and every question asked**, rather than being
re-derived from scratch each time (as in [[rag|RAG]]).

## Overview

Source [[0001-llm-wiki-pattern|0001]] frames this as *the* key difference. Because
knowledge is integrated at ingest time:

- The cross-references are **already there**.
- The contradictions have **already been flagged**.
- The synthesis **already reflects everything read so far**.

So a query is answered against pre-built structure, not reconstructed fragments.

## Two ways the wiki compounds

1. **Ingest** — each new source updates existing pages and adds new ones.
2. **Query** — good answers (comparisons, analyses, discovered connections) are
   **filed back** into `wiki/notes/` instead of vanishing into chat history, so
   explorations accumulate just like sources do.

## Related

- [[llm-wiki|LLM Wiki]] · [[rag|RAG]] · [[knowledge-base-maintenance]]
- [[memex|Memex]] — Bush's "associative trails" are an early version of this idea.

## Sources

- [[0001-llm-wiki-pattern]]
