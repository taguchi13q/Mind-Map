---
title: Alkami (ALKT) — LBO Model
type: note
aliases: [ALKT LBO, Alkami buyout model]
tags: [finance, lbo, valuation, saas, model]
created: 2026-08-10
updated: 2026-08-10
sources: []
---

Illustrative, fully-linked take-private LBO model for [[alkami-technology|Alkami
Technology (ALKT)]], driven by scenario and structure toggles. Deliverable:
[`models/Alkami-ALKT-LBO.xlsx`](../../models/Alkami-ALKT-LBO.xlsx).

> Educational model built from public filings and consensus press — not
> investment advice. Projections beyond FY2026 are estimates, not company
> guidance.

## Overview

A 7-tab Excel model that takes Alkami private at the end of FY2026 (the last
guided year) and holds for 5 years to FY2031. Every computed cell is a live
formula; a single **Assumptions** tab drives all downstream sheets, with a
Base/Bull/Bear scenario selector and toggles for premium, leverage, debt terms,
sweep, taxes, and exit multiple.

Tabs: Cover · Assumptions · Transaction (Sources & Uses) · Operating Model
(FY2023A–FY2031E) · Debt Schedule (term loan + cash sweep) · Returns (MOIC/IRR +
two-way sensitivities) · Precedents (comparable take-privates & sources).

## Entry setup (base case)

- **Spot** $19.85 (Aug 7, 2026); **106.4mm** diluted shares; net cash ~$99mm; no funded debt.
- **Offer** 30% premium → **$25.81/share**; equity purchase ≈ **$2.75bn**.
- **Transaction EV ≈ $2.65bn** → **5.0x** FY2026E revenue, **27.3x** FY2026E Adj. EBITDA.
- **Debt = 35% of EV ≈ $926mm** (ARR/recurring-revenue unitranche); sponsor equity ≈ **$1.82bn**.

## Operating case

FY2026 uses guidance midpoints (revenue ~$529.5mm, Adj. EBITDA ~$97mm). FY2027–31
uses a decelerating street-consensus glide path with margin expansion (Rule-of-40
story): revenue growth 18%→12%, Adj. EBITDA margin 21%→30%. FY2031E revenue
~$1.05bn, Adj. EBITDA ~$314mm.

## Returns (base)

| Metric | Value |
|---|---|
| Sponsor MOIC (5-yr) | **2.5x** |
| Sponsor IRR | **~20%** |
| Exit EV/EBITDA | 16.0x (compressed from 27x entry) |
| Net-debt / EBITDA | 6.6x (entry) → 1.3x (exit) |
| Interest coverage | 1.5x → 4.8x |

Scenario swing: **Bull ≈ 3.7x / 30%**, **Bear ≈ 1.2x / 3%**. The deal levers on
recurring revenue rather than EBITDA turns — headline entry leverage looks high
but de-levers quickly as margin scales.

## Precedents referenced for the debt/equity split

High-growth, thin-EBITDA SaaS take-privates fund ~30–45% of price with
private-credit/ARR debt: Avalara (Vista, 2022, ~30% debt), Smartsheet
(Vista/Blackstone, 2024), Dayforce (Thoma Bravo, 2025), Olo/Verint (Thoma Bravo,
2025). Take-private premiums cluster ~25–35%. Base case: 35% debt, 30% premium.

## Key data sources

- Alkami Q4/FY2025 results (Feb 25, 2026): FY25 revenue $443.6mm (+32.9%), Adj. EBITDA $59.1mm, cash+securities $99.1mm.
- Alkami Q2 2026 results & call (Aug 7, 2026): FY2026 guidance revenue $528–531mm, Adj. EBITDA $96–98mm.
- Alkami Q1 2026 10-Q: ~106.4mm diluted shares. FY2024: revenue $333.8mm (+26%), Adj. EBITDA $26.9mm.

## Related

- [[alkami-technology|Alkami Technology (ALKT)]]
- Reproducible build: `models/build_lbo.py` (+ `models/verify_and_bake.py`).
