---
title: IREN — capital structure (as of August 2026)
type: note
aliases: [IREN capital structure, IREN debt stack]
tags: [finance, capital-structure, debt, ai-infrastructure, query-output]
created: 2026-08-25
updated: 2026-08-25
sources: []
---

A full walk of [[iren|IREN Limited]]'s capital structure — every debt instrument,
the ring-fenced [[gpu-financing|GPU financing]], and the equity layer — as of
August 25, 2026. Built from SEC filings and company press releases; **not yet
backed by an ingested `raw/` source** (see Data gaps).

## The shape of it

IREN runs a deliberately **two-tier** structure:

1. **Parent / holdco — unsecured convertible notes.** ~$6.35bn of principal
   across six series, all senior unsecured, all with capped calls to blunt
   dilution. This is the flexible, cheap-coupon, equity-linked layer.
2. **Subsidiary — secured, ring-fenced GPU financing.** A $3.65bn
   investment-grade facility at **IE US Hardware 3 LLC**, secured by the GPUs,
   the subsidiary's equity, and the Microsoft cash flows — isolated from the
   holdco converts.
3. **Vendor / GPU lease financing — Dell Financial Services.** A small but
   structurally distinct layer: short-tenor finance leases on GPUs, used as the
   bridge before institutional financing existed. $274.3m at March 31, 2026.
4. **Equity — a $6bn ATM plus opportunistic blocks.** Used both to fund capex
   and, notably, to *retire* convertible debt.

Total funded debt is roughly **$10.7bn** once the GPU facility is fully drawn
(~$6.75bn converts + $3.65bn secured + $0.27bn finance leases), against ~$2.6bn
cash (April 30, 2026).

IREN's own framing: **$9.3bn of funding secured in eight months** across four
buckets — customer prepayments, convertible notes, **GPU leasing**, and GPU
financing. The leasing bucket is the one most often left out of summaries.

## 1. Convertible notes (senior unsecured, holdco)

| Series | Coupon | Maturity | Principal | Notes |
|---|---|---|---|---|
| 2029 | 3.50% | Dec 15, 2029 | $233.4m | Stub; ~$316.6m repurchased Dec 2025 |
| 2030 | 3.25% | Jun 15, 2030 | $212.3m | Stub; ~$227.7m repurchased Dec 2025. Initial conversion price ~$16.81 |
| 2031 | 0.00% | Jul 1, 2031 | $1,000.0m | Zero-coupon |
| 2032 | 0.25% | Jun 1, 2032 | $1,150.0m | Dec 2025 deal ($1.0bn + $150m greenshoe) |
| 2033A | 1.00% | Jun 1, 2033 | $1,150.0m | Dec 2025 deal ($1.0bn + $150m greenshoe) |
| 2033B | 1.00% | Dec 1, 2033 | $3,000.0m | Priced May 12, 2026 at $2.6bn; closed May 14, 2026 at $3.0bn after full $400m greenshoe |

- **Subtotal at March 31, 2026:** $3,745.7m principal ($3.69bn carrying value).
- **Pro-forma including the May 2026 2033B notes: ~$6,745.7m principal.**
- Weighted-average cash coupon is very low — roughly **0.7%** — because the
  2031/2032/2033 series price at 0–1.00%. IREN is paying for capital in
  optionality, not interest.

### The May 2026 2033B notes ($3.0bn)
- Marketed at $2.0bn, priced May 12 at **$2.6bn**, closed May 14 at **$3.0bn**
  after the initial purchasers fully exercised a **$400m greenshoe**. Net
  proceeds ~$2.96bn. Senior unsecured, 1.00%, matures Dec 1, 2033.
- Initial conversion rate 13.6848 shares per $1,000 → **conversion price
  ~$73.07**, a 32.5% premium to the $55.15 close on May 11, 2026.
- **Capped call** cost **$201.3m** at the final deal size (quoted as $174.5m at
  the $2.6bn pricing); cap price **$110.30** (100% premium). Effectively pushes
  economic dilution out to $110.30.
- Proceeds: capped calls plus general corporate purposes / working capital.
- **Watch the deal size in coverage** — the widely syndicated headline is the
  $2.6bn *pricing* release; the *closing* release two days later is $3.0bn.

### The December 2025 refinancing (worth understanding)
A single coordinated three-legged trade on Dec 3, 2025:
- Priced **$2.0bn** of new converts (2032 + 2033A, later $2.3bn with greenshoes)
  at 0.25% / 1.00%.
- Priced a **registered direct equity offering**: 39,699,102 shares at $41.12 =
  **~$1,632.4m gross**.
- Used the equity proceeds to **repurchase $544.3m** of old, expensive,
  low-strike paper — ~$316.6m of the 3.50% 2029s and ~$227.7m of the 3.25%
  2030s.

The logic: the 2029/2030 notes had conversion prices set when the stock was in
the teens (2030s at ~$16.81), so they were deep in the money and effectively
equity already. Buying them back with fresh equity at $41.12 converted a
near-certain low-strike dilution into a known, higher-priced one, and reset the
convert stack to strikes of $73+.

## 2. GPU financing — $3.65bn investment grade (secured, ring-fenced)

Closed **June 1, 2026**, at subsidiary **IE US Hardware 3 LLC**, to fund the
Microsoft AI Cloud contract. This is the centerpiece.

Financing agreements dated **May 29, 2026**. Joint lead arrangers and
bookrunners **Goldman Sachs Bank USA** and **JPMorgan Chase Bank, N.A.**;
CSC Delaware Trust Company as administrative agent.

**Structure**
- **$2.10bn U.S. private placement** — Hardware 3's **5.96% senior notes due
  December 31, 2031**, issued under a note purchase agreement. The press release
  quotes the rate as "equivalent to SOFR + 2.13%"; the actual fixed coupon is
  **5.96%**. Amortizes by tranche on agreed schedules.
- **$1.55bn delayed draw term loan (DDTL)** — floating, **term SOFR + 2.25%**,
  also maturing **December 31, 2031**. Amortizes on agreed schedules.
- **Availability:** both the notes and the DDTL can be drawn until
  **May 29, 2027**.
- **Maturity:** **December 31, 2031** for both legs — or earlier, if the final
  service fee under the Microsoft contract is paid in full first. The debt is
  sized to die with the contract it funds.
- **Blended cost of debt: 6.00%**

**Ratings** — **Fitch A** and **DBRS A (low)**. Billed as the highest publicly
rated GPU financing announced to date, and the first GPU financing done in the
U.S. private placement market.

**Security & covenants**
- Secured by Hardware 3's **assets** (the GPUs), its **equity**, and the
  **Microsoft-related cash flows** — a genuine ring-fence, not a holdco guarantee.
- Minimum **debt service coverage ratio** covenants.
- **Hedged** on both interest rates (on the floating DDTL) and power costs.

**Why the 3.31% headline matters**
The facility plus Microsoft customer prepayments funds **$5.59bn of the $5.81bn
(~96%)** of GPU capex under the contract. Because a large slice is prepayment
(zero-cost customer capital) rather than debt, the **average financing cost is
3.31%** even though the *debt* costs 6.00%. Those are two different numbers and
are frequently conflated in coverage — 6.00% is the real cost of the borrowed
money; 3.31% is the blended cost of the whole funding package.

**The July 2026 contracts improve on this:** prepayments there run ~45% of
associated GPU capex, versus the lower prepayment share embedded in the
Microsoft deal. Better terms as IREN's counterparty set broadens.

## 3. Dell vendor financing and GPU leases

Distinguish two things that get conflated — **Dell as supplier** and **Dell
Financial Services as lender**.

### Dell as supplier (purchase commitments, not debt)
- **Nov 3, 2025** — Dell Marketing L.P., ~**$5.8bn** of GPUs and ancillary
  products/services, delivered in tranches from March 2026. This is the hardware
  behind the Microsoft/Horizon GB300 deployment at Childress, Texas.
- **Mar 4, 2026** — **Dell Canada Inc.** ~**$2.3bn**, and **Dell Marketing L.P.
  (Dell USA)** ~**$1.2bn**, both delivering in phases through H2 2026.
- Roughly **$9.3bn** of Dell purchase commitments in total. These are capex
  obligations, not borrowings — but they are what the debt stack exists to fund.

### Dell Financial Services as lender (actual debt)
- **Nov 5, 2025** — financing arrangements with **Dell Financial Services** for
  a portion of the GPU orders: **$199.8m**, structured as a **24-month lease**
  with a **$1 purchase option** at IREN's sole discretion at maturity.
- The $1 bargain purchase option makes this a **finance lease**, not an operating
  lease — it is on-balance-sheet debt in substance and in accounting.

### Earlier GPU lease (Aug 2025)
- **$102m** against a prior purchase of NVIDIA Blackwell B200/B300 GPUs,
  structured as a **36-month lease for 100% of purchase price** at a **high
  single-digit interest rate**. Lessor not named in the release.
- Note the pricing contrast: high-single-digit on a 2025 vendor lease versus
  **5.96%** on the 2026 investment-grade notes. That spread compression is the
  whole argument for the [[gpu-financing|ring-fenced structure]].

### Where it lands on the balance sheet
**Finance lease liability at March 31, 2026: $274.3m** present value —
$307.8m of undiscounted payments less a $33.6m discount. Undiscounted schedule:

| FY | Payment |
|---|---|
| FY2026 | $36.0m |
| FY2027 | $144.0m |
| FY2028 | $98.7m |
| FY2029 | $29.2m |

It fully amortizes by FY2029 — short tenor, consistent with 24–36 month GPU
leases. The balance exceeds the initial $199.8m facility, implying further
tranches were drawn.

### Where the $33.6m discount comes from
It is a **reported line item**, not a calculation — the "less: imputed interest"
row of the 10-Q's finance lease maturity table. By construction it is just
undiscounted payments less present value:

| | $000 |
|---|---|
| Total undiscounted lease payments | 307,849 |
| Less: present value discount (imputed interest) | (33,592) |
| **Present value = finance lease liability** | **274,256** |

It ties to within $1k (307,849 − 274,256 = 33,593 vs the 33,592 shown — rounding).
The four payment rows sum to 307,848, also $1 off the stated total, so the
rounding is in the filing's own rows.

**What it implies about the lease rate.** Solving for the rate that discounts
that payment stream to $274,256, from a 3/31/2026 measurement date:

| Payment timing assumed | Implied rate |
|---|---|
| Period end | 8.51% |
| Period midpoint | **10.48%** |
| Period start | 10.99% |

Since these are monthly lease payments, the midpoint convention is the right one,
so **~10.5%** is the best estimate. That **corrects an earlier assumption in this
note**: an 8.00% placeholder was used initially, which would imply a PV of
$281,428 — $7.2m too high. The real rate is above the "high single digit"
description attached to the Aug-2025 lease, which makes the contrast with the
5.96% investment-grade notes sharper still, not softer.

**Caveat:** the $274.3m is the reported finance lease line and may include
non-GPU finance leases; the filings should be read to isolate the DFS portion.

## 4. Equity

- **~341m** ordinary shares outstanding at March 31, 2026; **~357m** on more
  recent counts.
- **ATM program:** an Aug 28, 2025 shelf for $1bn was fully used —
  **66,707,732 shares for $1bn**. On **March 4, 2026** it was replaced with an
  amended and restated sales agreement for up to **$6bn**, a large standing
  dilution facility earmarked for data-center expansion, hardware and working
  capital.
- **Dec 2025 registered direct:** 39.7m shares at $41.12 (~$1.63bn), used for the
  convert repurchase above.
- **NVIDIA share right:** 5-year right to buy up to 30m shares at **$70**
  (~$2.1bn if exercised) — a potential future equity injection, not current debt.
- **Convert conversion overhang:** ~35.6m shares at $73.07 from the 2033B notes
  alone, hedged by capped calls to $110.30.

## Schedule format (book value / ask / market value / rating / maturity / coupon / interest)

A populated workbook lives at `wiki/assets/iren-debt-schedule.xlsx`. Structure and
the two columns that cannot be sourced:

- **Principal / Commitment** — added ahead of the requested columns because
  nothing downstream computes without a notional. Book value is *not* a
  substitute: the converts carry at amortized cost net of unamortized issuance
  costs, so book value < principal.
- **Book value as of 6/30/2026** — **not obtainable.** IREN's fiscal year ends
  June 30 and the FY2026 10-K was not filed as of 2026-08-25. Reference points
  from the 3/31/2026 10-Q: convertible notes payable $3.69bn, finance lease
  liability $274.3m.
- **Ask Price** — **not obtainable from public sources.** The converts are 144A;
  the Hardware 3 notes are a private placement. Needs a dealer run, Bloomberg or
  TRACE. Quoted as a percentage of par.
- **Market Value** = Principal x Ask Price / 100.
- **Rating** — only the Hardware 3 legs are rated (Fitch A / DBRS A (low)), and
  those ratings attach to the **ring-fenced subsidiary**, not to IREN Limited.
  Every convertible series is **NR**.
- **Maturity** — all known; see the tables above.
- **Coupon** — all known. The DDTL is floating, so it is computed as
  term SOFR + 2.25%. The finance lease rate is derived from the lease maturity
  table (see above), not assumed.
- **Interest** = Principal x Coupon, i.e. annual cash coupon at par. It is
  **not** GAAP interest expense: it excludes convertible discount accretion and
  issuance-cost amortization, which for a stack this convert-heavy is a large
  omission.

### Deriving term SOFR from the disclosures
The $2.1bn notes are disclosed both as a **5.96% fixed coupon** and as
"**SOFR + 2.13% equivalent**" at the 5/29/2026 pricing. Those two facts imply
**term SOFR = 3.83%** at pricing, which is the rate used to mark the floating
DDTL leg (3.83% + 2.25% = **6.08%**). Cleaner than guessing a rate.

### Summary output

| Layer | Principal ($000) | Wtd-avg coupon | Annual interest ($000) |
|---|---|---|---|
| Convertible notes (6 series) | 6,745,699 | 0.88% | 59,444 |
| Secured GPU financing (2 legs) | 3,650,000 | 6.01% | 219,400 |
| GPU finance leases | 274,256 | 10.48% (derived) | 28,742 |
| **Total funded debt** | **10,669,955** | **2.88%** | **307,586** |

The 0.88% versus 6.01% split is the whole story of this capital structure: the
converts are nearly free in cash terms and expensive in equity terms; the secured
GPU debt is the reverse.

**Excluded deliberately:** Dell purchase commitments (~$9.3bn) are capex
obligations, not debt.

## What to watch

- **The DDTL draw schedule** — $1.55bn of capacity expiring May 29, 2027, against
  a fixed Dec 31, 2031 maturity: every month of delay in drawing shortens the
  amortization runway rather than extending the tenor.
- **Whether the Hardware 3 template repeats.** If the NVIDIA and July 2026
  contracts get their own ring-fenced A-rated facilities, IREN has found a
  repeatable, non-dilutive way to fund GPU capex — arguably the single most
  important question about the company.
- **Prepayment percentage on new contracts** — 45% and rising is what pushes
  blended funding cost down.
- **Whether GPU leasing keeps shrinking as a share.** Dell Financial Services
  paper was the bridge; at 5.96% institutional money the vendor lease is the
  expensive option. A growing finance lease balance would suggest the
  investment-grade channel isn't scaling as planned.
- **The $6bn ATM** — how fast it is used is the dilution clock.

## Contradictions & caveats

- **Market cap figures conflict badly** across aggregators — one source reports
  $21.43bn as of June 22, 2026 and $12.02bn as of July 17, 2026. Both are cited
  by the same aggregator; at least one is wrong or mislabeled. Not relied on here.
- **Deal-size trap:** the May 2026 convert is widely reported as $2.6bn (the
  pricing release). It closed at **$3.0bn** after a fully exercised $400m
  greenshoe. Corrected here on 2026-08-25.
- Some coverage describes the May 2026 deal as "the 2033 notes,"
  conflating it with the Dec 2025 1.00% 2033A notes. They are **separate series**
  with different maturities (Jun 1, 2033 vs Dec 1, 2033) and different strikes.
- A "debt-to-equity of 0.34" figure circulates in coverage; it predates the
  May–June 2026 additions of $2.6bn converts and $3.65bn secured debt and should
  not be used as current.
- **Omission corrected 2026-08-25:** the first version of this note covered only
  converts and the $3.65bn facility, and missed the Dell Financial Services
  lease layer entirely. Total funded debt revised ~$10.4bn → **~$10.7bn**.
- Balance-sheet detail is stated as of **March 31, 2026** (Q3 FY26); the FY2026
  10-K (year ended June 30, 2026) may not be filed yet as of this writing, so
  post-quarter items are from press releases rather than audited statements.

## Data gaps

Worth ingesting into `raw/` to put this on a citable footing:
- IREN Form 10-Q for the quarter ended March 31, 2026
- IREN Form 10-K FY2025 (and FY2026 when filed)
- The Nov 3/5, 2025 8-K covering the Dell Marketing purchase agreement and the
  Dell Financial Services lease
- The Mar 4, 2026 8-K covering the Dell Canada / Dell USA purchase documentation
- The June 1, 2026 GPU financing press release and the related 8-K
  (IE US Hardware 3 LLC financing agreements, May 2026)

## Related

- [[iren|IREN Limited]] — the company
- [[gpu-financing]] — the financing technique

## Source URLs

- [IREN Form 10-Q, quarter ended March 31, 2026](https://www.sec.gov/Archives/edgar/data/0001878848/000187884826000026/iren-20260331.htm)
- [IREN Form 10-K FY2025](https://www.sec.gov/Archives/edgar/data/1878848/000187884825000063/iren-20250630.htm)
- [IREN Closes $3.65bn Investment-Grade GPU Financing (Jun 1, 2026)](https://www.globenewswire.com/news-release/2026/06/01/3304211/0/en/iren-closes-3-65bn-investment-grade-gpu-financing.html)
- [IREN Prices Upsized $2.6 Billion Convertible Notes Offering (May 12, 2026)](https://www.sec.gov/Archives/edgar/data/1878848/000114036126020669/ef20073131_ex99-1.htm)
- [IREN Announces Pricing of Ordinary Shares Offering to Fund the Repurchase of Convertible Notes (Dec 3, 2025)](https://www.globenewswire.com/news-release/2025/12/03/3198699/0/en/IREN-Announces-Pricing-of-Ordinary-Shares-Offering-to-Fund-the-Repurchase-of-Convertible-Notes.html)
- [IREN Business Update and Q3 FY26 Results (May 7, 2026)](https://www.globenewswire.com/news-release/2026/05/07/3290719/0/en/iren-business-update-and-q3-fy26-results.html)
- [IREN Signs $2.8bn in New Customer Contracts (Jul 20, 2026)](https://www.globenewswire.com/news-release/2026/07/20/3329624/0/en/IREN-Signs-2-8bn-in-New-Customer-Contracts-with-Leading-AI-Developers-Raises-2026-ARR-Target-to-over-4bn.html)
- [IREN increases ATM to $6 billion (Mar 4, 2026)](https://www.investing.com/news/sec-filings/iren-limited-increases-ordinary-share-offering-to-6-billion-under-sales-agreement-93CH-4542550)
- [IE US Hardware 3 LLC financing agreements 8-K (May 2026)](https://www.sec.gov/Archives/edgar/data/1878848/000114036126023427/ef20075181_8k.htm)
- [IREN Closes $3.0 Billion Convertible Notes Offering (May 14, 2026)](https://www.sec.gov/Archives/edgar/data/1878848/000114036126021285/ef20073507_ex99-1.htm)
- [Iren Ltd subsidiary secures $3.6 billion financing for GPU infrastructure](https://www.investing.com/news/sec-filings/iren-ltd-subsidiary-secures-36-billion-financing-for-gpu-infrastructure-93CH-4718871)
