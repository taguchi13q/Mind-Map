---
title: Overview
type: overview
tags: [meta, map]
created: 2026-06-30
updated: 2026-08-25
sources: [0001]
---

# Wiki Overview

The top-level map and evolving synthesis of this second brain. Updated whenever a
new source shifts the big picture.

## What this wiki is

A personal [[llm-wiki|LLM Wiki]] — a general second brain. An LLM ingests sources
into `raw/`, compiles them into interlinked pages under `wiki/`, and maintains the
whole thing per the rules in [[AGENT.md]]. See [[index]] for the full catalog and
`log.md` for the timeline.

## Current synthesis

The wiki's founding thesis (from its only source so far) is that knowledge bases
should be **compiled, not re-retrieved**. The [[compounding-knowledge-artifact|
compounding artifact]] view says the wiki should already contain the
cross-references, contradictions, and synthesis *before* a question is asked —
unlike [[rag|RAG]], which rebuilds answers from raw chunks each time. The pattern
works because the LLM absorbs the [[knowledge-base-maintenance|bookkeeping]] that
causes humans to abandon wikis, finally realizing [[vannevar-bush|Vannevar Bush]]'s
[[memex|Memex]] vision.

## Map of the wiki

- **The pattern:** [[llm-wiki|LLM Wiki]] (core) — contrasted with [[rag|RAG]],
  built on [[compounding-knowledge-artifact]] and [[knowledge-base-maintenance]].
- **Lineage:** [[vannevar-bush|Vannevar Bush]] → [[memex|Memex]] → LLM Wiki.
- **Tooling:** [[obsidian|Obsidian]] (reading IDE), [[qmd]] (search at scale).

### Second cluster: AI infrastructure finance

Started 2026-08-25 from a query rather than an ingest, so it is web-sourced and
not yet backed by anything in `raw/`.

- **Company:** [[iren|IREN Limited]] — powered land → data centers → AI cloud.
- **Analysis:** [[iren-capital-structure]] — the two-tier structure of unsecured
  holdco converts over ring-fenced, contract-backed subsidiary debt.
- **Technique:** [[gpu-financing]] — how GPU capex gets funded at investment
  grade by underwriting the offtaker instead of the sponsor.

## Open questions / where to grow next

These are candidate threads to pursue with new sources (the wiki is otherwise
single-source so far):

- How does this scale past ~100 sources — when does [[qmd]] become necessary?
- Concrete batch-ingest vs. supervised-ingest tradeoffs.
- Examples of domain-specific schemas (research, reading companion, personal).
- What does a mature lint pass surface on a large wiki?
- Does the [[gpu-financing]] ring-fence template repeat beyond IREN's Microsoft
  contract — and do other AI infrastructure sponsors copy it?
- Should query-originated clusters like the IREN one get retroactive `raw/`
  sources, or is a web-cited note enough? (Schema question for [[AGENT.md]].)
