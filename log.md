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

## [2026-08-24] query | Netlist — history, patents, litigation, and the Micron downside scenario

Deep web research (no `raw/` source ingested; citations are inline URLs).
- **Note created:** `wiki/notes/netlist-ip-litigation-analysis.md`
- **Entities created (4):** `netlist`, `micron-technology`, `samsung-electronics`, `sk-hynix`
- **Concepts created (1):** `patent-assertion-monetization`
- **Index:** added 1 note, 4 entities, 1 concept; stats refreshed.
- **Premise corrections recorded:** (1) the question assumed Micron was plaintiff —
  Netlist sued Micron and won $445M (May 2024); "Micron wins" means Micron wins its
  pending Fed. Cir. appeal No. 2025-1936. (2) Netlist is not a Nasdaq issuer — it left
  Nasdaq voluntarily in Sept 2018 and trades OTCQB, so no minimum-bid delisting risk.
  (3) Samsung settled Aug 2026 for up to $897M, which obsoletes any pre-August
  going-concern analysis.
- **Contradictions flagged:** ~95% of the $445M Micron verdict rests on '912 claim 16,
  which the PTAB held unpatentable and the Fed. Cir. summarily affirmed (Mar 2025) —
  while the Fed. Cir. separately affirmed PTAB rulings *upholding* a Netlist patent
  against Micron (Feb 2026, No. 24-1312). Both recorded; not silently resolved.
  Conflicting ITC dates for Inv. 337-TA-1511 (filed 12 Aug 2026 vs instituted 15 Jul
  2026) marked [UNVERIFIED].
- **Open items:** Samsung 8-K refund/adjustment triggers unread; status of ITC
  337-TA-1472 as to non-Samsung respondents unknown.
