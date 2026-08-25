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

## [2026-08-25] query | IREN capital structure — GPU financing and all debt

Question: what is IREN's capital structure, including GPU financing and all debt?
The wiki had nothing on IREN, so this was answered from web research (SEC filings
and company press releases) rather than from `raw/`.
- **Note created:** `wiki/notes/iren-capital-structure.md` — instrument-by-instrument
  breakdown: six convertible note series (~$6.35bn principal pro-forma), the
  $3.65bn IE US Hardware 3 LLC GPU facility, and the equity layer ($6bn ATM,
  Dec 2025 registered direct, NVIDIA share right).
- **Entity created:** `iren` (IREN Limited).
- **Concept created:** `gpu-financing`.
- **Overview:** added an "AI infrastructure finance" cluster + 2 open questions.
- **Index:** +1 entity, +1 concept, +1 note; stats line updated.
- **Contradictions flagged:** conflicting market-cap figures from the same
  aggregator ($21.43bn Jun 22 vs $12.02bn Jul 17, 2026); coverage conflating the
  Dec 2025 1.00% 2033A notes with the May 2026 1.00% 2033B notes; a stale
  debt-to-equity 0.34 figure predating the May–June 2026 raises.
- **Data gaps recorded:** no `raw/` sources yet — the FY26 Q3 10-Q, FY2025 10-K,
  the Jun 1 2026 GPU financing release and the Hardware 3 8-K should be ingested.
- Pages touched: 5 (2 created topic pages + 1 note + overview + index).

## [2026-08-25] query | IREN — GPU financing maturity (follow-up)

Follow-up question: when does the $2.1bn private placement mature? Answered from
the May 29, 2026 8-K; two corrections applied to `wiki/notes/iren-capital-structure.md`.
- **Answer:** the $2.1bn leg is Hardware 3's **5.96% senior notes due Dec 31, 2031**
  (press release quotes it as "SOFR + 2.13% equivalent"; 5.96% is the fixed coupon).
  The $1.55bn DDTL shares the same Dec 31, 2031 maturity. Both draw until
  May 29, 2027. Maturity accelerates if the final Microsoft service fee is paid
  earlier — contract-matched tenor. Arrangers: Goldman Sachs, JPMorgan; CSC
  Delaware Trust as admin agent.
- **Correction:** the May 2026 convert closed at **$3.0bn**, not $2.6bn — a $400m
  greenshoe was fully exercised at the May 14 closing. Pro-forma convert principal
  revised $6,345.7m → **$6,745.7m**; capped call cost $174.5m → $201.3m. Flagged
  in the note's caveats as a deal-size trap (pricing release vs closing release).
- Pages updated: `iren-capital-structure`, `iren`, `gpu-financing`, `index.md`.

## [2026-08-25] query | IREN — Dell GPU financing (follow-up)

Follow-up question: is there Dell GPU financing? Yes — and the first version of
the note had missed it. Material omission corrected.
- **Answer:** two separate Dell relationships. (a) **Dell as supplier** — ~$9.3bn
  of GPU purchase commitments: Dell Marketing L.P. ~$5.8bn (Nov 3, 2025), Dell
  Canada ~$2.3bn and Dell USA ~$1.2bn (both Mar 4, 2026). Capex obligations, not
  debt. (b) **Dell Financial Services as lender** — $199.8m facility (Nov 5, 2025)
  structured as a 24-month lease with a $1 purchase option, i.e. a finance lease.
  Plus an earlier Aug 2025 $102m 36-month GPU lease at a high single-digit rate.
- **Balance sheet:** finance lease liability $274.3m PV at Mar 31, 2026 ($307.8m
  undiscounted less $33.6m discount), fully amortizing by FY2029.
- **Correction:** total funded debt revised ~$10.4bn → **~$10.7bn**. New §3
  "Dell vendor financing and GPU leases" added; §3 Equity renumbered to §4.
- **Concept extended:** `gpu-financing` gained a "Vendor financing as the
  predecessor stage" section — the high-single-digit vendor lease → 5.96%
  investment-grade progression.
- **Data gaps added:** the Nov 3/5 2025 and Mar 4 2026 8-Ks.
- Pages updated: `iren-capital-structure`, `iren`, `gpu-financing`, `index.md`.

## [2026-08-25] query | IREN — debt schedule in book value / ask / market value format

Follow-up: express the capital structure in a holdings-schedule column layout
(Book value as of 6/30/2026 | Ask Price | Market Value | Rating | Maturity |
Coupon | Interest).
- **Created:** `wiki/assets/iren-debt-schedule.xlsx` — 9 instruments across three
  layers, subtotals and total, formula-driven (Market Value = Principal x Ask/100;
  Interest = Principal x Coupon; wtd-avg coupon = Interest / Principal).
- **Added a Principal/Commitment column** ahead of the requested set — book value
  cannot serve as the notional because the converts carry net of unamortized
  issuance costs.
- **Two columns are unsourceable and left as flagged yellow inputs:** book value
  at 6/30/2026 (FY2026 10-K not filed as of this date) and ask price (144A /
  private placement paper, needs a dealer run or TRACE).
- **Derivation recorded:** term SOFR = 3.83%, implied by the $2.1bn notes' 5.96%
  fixed coupon against the disclosed "SOFR + 2.13% equivalent" — used to mark the
  floating DDTL leg at 6.08% rather than guessing a rate.
- **Totals:** principal $10,669,955k; annual cash coupon $300,784k; wtd-avg 2.82%
  (converts 0.88%, secured GPU 6.01%, leases 8.00% assumed).
- **Verification note:** LibreOffice could not run in this environment, so no
  cached formula values are stored — Excel recalculates on open. Formula ranges
  and arithmetic were verified independently in Python instead.
- **Note updated:** new "Schedule format" section in `iren-capital-structure`.

## [2026-08-25] query | IREN — provenance of the $33.6m finance lease discount

Challenge: where does the $33.6m lease discount come from? Answered, and it
surfaced a wrong assumption that has now been corrected.
- **Provenance:** it is a *reported* line item — the "less: imputed interest" row
  of the 10-Q finance lease maturity table — not a figure derived here. Ties to
  within $1k (307,849 - 274,256 = 33,593 vs 33,592 shown; the four payment rows
  likewise sum to 307,848 vs a stated 307,849, so the rounding is the filing's).
- **Correction:** solving the payment stream back to the $274,256 PV implies a
  lease rate of **10.48%** (midpoint timing; 8.51% period-end, 10.99%
  period-start), not the **8.00%** placeholder used earlier — 8% would imply a PV
  of $281,428, $7.2m too high. Monthly payments make midpoint the right
  convention. Total annual interest revised $300,784k -> $307,586k; weighted-average
  coupon 2.82% -> 2.88%.
- **Workbook:** added a finance lease discount reconciliation block and replaced
  the assumed rate with the derived one, with the timing sensitivity documented.
- Pages updated: `iren-capital-structure`, `wiki/assets/iren-debt-schedule.xlsx`.
