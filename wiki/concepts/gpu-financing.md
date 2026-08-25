---
title: GPU financing
type: concept
aliases: [GPU-backed debt, GPU asset financing, AI infrastructure financing]
tags: [finance, ai-infrastructure, structured-finance, debt]
created: 2026-08-25
updated: 2026-08-25
sources: []
---

Asset-backed debt raised specifically against a fleet of GPUs and the contracted
cash flows those GPUs generate — the financing technique that lets AI
infrastructure companies buy billions of dollars of accelerators without funding
them from equity.

## Overview

The structural problem: GPUs are enormous, front-loaded capex with a debated
useful life, bought by companies far smaller than the checks they are writing.
Funding them at the parent means equity dilution or expensive unsecured debt.

The solution that has emerged is **contract-backed ring-fencing**: drop the GPUs
into a bankruptcy-remote subsidiary, pledge the hardware, the subsidiary's equity,
and the customer's payment stream, and let lenders underwrite the *customer's*
credit rather than the sponsor's. If the offtaker is investment grade, the debt
can be too — even when the sponsor is not.

## The ingredients

- **A ring-fenced borrower** — a subsidiary holding only the hardware and the contract.
- **A creditworthy offtaker** — the debt rating tracks the customer, not the sponsor.
- **Customer prepayments** — zero-cost capital that shrinks the amount to borrow
  and pulls the blended funding cost well below the debt coupon.
- **A delayed draw term loan (DDTL)** — capacity committed now, drawn as hardware
  is delivered, so interest isn't paid on idle money.
- **Hedges** — on floating rates and, distinctively for data centers, on power costs.
- **DSCR covenants** — the cash-flow coverage test lenders actually police.

## Worked example: IREN's Hardware 3 facility

[[iren|IREN]]'s $3.65bn facility (closed June 1, 2026) is the reference
transaction — see [[iren-capital-structure]] for full terms. $2.10bn of 5.96%
senior notes due Dec 31, 2031 plus a $1.55bn DDTL at term SOFR + 2.25% sharing
that maturity, 6.00% blended cost of debt, rated **Fitch A / DBRS A (low)**,
secured on the GPUs, the subsidiary's equity and the Microsoft cash flows.
Note the **contract-matched tenor**: the debt matures Dec 31, 2031 *or earlier
if the final Microsoft service fee is paid first* — the borrowing is sized to
expire with the cash flow that services it, which is what makes the ring-fence
underwritable. Reported as the highest publicly rated GPU financing announced and
the first done in the U.S. private placement market.

## Vendor financing as the predecessor stage

Before a sponsor can reach the institutional market, GPU capex typically gets
bridged by the **vendor's own captive finance arm** — Dell Financial Services,
for [[iren|IREN]]. The pattern:

- Short tenor (24–36 months), matching the vendor's comfort with residual risk.
- A **$1 or bargain purchase option**, making it a finance lease — on-balance-sheet
  debt in substance.
- **High single-digit** pricing, because the lender is underwriting the sponsor
  and the hardware, not an investment-grade offtaker.
- Strategically attractive to the vendor: it closes the hardware sale, earns
  financing spread, and the lease can be syndicated or securitized into the ABS
  market to recycle capital.

The move from ~high-single-digit vendor leases to **5.96%** investment-grade
notes is the maturation step. Watching a sponsor's finance lease balance *shrink*
as a share of funded debt is a good proxy for whether its institutional financing
channel is actually scaling.

## The two costs, kept straight

Coverage of these deals routinely blends two different numbers:

- **Cost of debt** — what the borrowed money costs. IREN: 6.00%.
- **Blended cost of funding** — debt plus prepayments plus equity, weighted.
  IREN: 3.31%.

The gap between them is precisely the value of customer prepayments. A rising
prepayment share is the cheapest possible improvement to a GPU financing.

## Related

- [[iren|IREN Limited]] — the sponsor
- [[iren-capital-structure]] — where this sits in a full capital structure

## Sources

Web research, August 2026 — no `raw/` source ingested yet. Citations in
[[iren-capital-structure]].
