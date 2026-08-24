---
title: Netlist — history, patents, litigation, and the Micron downside scenario
type: note
aliases: [Netlist analysis, NLST analysis, Netlist v. Micron]
tags: [company-analysis, patent-litigation, semiconductors, memory, ip-monetization]
created: 2026-08-24
updated: 2026-08-24
sources: []
---

Analysis of Netlist, Inc. (OTCQB: NLST) — its history, patent portfolio, litigation
campaign, settlement economics, and what actually happens to the company if Micron
prevails on appeal.

> **Sourcing note.** This note is a web-research output, not an ingest of a `raw/`
> source, so `sources:` is empty by design and citations are inline URLs. Facts here
> were verified by direct search against trade press, court, and company disclosures;
> items that could not be confirmed are marked **[UNVERIFIED]**.

---

## 0. The premise correction that reframes everything

The question as posed — *"what would happen to the company if MU won"* — assumes
Micron is the plaintiff. It is not. **Netlist sued Micron and won.** In May 2024 an
Eastern District of Texas jury found Micron **willfully** infringed and awarded
Netlist **$445 million**
([Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/micron-loses-patent-trial-must-pay-rival-netlist-dollar445-million-in-damages),
[Blocks & Files](https://www.blocksandfiles.com/data-management/2024/05/24/micron-hit-with-445m-netlist-damages-award/1598250)).

So "Micron wins" means **Micron wins its pending Federal Circuit appeal** and the
$445M award is vacated or gutted. That is a real and arguably *likely* outcome — see
§7 — but its consequences are far milder than the question implies, for one reason
established in §8: **Netlist never booked the money, and as of August 2026 it no
longer needs it.**

Two further premise corrections:

- **Netlist is not a Nasdaq issuer.** It voluntarily left Nasdaq in September 2018
  rather than execute a reverse split, and trades OTC — currently **OTCQB: NLST**
  ([move to OTCQX](https://www.prnewswire.com/news-releases/netlist-announces-move-to-otcqx-300718944.html)).
  There is therefore **no Nasdaq $1.00 minimum-bid delisting risk** in any downside case.
- **The Samsung war is over.** On ~5–6 August 2026 Samsung settled everything for up
  to **$897M** over five years (§5). Any analysis of Netlist's solvency written before
  that date is obsolete.

---

## 1. Company snapshot and history

| Item | Value |
|---|---|
| Founded | 2000, Irvine, California |
| Founder / CEO | Chun K. "C.K." Hong — co-founder, CEO since inception |
| Ticker | **OTCQB: NLST** (Nasdaq 2006–2018) |
| IPO | 30 November 2006, Nasdaq, 6.25M shares at $7.00 |
| Fiscal year | 52/53-week; FY2025 ended 27 Dec 2025 |

Netlist began as a maker of high-performance and specialty memory modules — custom,
high-density and very-low-profile DIMMs — for server and storage OEMs including IBM,
HP and Dell. Its differentiation was module-level engineering rather than owning a
DRAM fab, which is precisely why its value migrated into patents rather than silicon.

**The pivotal product is HyperCloud (2009).** A load-reduced DDR3 DIMM performing
**rank multiplication and load reduction**, built on Netlist's **distributed buffer
architecture** — an architecture the industry subsequently adopted for DDR4 LRDIMM
([Netlist](https://netlist.com/about/)). Netlist also pioneered **NVvault**, a
flash-backed non-volatile DIMM. HyperCloud's architecture is the root of essentially
every patent claim Netlist has since asserted against SK hynix, Samsung, Micron and
Google. Understand HyperCloud and you understand the entire litigation campaign: the
industry standardized on an approach Netlist says it invented first.

**Nasdaq exit (2018).** Shares had traded below $1.00 since August 2017. Netlist met
every Nasdaq Hearings Panel condition *except* effecting a reverse stock split; the
board declined the split and moved voluntarily to OTCQX effective 27 September 2018,
keeping the NLST ticker and full Exchange Act reporting status. No reverse split has
ever been executed.

---

## 2. The business today and financial condition

### FY2025 (year ended 27 December 2025) — verified

| Metric | FY2025 | Prior year |
|---|---|---|
| Net sales | **$188.6M** (+28%) | $147.1M |
| Q4 net sales | **$75.7M** (+121% YoY, +79% QoQ) | — |
| Gross profit | **$11.4M (~6% margin)** | $2.9M (~2%) |
| Net loss | **($24.8M)** / ($0.09)/sh | ($53.9M) / ($0.21)/sh |
| Cash + restricted cash | **$42.1M** | — |
| Total assets | $49.5M | — |
| Working capital | **($6.4M) deficit** | — |
| Stockholders' equity | **($5.2M) deficit** | — |

*Source: Netlist FY2025 earnings release, 3 March 2026, and FY2025 10-K (accession
0001104659-26-089262). These figures were independently verified 3-0 in adversarial
review.*

The shape of this business through 2025 was stark: **~$189M of revenue generating
only ~$11M of gross profit.** Most product revenue is low-margin resale of memory
sourced under the SK hynix supply agreement — itself a product of the 2021 litigation
settlement. Revenue growth was therefore not evidence of independence from IP
leverage; it was a *downstream consequence* of it. Netlist ended FY2025 with negative
equity and negative working capital.

### H1 FY2026 — the inflection

| Metric | Q2 FY2026 (ended 27 Jun 2026) | H1 FY2026 |
|---|---|---|
| Net sales | **$109.8M** (+163% YoY) | **$214.7M** (+204%) |
| Gross profit | **$22.9M** (+1,544%) | **$45.3M** (vs $2.7M) |
| Net income | **+$1.4M** (vs ($6.1M) loss) | — |
| Cash | $40.7M, minimal debt | — |

Liquidity backstops at Q2: **$10.5M** of warrant-exercise proceeds in the quarter,
**$10M** available on a working capital line, and **~$74M** available on an equity
line ([Q2 2026 results](https://www.stocktitan.net/news/NLST/netlist-reports-second-quarter-2026-rrx9m9s37qk6.html),
[earnings call](https://www.investing.com/news/transcripts/earnings-call-transcript-netlist-tops-q2-2026-revenue-forecast-on-strong-demand-93CH-4825688)).

**Netlist reached GAAP profitability in Q2 2026 — before a dollar of the Samsung
settlement landed.** Gross margin roughly tripled from FY2025's ~6% to ~21%. This is
the single most important fact for the downside scenario: the operating business no
longer requires litigation proceeds to survive.

---

## 3. Patent portfolio

The portfolio clusters around **load-reduced memory** and **hybrid memory**. Key
assets by role:

**The DDR4-era enforcement core:**
- **U.S. 7,619,912** ("Memory Module Decoder") — the '912 patent. Rank
  multiplication / memory module decoding. **Claim 16 carries $425M of the $445M
  Micron verdict.** Its validity is the central question in this entire analysis (§6, §7).
- **U.S. 11,093,417** — the '417 patent; $20M of the Micron verdict.

**The DDR5 / AI-era campaign (newer, and strategically decisive):**
- **U.S. 12,646,537** — asserted against Samsung **HBM** products
- **U.S. 12,650,937** — asserted against Samsung **DDR5 RDIMMs and MRDIMMs**
- **U.S. 10,025,731**, **10,217,523**, **12,373,366**, **12,675,407** — asserted in the
  Micron ITC action
- **U.S. 10,268,608**, **9,824,035**, **12,308,087** — additional DDR5/HBM assertions

The strategic point: **the forward-looking campaign does not depend on the '912
patent.** The DDR4-era assets that generated the historical verdicts are legally
distinct from the DDR5/HBM assets that drive future value. A '912 loss is a loss of
*past* damages, not of the franchise.

---

## 4. Litigation history and current docket

### Netlist v. SK hynix (2016–2021) → settled
ITC complaints in 2016 and 2017 over LRDIMM and RDIMM patents. Initial ITC rulings
went **against** Netlist; it persisted. Settled **5 April 2021**: SK hynix paid a
**$40M non-refundable upfront license fee**, plus cross-license, a supply agreement
entitling Netlist to purchase **up to $600M** of SK hynix memory, and HD CXL
collaboration ([Bloomberg Law](https://news.bloomberglaw.com/ip-law/netlist-will-get-40-million-from-sk-hynix-patent-settlement),
[IAM](https://www.iam-media.com/article/netlist-uses-ip-leverage-40-million-licence-sk-hynix-and-key-supply-agreement)).
This is the template for everything that followed: **cash + cross-license + supply
access**, not cash alone.

### Netlist v. Samsung (2015 JDLA → 2026 settlement)
A 2015 Joint Development and License Agreement broke down; Netlist sued.
- **21 April 2023** — E.D. Tex. jury (Chief Judge Gilstrap) finds **willful**
  infringement, awards **$303,150,000**; court upheld the verdict and confirmed no
  asserted claim invalid ([McKool Smith](https://www.mckoolsmith.com/newsroom-pressreleases-347)).
- **November 2024** — second E.D. Tex. verdict, **$118M** on three more patents,
  again willful ([McKool Smith](https://www.mckoolsmith.com/newsroom-pressreleases-371)).
- **September 2025** — Netlist escalates to a new ITC front (below).
- **August 2026** — global settlement (§5).

### Netlist v. Micron (the main event) → §7

### Netlist v. Google and the 2025–26 AI-memory wave
Netlist's dispute with Google dates to the early 2010s. Google now reappears as a
**respondent** in the new ITC campaign rather than as a standalone defendant.

- **30 September 2025** — ITC complaint against **Samsung, Google and Super Micro**
  alleging six patents infringed by Samsung DDR5 DIMMs and HBM, and by Google and
  Supermicro products containing them. **Instituted 29 December 2025 as
  Inv. No. 337-TA-1472**; hearing scheduled November 2026. **Nvidia and Broadcom** are
  named in the expanded action ([IPWatchdog](https://ipwatchdog.com/2025/10/01/netlist-continues-enforcement-campaign-samsung-dram-modules-itc/),
  [IAM](https://www.iam-media.com/article/netlist-opens-second-itc-front-against-samsung-google-nvidia-over-ai-memory-patents)).
  **[UNVERIFIED: current status of this investigation post-Samsung settlement — the
  Samsung respondent claims are presumably dismissed, but Google/Supermicro/Nvidia/
  Broadcom exposure may survive.]**
- **Micron ITC** — Inv. **No. 337-TA-1511**, respondents **Micron, Supermicro, HPE and
  Lenovo**, asserting U.S. 10,025,731; 10,217,523; 12,373,366; 12,675,407.
  **[UNVERIFIED: sources give conflicting dates — a complaint filed 12 August 2026 but
  institution on 15 July 2026, which is chronologically impossible. One of the two dates
  is wrong.]**
- **New Micron district action** — filed in C.D. Cal., transferred to **D. Del.,
  No. 1:26-cv-00362** (filed 1 April 2026), two patents. **[UNVERIFIED]**

The pattern is unmistakable: Netlist has **rotated its campaign from DDR4 to DDR5/HBM
and from memory makers to the AI infrastructure buyers** — Nvidia, Google, Supermicro,
HPE, Lenovo, Broadcom. That rotation is what makes the '912 outcome much less
existential than it looks.

---

## 5. Settlements and licensing economics

### SK hynix (April 2021)
$40M upfront + cross-license + up to $600M supply access. Note the supply agreement's
expiry (April 2026) was, through FY2025, a genuine structural risk to the resale
revenue base — now substantially mitigated by the Samsung supply agreement below.

### Samsung (August 2026) — the transformational deal
Announced ~5–6 August 2026, a five-year alliance settling **all pending actions**
between the parties:

| Term | Amount |
|---|---|
| Upfront license fee | **$239M** (~$200M net of Korean withholding) |
| Quarterly license fees | **up to $32.9M** (~$27.5M net) × **20 quarters** |
| **Gross five-year cap** | **up to $897M** |
| Supply agreement | up to **$300M/yr** DRAM + NAND, **$1.5B** aggregate |
| Equity | Samsung to purchase **10 million** Netlist shares |

Samsung's license is **royalty-bearing**; Netlist's license from Samsung is
**royalty-free**. Quarterly amounts run off a revenue formula and are **subject to
adjustments and refund rights**
([KED Global](https://www.kedglobal.com/korean-chipmakers/newsView/ked202608060003),
[8-K coverage](https://www.stocktitan.net/sec-filings/NLST/8-k-netlist-inc-reports-material-event-ed37f5423236.html),
[ip fray](https://ipfray.com/netlist-samsung-settle-multi-venue-patent-dispute-sign-five-year-memory-patent-cross-licensing-deal/)).
NLST rose 46–66% on the news.

**Strategic read:** Netlist converted a decade of litigation into an annuity plus
guaranteed supply — the SK hynix template at 20× scale. The $239M upfront alone is
roughly **six times** the company's entire year-end FY2025 cash balance and ~48× its
FY2025 gross profit.

---

## 6. Validity challenges: the PTAB and Federal Circuit scorecard

This is where Netlist's story is genuinely mixed, and where Micron's leverage lives.

**Against Netlist:**
- The **PTAB held claim 16 of the '912 patent unpatentable**, and the **Federal
  Circuit summarily affirmed on 5 March 2025**. ip fray reported that **more than 95%
  of the $445M Micron verdict ($425M) rests on that claim**
  ([ip fray](https://ipfray.com/more-than-95-of-netlists-445-million-jury-verdict-against-micron-is-based-on-patent-claim-invalidated-by-ptab/),
  [Sterne Kessler](https://www.sternekessler.com/news-insights/news/netlist-scores-445m-verdict-against-micron-but-is-the-patent-valid/)).
  Netlist's grievance is that the PTAB adopted a claim construction *diametrically
  opposed* to the one the USPTO had used to confirm the same claims in reexamination.
- The Federal Circuit affirmed unpatentability of **U.S. 10,268,608** in December 2025.
  **[UNVERIFIED]**

**For Netlist:**
- **20 February 2026** — Federal Circuit, **Micron Technology v. Netlist, No. 24-1312**
  (nonprecedential): affirmed PTAB decisions that **Micron failed to prove
  unpatentability** ([CAFC](https://www.cafc.uscourts.gov/02-20-2026-24-1312-micron-technology-inc-v-netlist-inc-opinion-24-1312-opinion-2-20-2026_2650235/),
  [IPWatchdog](https://ipwatchdog.com/2026/02/23/cafc-affirms-ptab-rulings-upholding-netlist-patent/)).
- Federal Circuit affirmed PTAB upholding the **'314 patent**, and separately the
  **'523 patent** validity. **[UNVERIFIED which patent maps to which decision]**

**Net assessment:** Netlist's *newer* patents have been surviving validity challenge;
its *oldest and most valuable* asserted claim — '912 claim 16 — has not. That
asymmetry is the whole story.

---

## 7. Netlist v. Micron in depth

| Element | Detail |
|---|---|
| Court | E.D. Texas |
| Trial | Began 20 May 2024; verdict 23–24 May 2024 |
| Patents | U.S. **7,619,912** ('912) and **11,093,417** ('417) |
| Accused products | **All Micron DDR4 RDIMMs and DDR4 LRDIMMs** |
| Verdict | **$445M**, **willful** infringement |
| Damages split | **$425M on '912 claim 16**; $20M on '417 |
| Post-trial | **11 June 2025** — court denied Micron's JMOL on willfulness, non-infringement and damages, and denied a new trial |
| Appeal | Micron noticed appeal **9 July 2025**, **Fed. Cir. No. 2025-1936 — pending** |
| Micron's position | Told the Federal Circuit the verdict was **"overreach"** ([Law360](https://www.law360.com/articles/2412067)) |

Netlist's counsel was **Irell & Manella**
([Irell](https://www.irell.com/ourwork-recent-matters-343)).

**The live question is not infringement — it is validity.** Micron lost infringement,
willfulness, damages and its new-trial motion at the district court, and lost its own
PTAB challenge on appeal in February 2026. But it does not need to win any of that. It
needs only the **already-affirmed invalidation of '912 claim 16** to hold.

Under *Fresenius v. Baxter* and *XY v. Trans Ova*, a final determination of
unpatentability that becomes final **before the infringement judgment is final and
non-appealable** extinguishes the damages tied to that claim. Netlist's judgment is on
appeal and therefore not final. **The mechanism to vaporize $425M of the $445M is
already substantially in place.**

---

## 8. Scenario analysis: what happens if Micron wins

*Sourced facts are cited above. This section is analytical inference and is labelled as such.*

### Case A — Micron wins on non-infringement only *(low probability)*
Micron already lost JMOL on non-infringement. Reversal would require the Federal
Circuit to find no substantial evidence — a steep standard. **Impact:** loss of $445M
that was never recorded; other cases unaffected, since non-infringement findings are
product-specific and do not bind Netlist elsewhere.

### Case B — '912 claim 16 invalidity stands *(the likely path)*
$425M of the award falls; the $20M '417 component may survive. **This is the modal
outcome and it is already ~most of the way there.**

**Financial impact: much smaller than intuition suggests.**
1. **No P&L or balance-sheet hit.** Netlist never recorded the award as revenue or a
   receivable — its own disclosures flag that collectability depends on the IPR
   appeals and that an appeal "would likely cause a lengthy delay… and could result in
   a reversal or reduction." Losing an unbooked asset costs zero accounting dollars.
2. **No going-concern event.** Post-Samsung, Netlist has ~$40.7M cash plus a **$239M
   upfront** payment (~$200M net), up to **$32.9M/quarter** for 20 quarters, a $74M
   equity line and a $10M credit line — against an operating business that was
   **already GAAP-profitable in Q2 2026** at $109.8M quarterly revenue and ~21% gross
   margin.
3. **No delisting risk.** OTCQB, minimum bid $0.01 (§0).
4. **Fee exposure under 35 U.S.C. §285 is low.** Netlist won a jury verdict, survived
   JMOL, and holds a willfulness finding. A patentee whose claim is later invalidated
   in a parallel PTAB proceeding is not thereby an "exceptional case" litigant.

### Case C — broad invalidity with collateral estoppel *(the real tail risk)*
If the Federal Circuit invalidated the '912 family broadly, *Blonder-Tongue* estoppel
would bind Netlist against **all** defendants on those claims.

**Impact — and its limits:**
- The **Samsung settlement is largely insulated**: it is an executed five-year
  contract covering a *portfolio* cross-license, not a single patent. But the quarterly
  fees are expressly **"subject to adjustments and refund rights."** Whether a broad
  invalidation triggers an adjustment is **the single most important unanswered
  question in this analysis** — the 8-K terms have not been read in full here.
  **[UNVERIFIED]**
- The **forward campaign is structurally insulated**: the ITC actions against Micron,
  Samsung, Google, Nvidia, Supermicro, HPE, Lenovo and Broadcom assert *different,
  newer* patents (12,646,537; 12,650,937; 10,025,731; 10,217,523; 12,373,366;
  12,675,407) reading on **DDR5 and HBM**, not the DDR4-era '912. Several have already
  survived PTAB and Federal Circuit review (§6).
- **The '912 is old technology.** It reads on DDR4 modules. Even fully valid, its
  remaining commercial runway is short.

### Bottom line
**A Micron appellate win would be a headline embarrassment and the loss of a large
paper award — not an existential event.** The scenario that would have been genuinely
dangerous was "Micron wins *and* Samsung holds out," against a company with negative
equity and $42M of cash. **The August 2026 Samsung settlement removed that scenario.**
The company's dependence has shifted from *winning verdicts* to *collecting an
annuity and selling memory* — and the annuity is contractual, while the product
business turned profitable on its own.

The sharper risk to Netlist today is not Micron. It is **concentration**: a single
counterparty (Samsung) now underwrites both the licensing annuity and the supply that
generates product revenue, on terms carrying refund rights.

---

## 9. Key uncertainties and what to watch

1. **Fed. Cir. No. 2025-1936** (Micron's appeal of the $445M) — timing and outcome.
2. **The exact refund/adjustment triggers in the Samsung agreement.** Read the 8-K
   in full. This is the highest-value open item.
3. **Whether ITC Inv. 337-TA-1472 survives** against Google, Supermicro, Nvidia and
   Broadcom now that Samsung has settled.
4. **The conflicting Micron ITC dates** (337-TA-1511) — filed 12 Aug 2026 vs instituted
   15 Jul 2026. Resolve against the ITC docket.
5. **SK hynix supply agreement** — expiry and any renewal, given Samsung now supplies.
6. **Whether Micron follows Samsung to the table.** With the '912 claim likely dead but
   a fresh DDR5/HBM ITC action pending exclusion orders against Micron *and its
   customers* (HPE, Lenovo, Supermicro), Micron's calculus mirrors Samsung's in 2026.

---

## Related

- [[netlist|Netlist, Inc.]]
- [[micron-technology|Micron Technology]]
- [[samsung-electronics|Samsung Electronics]]
- [[sk-hynix|SK hynix]]
- [[patent-assertion-monetization|Patent assertion monetization]]
