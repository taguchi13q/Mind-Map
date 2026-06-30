---
title: Obsidian
type: entity
aliases: [Obsidian]
tags: [tool, markdown, software]
created: 2026-06-30
updated: 2026-06-30
sources: [0001]
---

A local-first markdown knowledge editor, used in the [[llm-wiki|LLM Wiki]] pattern
as the human's reading/browsing interface — "the IDE" to the LLM's "programmer."

## Overview

Source [[0001-llm-wiki-pattern|0001]] recommends running Obsidian alongside the
LLM agent: the LLM edits the wiki while the human browses the results live —
following `[[wikilinks]]`, checking the graph view, reading updated pages.

## Useful features & plugins

- **Graph view** — visualizes the wiki's shape: hubs vs. orphans, what links to what.
- **Dataview** (plugin) — runs queries over YAML frontmatter to build dynamic
  tables/lists. This wiki adds frontmatter to every page (see [[AGENT.md]] §4) so
  Dataview works out of the box.
- **Marp** (plugin) — renders markdown slide decks from wiki content.
- **Web Clipper** (browser extension) — converts web articles to markdown for `raw/`.
- **Download attachments hotkey** — pulls a clipped article's images to a fixed
  attachment folder (e.g. `raw/assets/`) so the LLM can view them locally.

## Related

- [[qmd]] — complementary local search engine for larger wikis.
- [[llm-wiki|LLM Wiki]] — the pattern Obsidian supports here.

## Sources

- [[0001-llm-wiki-pattern]]
