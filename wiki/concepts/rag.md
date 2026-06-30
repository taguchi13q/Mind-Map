---
title: RAG (Retrieval-Augmented Generation)
type: concept
aliases: [RAG, Retrieval-Augmented Generation, retrieval]
tags: [llm, knowledge-management, methodology]
created: 2026-06-30
updated: 2026-06-30
sources: [0001]
---

The common pattern where an LLM **retrieves relevant chunks from raw documents at
query time** and generates an answer from them. The baseline the [[llm-wiki|LLM
Wiki]] pattern is designed to improve on.

## Overview

Per source [[0001-llm-wiki-pattern|0001]], RAG is how most LLM-document tools work
(NotebookLM, ChatGPT file uploads, most RAG systems). Its limitation: the LLM
**rediscovers knowledge from scratch on every question** — nothing accumulates. A
subtle question requiring synthesis across five documents forces the LLM to find
and piece together the fragments every time.

## Contrast with the LLM Wiki

| | RAG | [[llm-wiki|LLM Wiki]] |
|---|---|---|
| When knowledge is synthesized | At query time, every time | Once, at ingest time |
| Accumulation | None | [[compounding-knowledge-artifact|Compounds]] |
| Cross-references / contradictions | Re-derived per query | Already present in pages |
| Infra at moderate scale | Embedding store | `index.md` catalog (often enough) |

Note the LLM Wiki does not forbid search — [[qmd]] (hybrid BM25/vector) is
suggested for retrieval *over the wiki* at scale. The distinction is *when* and
*onto what* synthesis happens, not retrieval vs. no-retrieval.

## Related

- [[llm-wiki|LLM Wiki]] · [[compounding-knowledge-artifact]] · [[qmd]]

## Sources

- [[0001-llm-wiki-pattern]]
