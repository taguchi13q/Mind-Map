# Log

Append-only chronological record of every operation on this wiki. Each entry
starts with `## [YYYY-MM-DD] <op> | <title>` so it's greppable:
`grep "^## \[" log.md | tail -5` shows recent activity. (Ops: ingest, query,
lint, schema.)

---

## [2026-06-30] schema | Initialized wiki

Bootstrapped the LLM Wiki per the founding idea file.
- Created `AGENT.md` (schema/rules), `CLAUDE.md` (pointer), `README.md`.
- Created folder structure: `raw/` (+`assets/`), `wiki/{sources,entities,concepts,notes}`.
- Created `index.md` and this `log.md`.

## [2026-06-30] ingest | LLM Wiki — A Pattern for Building Personal Knowledge Bases

Source `0001` (`raw/0001-llm-wiki-pattern.md`) — the founding idea file.
- **Source page:** `wiki/sources/0001-llm-wiki-pattern.md`
- **Entities created (4):** `vannevar-bush`, `memex`, `obsidian`, `qmd`
- **Concepts created (4):** `llm-wiki`, `rag`, `compounding-knowledge-artifact`,
  `knowledge-base-maintenance`
- **Overview:** created `wiki/overview.md` with initial synthesis + open questions.
- **Index:** added source, 4 entities, 4 concepts.
- **Contradictions:** none (foundational source).
- Pages touched: 11 (1 source + 8 topic + overview + index).

## [2026-08-10] query | Alkami (ALKT) — fully-linked LBO model

Built an illustrative take-private LBO model for Alkami Technology (ALKT) on
request. Deliverable: `models/Alkami-ALKT-LBO.xlsx` (7 tabs, fully-linked,
toggle-driven; Base/Bull/Bear + structure toggles).
- **Note created:** `wiki/notes/alkami-alkt-lbo.md`
- **Entity created:** `wiki/entities/alkami-technology.md`
- **Model:** entry FY2026E (guidance) at 30% premium / 5.0x EV/rev, 35% debt;
  5-yr hold to FY2031E on street-consensus glide path. Base ≈ 2.5x MOIC / ~20% IRR.
- **Build scripts:** `models/build_lbo.py`, `models/verify_and_bake.py`.
- **Validation:** verified with the `formulas` engine — 0 error cells, Sources = Uses,
  all toggles propagate; cached values baked in (sandbox LibreOffice/Java unavailable
  for the standard recalc, so an independent engine was used).
- **Index:** added 1 note + 1 entity.
- **Data:** public filings & consensus press (FY2025, Q2 2026, Q1 2026 10-Q).
