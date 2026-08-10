---
title: Eli Lilly — private commercial settlements since 2017
type: note
aliases: [LLY settlements, Lilly litigation table]
tags: [finance, litigation, pharma, research]
created: 2026-08-10
updated: 2026-08-10
sources: []
---

Research table of every publicly documented settlement of a private commercial
lawsuit involving [[eli-lilly|Eli Lilly]] (as plaintiff or defendant), January
2017 – August 2026. Deliverable:
[`research/Eli-Lilly-Settlements.xlsx`](../../research/Eli-Lilly-Settlements.xlsx).

## Scope (user-confirmed)

Plaintiff **and** defendant · negotiated settlements only (no verdicts or
arbitral awards) · private commercial suits only (no DOJ/EEOC/state-AG cases).
Window matches David Ricks' tenure as Lilly CEO (January 2017–present) — the
user's purpose is historical settlement comps for the Ricks era.

## The seven settlements found

| Case | Role | Settled | Amount |
|---|---|---|---|
| Cialis unit-dose patent suits (E.D. Va., Judge Trenga) | Plaintiff | Jul 2017 | Royalty license; generic entry Sept 2018; no cash disclosed |
| Forteo v. Teva, 1:16-cv-596 (S.D. Ind.) | Plaintiff | Jan 2018 | Confidential; Teva entry ~1 week before Aug 2019 patent expiry |
| Alimta v. Eagle Pharma, 17-cv-1293 (D. Del., Judge Goldberg) | Plaintiff | Dec 2019 | No cash; Eagle's Pemfexy entry Feb/Apr 2022; antitrust countersuit dropped |
| Taltz patents — Genentech/Novartis (S.D. Cal., Judge Sabraw + Europe) | Defendant | Jan 2021 / Oct 2022 | **Cashless** mutual release after PTAB/UK wins; royalty demand extinguished for $0 |
| In re Insulin Pricing Litig., 3:17-cv-699 (D.N.J., Judge Martinotti) | Defendant | May 2023 | $13.5mm + 4-yr $35 copay cap (valued >$500mm) — **terminated Apr 2024** after class-cert denial |
| Totality MediSpa (D.S.C.) | Plaintiff | May 2024 | Undisclosed payment + marketing injunction (compounded tirzepatide) |
| Mangoceuticals / MangoRx (N.D. Tex.) | Plaintiff | Jun 2025 | $20,000 + product discontinuation (per Mangoceuticals SEC filings) |

## Key non-settlement context (in the workbook's Context tab)

- Teva's Emgality patent **verdict** ($176.5mm, reinstated by Fed. Cir. Apr 2026) — contested, not settled.
- Adocia ICC **arbitration** ($11.6mm award vs ~$1bn+ claimed).
- Axiron testosterone MDL global settlement (confidential) — personal injury, outside commercial scope.
- **Nektar v. Lilly** (rezpegaldesleukin, 3:23-cv-3943 N.D. Cal., Judge Donato,
  filed Aug 2023) — breach of contract over botched trial-data analysis; **not
  settled**: trial set Sept 8, 2026. The workbook now has a dedicated **Nektar
  watch** tab: timeline (counterclaims dismissed w/ prejudice Oct 2025; Lilly SJ
  denied Mar 18, 2026; Lilly admitted the data miscalculation), damages
  architecture ($150mm upfront / up to $250mm milestones deal), settlement
  handicapping from the comps (Lilly fights damages claims, pays small or
  cashless, settles at the courthouse steps — Cialis precedent), and a signals
  checklist (docket, 10-Q accrual language, NKTR market signals).
- Teva's Forteo breach-of-contract suit revived by 7th Cir. July 2026 — pending.
- 2025 tirzepatide telehealth/compounder suits — mostly pending; Willow Health dismissed Sept 2025.

## Method caveats

Hatch-Waxman complaints plead injunctions, not dollar amounts, so "amount
claimed" is structurally unavailable for most patent rows; several settlement
amounts are confidential. Compiled from public reporting + SEC filings (no
PACER). Reproducible build: `research/build_lilly_settlements.py`.

## Related

- [[eli-lilly|Eli Lilly]]
- [[alkami-alkt-lbo|Alkami (ALKT) — LBO Model]] — prior finance deliverable in this repo.
