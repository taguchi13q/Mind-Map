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

## [2026-08-10] query | Eli Lilly — private commercial settlements since 2017

Researched every publicly documented settlement of a private commercial lawsuit
involving Eli Lilly (plaintiff and defendant), Jan 2017–Aug 2026, per
user-confirmed scope (no government cases, no verdicts). Deliverable:
`research/Eli-Lilly-Settlements.xlsx` (Settlements / Context / Sources tabs).
- **Found (6):** Cialis unit-dose patents (E.D. Va. 2017), Forteo v. Teva
  (S.D. Ind. 2018), Alimta v. Eagle (D. Del. 2019), In re Insulin Pricing
  ($13.5mm 2023, terminated 2024), Totality MediSpa (D.S.C. 2024),
  Mangoceuticals ($20k, N.D. Tex. 2025).
- **Context tab:** Emgality verdict, Adocia arbitration, Axiron MDL (personal
  injury), pending Forteo breach suit & tirzepatide campaign, exclusions.
- **Note created:** `wiki/notes/eli-lilly-settlements.md`
- **Entity created:** `wiki/entities/eli-lilly.md`
- **Build script:** `research/build_lilly_settlements.py`
- **Index:** added 1 note + 1 entity.

## [2026-08-10] query | Lilly settlements — Nektar follow-up & CEO-tenure framing

User asked about the Nektar lawsuit and clarified the Jan-2017 window tracks
David Ricks' CEO tenure. Verified: Nektar v. Lilly (3:23-cv-3943, N.D. Cal.,
Judge Donato, filed 2023-08-07) is NOT settled — trial set 2026-09-08. Added a
detailed pending entry to the workbook Context tab (+ compounder antitrust suit
one-liner), CEO-tenure framing to the scope line, and Nektar sources. No new
settlements found in re-sweep. Updated `wiki/notes/eli-lilly-settlements.md`.

## [2026-08-10] query | Lilly settlements — max-confidence pass & Nektar watch

Deep pass via SEC-EDGAR-restricted searches (direct sec.gov/PACER access
egress-blocked): swept Lilly 10-K legal-proceedings notes FY2019–FY2022 and
Nektar's Q1 2026 10-Q. Found a missed 7th settlement: Taltz patents
(Genentech→Novartis, S.D. Cal. Judge Sabraw + Europe) — Jan 2021 German
withdrawal, Oct 2022 cashless global mutual release. Added a dedicated
"Nektar watch" tab: timeline (counterclaims dismissed w/ prejudice 2025-10-07,
Lilly SJ denied 2026-03-18, trial 2026-09-08, pretrial conf 2026-08-13), Lilly's
admitted data miscalculation, damages architecture, comps-based settlement
handicapping, and a signals checklist. Purpose: user is telegraphing a
potential Nektar settlement. Workbook now 4 tabs; wiki note updated.
