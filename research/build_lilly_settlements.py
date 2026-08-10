#!/usr/bin/env python3
"""
Eli Lilly private commercial lawsuit settlements since January 2017.
Scope: Lilly as plaintiff or defendant; negotiated settlements of private
commercial suits only (no government enforcement, no verdicts).
Pure data table - no formulas. Sources on the Sources tab.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

FONT = "Arial"
HDR_FILL = "D9E1F2"
NOTE_GREY = "595959"
thin = Side(style="thin", color="BFBFBF")
box = Border(left=thin, right=thin, top=thin, bottom=thin)

def f(bold=False, size=10, italic=False, color="000000"):
    return Font(name=FONT, bold=bold, size=size, italic=italic, color=color)

wb = openpyxl.Workbook()

# ---------------------------------------------------------------- main sheet
ws = wb.active
ws.title = "Settlements"
ws.sheet_view.showGridLines = False

ws["A1"] = "Eli Lilly - private commercial lawsuit settlements, January 2017 to August 2026"
ws["A1"].font = f(bold=True, size=14)
ws["A2"] = ("Scope: Lilly as plaintiff or defendant · negotiated settlements only (verdicts, arbitrations, "
            "government cases and pending suits are on the Context tab) · window matches David Ricks' tenure as CEO "
            "(January 2017 to present) · compiled August 10, 2026 from public reporting and SEC filings")
ws["A2"].font = f(italic=True, size=9, color=NOTE_GREY)

headers = ["Case", "Lilly's role", "Claim type", "Court and location", "Judge", "Suit filed",
           "Amount claimed", "Settlement date", "Settlement amount and terms", "Description and status"]
widths  = [26, 11, 20, 24, 20, 13, 22, 14, 38, 52]
for i, (h, w) in enumerate(zip(headers, widths), start=1):
    c = ws.cell(row=4, column=i, value=h)
    c.font = f(bold=True)
    c.fill = PatternFill("solid", fgColor=HDR_FILL)
    c.alignment = Alignment(vertical="center", wrap_text=True)
    c.border = box
    ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w

rows = [
    # 1 Cialis
    ["Cialis unit-dose patent litigation (Lilly and ICOS v. Teva, Watson/Actavis and other generics)",
     "Plaintiff",
     "Patent infringement (Hatch-Waxman)",
     "U.S. District Court, Eastern District of Virginia (Alexandria)",
     "Anthony J. Trenga",
     "2015-16 (consolidated actions)",
     "None - injunction sought to block generic entry until patent expiry (April 2020)",
     "July 12, 2017",
     "No cash payment disclosed. Royalty-bearing license allowing generic tadalafil entry from September 27, 2018, about 19 months before patent expiry",
     "Lilly sued five generic makers over the patent covering Cialis's unit-dose form. The case settled days before a July 17, 2017 trial; the court entered consent judgments recognizing the patent as valid and infringed. Closed."],
    # 2 Forteo
    ["Forteo (teriparatide) patent litigation (Lilly v. Teva, No. 1:16-cv-00596)",
     "Plaintiff",
     "Patent infringement (Hatch-Waxman)",
     "U.S. District Court, Southern District of Indiana (Indianapolis)",
     "Not named in public reporting",
     "March 2016",
     "None - injunction sought; six patents asserted (expiring December 2018 to August 2019) plus 30-month FDA stay",
     "January 2018",
     "Confidential; no cash disclosed. Teva allowed to launch generic Forteo as early as 2019, about one week before the last asserted patent expired",
     "Lilly sued Teva after its generic Forteo ANDA filing. Settled before trial. The agreement's missing end date later spawned Teva's 2024 breach-of-contract suit against Lilly (see Context tab). Patent case closed."],
    # 3 Eagle / Alimta
    ["Alimta (pemetrexed) litigation with Eagle Pharmaceuticals (No. 1:17-cv-01293; Eagle's antitrust countersuit No. 1:18-cv-01121)",
     "Plaintiff (defendant on Eagle's antitrust countersuit)",
     "Patent infringement; related antitrust counterclaims",
     "U.S. District Court, District of Delaware (Wilmington)",
     "Mitchell S. Goldberg (sitting by designation)",
     "September 2017",
     "None on the patent side - injunction sought; Eagle's antitrust damages unspecified",
     "December 13, 2019",
     "No cash disclosed. Mutual release of all claims. Eagle allowed a limited launch of Pemfexy (about a three-week supply) on February 1, 2022 and uncapped entry from April 1, 2022; Eagle dropped its antitrust suit",
     "Lilly sued Eagle over its ready-to-dilute pemetrexed alternative to Alimta; Eagle countersued alleging anticompetitive conduct. Global settlement resolved both cases before decision. Closed; Pemfexy launched February 2022."],
    # 4 Taltz / Genentech-Novartis
    ["Taltz patent disputes with Genentech, later Novartis (Genentech v. Lilly, S.D. Cal.; parallel European actions)",
     "Defendant",
     "Patent infringement (defense); patentee demanded royalties on Taltz",
     "U.S. District Court, Southern District of California (San Diego), plus German and other European courts",
     "Dana M. Sabraw (S.D. Cal.)",
     "July 2018 (U.S.); European actions followed",
     "Royalties on Taltz (ixekizumab) sales demanded under the IL-17A/F antibody patent - no public dollar figure; Taltz was a $2 billion-plus per year franchise, so exposure was material",
     "January 2021 (Germany); October 2022 (global)",
     "Cashless. January 2021 settlement withdrew and concluded the German litigation; October 2022 cashless settlement and mutual release with Novartis - mutual releases for past claims and covenants not to sue over Taltz and the patents Novartis had purchased from Genentech. Zero dollars changed hands",
     "Genentech sued Lilly in 2018 claiming Taltz infringed its newly issued IL-17A/F heterodimer antibody patent; Novartis (maker of rival Cosentyx) later bought the patents and continued enforcement. Lilly fought back hard - won a PTAB post-grant review invalidating claims and a UK revocation - and Swiss competition authorities raided Novartis over the enforcement campaign. Lilly exited paying nothing. Closed."],
    # 5 Insulin pricing
    ["Insulin pricing consumer class action (In re Insulin Pricing Litigation, No. 3:17-cv-00699; first complaint Chaires v. Novo Nordisk et al.)",
     "Defendant (with Novo Nordisk and Sanofi)",
     "Consumer protection / RICO (RICO counts dismissed 2019); alleged price-fixing-style scheme with PBMs",
     "U.S. District Court, District of New Jersey (Trenton/Newark)",
     "Brian R. Martinotti",
     "February 2017",
     "Not specified - treble damages sought for alleged inflation of insulin list prices; plaintiffs valued the settlement relief at over $500 million",
     "May 26, 2023 (terminated April 12, 2024)",
     "$13.5 million cash plus a four-year $35 per month out-of-pocket cap on Lilly insulins (Humalog, Humulin, Basaglar); plaintiffs' experts valued the cap above $500 million. Settlement terminated by joint stipulation after class certification was denied in January 2024",
     "Diabetes patients alleged Lilly and rivals inflated insulin list prices while rebating PBMs for formulary placement. Lilly settled after cutting insulin prices in March 2023, but the deal was scrapped when the court declined to certify settlement classes. Underlying litigation continues (see Context tab)."],
    # 6 Totality
    ["Compounded tirzepatide suit against Totality MediSpa",
     "Plaintiff",
     "Trademark infringement, false advertising, unfair competition (Lanham Act and state law)",
     "U.S. District Court, District of South Carolina (Charleston)",
     "Not named in public reporting",
     "September 2023",
     "Unspecified damages plus injunction",
     "May 2024 (announced June 2024)",
     "Undisclosed monetary payment to Lilly plus permanent restrictions: no use of Lilly branding, no claims of selling genuine or FDA-approved Mounjaro/Zepbound, mandatory non-FDA-approval disclaimers, adverse-event reporting to FDA",
     "Part of Lilly's first wave (September-October 2023) of suits against med spas and wellness centers selling compounded 'Mounjaro/Zepbound.' First publicly announced settlement of the campaign. Closed."],
    # 7 MangoRx
    ["False advertising suit against Mangoceuticals (MangoRx)",
     "Plaintiff",
     "False advertising (Lanham Act)",
     "U.S. District Court, Northern District of Texas (Dallas)",
     "Not named in public reporting",
     "October 31, 2024",
     "Unspecified damages plus injunction over claims that MangoRx's oral 'tirzepatide' products were FDA-approved",
     "June 23, 2025",
     "$20,000 paid to Lilly (per Mangoceuticals SEC filings) and MangoRx agreed to stop marketing and selling its tirzepatide-based products (confidential settlement and mutual release; paid June 27, 2025)",
     "Lilly alleged the men's-health telehealth company falsely advertised unapproved oral tirzepatide ('TRIM' products) as FDA-approved. One of the few compounding-campaign settlements with a disclosed dollar amount. Closed."],
]

r = 5
for row in rows:
    for i, val in enumerate(row, start=1):
        c = ws.cell(row=r, column=i, value=val)
        c.font = f(size=9)
        c.alignment = Alignment(vertical="top", wrap_text=True)
        c.border = box
    ws.row_dimensions[r].height = 92
    r += 1

note_r = r + 1
ws.cell(row=note_r, column=1, value=("Note on amounts claimed: Hatch-Waxman patent complaints seek injunctions, not money damages, so no dollar "
        "figure is pleaded; class-action and Lanham Act complaints typically plead unspecified damages. Where no figure was ever "
        "stated publicly, the column says so rather than guessing. Several settlement amounts are confidential by design."))
ws.cell(row=note_r, column=1).font = f(italic=True, size=9, color=NOTE_GREY)
ws.merge_cells(start_row=note_r, start_column=1, end_row=note_r + 1, end_column=10)
ws.cell(row=note_r, column=1).alignment = Alignment(wrap_text=True, vertical="top")

ws.freeze_panes = "A5"

# -------------------------------------------------------------- nektar watch
nw = wb.create_sheet("Nektar watch")
nw.sheet_view.showGridLines = False
nw.column_dimensions["A"].width = 30
nw.column_dimensions["B"].width = 105

nw["A1"] = "Nektar v. Lilly - settlement watch"
nw["A1"].font = f(bold=True, size=13)
nw["A2"] = ("Nektar Therapeutics v. Eli Lilly & Co., No. 3:23-cv-03943, N.D. California, Judge James Donato. "
            "Purpose of this tab: everything relevant to handicapping a settlement, as of August 10, 2026. Not investment or legal advice.")
nw["A2"].font = f(italic=True, size=9, color=NOTE_GREY)

nw_sections = [
    ("Case timeline", [
        ("July 2017", "Lilly-Nektar collaboration on rezpegaldesleukin (NKTR-358): $150 million upfront to Nektar, up to $250 million in milestones, plus royalties. Lilly led development and funding."),
        ("September 2022", "Lilly presents phase 1b atopic dermatitis data showing rezpeg missed statistical significance."),
        ("April 2023", "Lilly terminates the collaboration and returns rezpeg rights to Nektar."),
        ("August 7, 2023", "After obtaining raw data files, Nektar concludes Lilly miscalculated the efficacy data (drug actually hit significance) and sues: breach of contract, breach of implied covenant of good faith, negligent misrepresentation, unfair competition. Damages 'to be proven at trial' - no pleaded dollar figure."),
        ("2024", "Lilly's motion to dismiss denied; Lilly answers and counterclaims (breach of confidentiality provisions, defamation). Lilly admits the data were incorrectly calculated for both the atopic dermatitis and psoriasis trials, while denying Nektar's lupus-trial recruitment allegations."),
        ("October 7, 2025", "Court grants Lilly's motion to voluntarily dismiss its own counterclaims with prejudice - Lilly abandons its offensive claims."),
        ("October 27, 2025", "Original trial date, postponed by the federal government shutdown."),
        ("March 18, 2026", "Lilly's motion for summary judgment denied - Nektar's claims survive to a jury. Other pretrial motions pending."),
        ("August 13, 2026", "Pretrial conference (this week as of compilation)."),
        ("September 8, 2026", "Jury trial begins, San Francisco."),
    ]),
    ("Damages architecture", [
        ("Contract components", "Unpaid milestone payments (contract provided up to $250 million), lost royalties on rezpeg, and Lilly's abandoned development funding obligations."),
        ("Lost-value component", "Nektar alleges Lilly's mishandling destroyed years of program value while rezpeg was actually working. Nektar's June 2025 phase 2b win (stock up roughly 287%) and subsequent phase 3 start in atopic dermatitis strengthen the story that the asset was valuable and the delay costly."),
        ("No pleaded number", "The complaint deliberately pleads damages to be proven at trial. Plaintiff-side framing at trial plausibly reaches into the billions once lost program value is argued; Lilly will anchor to unpaid milestones."),
    ]),
    ("Settlement handicapping from the comps in this workbook", [
        ("Lilly's revealed preference as damages defendant", "Fight, don't pay: Emgality - fought a $176.5 million verdict through JMOL and appeal, still contesting after April 2026 reinstatement; Adocia - arbitrated a $1 billion-plus claim down to an $11.6 million award (about 1 cent on the dollar); UroPep - took a $20 million verdict rather than settle; insulin pricing - let a signed $13.5 million deal die and kept litigating; Streck - fighting a $183 million judgment. Lilly has never paid a large disclosed commercial settlement in the Ricks era."),
        ("When Lilly does settle as defendant", "Small or zero cash: Taltz - cashless mutual release after grinding the patentee down; insulin - $13.5 million cash was the headline number. Lilly settles when it can pay with something other than money (releases, licenses, caps)."),
        ("Eleventh-hour precedent", "Cialis settled days before trial in 2017. Lilly is willing to hold out to the courthouse steps and deal only when trial risk is fully crystallized - which is exactly the window Nektar is in now (pretrial conference August 13, trial September 8)."),
        ("What is different this time", "Three factors cut against Lilly's usual fight-it posture: (1) Lilly has already admitted the central factual predicate - the data were miscalculated; (2) summary judgment was denied, so a jury will hear a sympathetic David-vs-Goliath narrative with a validated drug; (3) willfulness-flavored allegations (scheme to bury a partner's drug after buying a competitor) carry punitive risk under California unfair-competition law. A confidential pre-verdict settlement is more plausible here than in any prior Lilly commercial case in this window."),
        ("Plausible settlement shapes", "If it settles: cash well below Nektar's trial ask but above nuisance level (the unpaid-milestone layer, up to $250 million, is the natural anchoring zone), possibly paired with non-cash consideration Lilly prefers - reinstated milestones or royalties, rights transfers, or even acquisition. Buyout rumors (shares spiked about 12% on Lilly-buyout chatter) show the market already prices an M&A-style resolution as one path."),
    ]),
    ("Signals checklist - what would telegraph a settlement", [
        ("Docket signals", "Referral to a magistrate settlement conference or private mediation; joint stipulations to continue the trial date; sudden withdrawal of pretrial motions; a bare 'notice of settlement' docket entry. Watch the docket around the August 13 pretrial conference."),
        ("Disclosure signals", "Lilly's Q3 2026 10-Q contingency note shifting from defending vigorously to accrual language (a loss that is probable and reasonably estimable means a number is being booked); any Nektar 8-K; Nektar suddenly resolving its own securities class action (filed April 2026 over trial-defect disclosures) can also hint at a cleanup for a deal."),
        ("Market signals", "Unusual NKTR volume or options activity; renewed buyout chatter naming Lilly. Nektar is small enough that any settlement is highly material to it and immaterial to Lilly - classic asymmetry that gets deals done quietly."),
        ("Access limitation", "This compilation could not read Lilly's own Q2 2026 contingency note directly (SEC and docket sites blocked from this environment; content obtained via search excerpts of Nektar's filings instead). Before acting, pull Lilly's 10-Q note 'Contingencies' and the live PACER docket - those two documents are the highest-value primary checks."),
    ]),
]

r = 4
for title, items in nw_sections:
    nw.cell(row=r, column=1, value=title).font = f(bold=True, size=11)
    nw.cell(row=r, column=1).fill = PatternFill("solid", fgColor=HDR_FILL)
    nw.cell(row=r, column=2).fill = PatternFill("solid", fgColor=HDR_FILL)
    r += 1
    for name, desc in items:
        nw.cell(row=r, column=1, value=name).font = f(bold=True, size=9)
        nw.cell(row=r, column=1).alignment = Alignment(vertical="top", wrap_text=True)
        c = nw.cell(row=r, column=2, value=desc)
        c.font = f(size=9)
        c.alignment = Alignment(vertical="top", wrap_text=True)
        nw.row_dimensions[r].height = 50
        r += 1
    r += 1

# ------------------------------------------------------------- context sheet
cx = wb.create_sheet("Context")
cx.sheet_view.showGridLines = False
cx.column_dimensions["A"].width = 30
cx.column_dimensions["B"].width = 100

cx["A1"] = "Related matters that are not private commercial settlements"
cx["A1"].font = f(bold=True, size=13)
cx["A2"] = "Included so the main table isn't mistaken for the whole litigation picture. Same period, January 2017 to August 2026."
cx["A2"].font = f(italic=True, size=9, color=NOTE_GREY)

sections = [
    ("Resolved by verdict, not settlement", [
        ("Teva v. Lilly - Emgality patents",
         "Teva sued Lilly in October 2018 in the District of Massachusetts (Judge Allison Burroughs), claiming Lilly's migraine drug "
         "Emgality infringes Ajovy CGRP-antibody patents. A Boston jury awarded Teva $176.5 million in 2022; Judge Burroughs overturned "
         "the verdict in 2023; the Federal Circuit reinstated it in April 2026. Still contested as of August 2026 - a verdict, not a settlement."),
        ("UroPep v. Lilly - Cialis BPH patent",
         "German patent pool Erfindergemeinschaft UroPep sued Lilly in the Eastern District of Texas over Cialis's use for enlarged "
         "prostate; a jury awarded roughly $20 million in 2017, later affirmed. Resolved by judgment, not settlement."),
    ]),
    ("Arbitration, not court settlement", [
        ("Adocia v. Lilly - BioChaperone insulin collaboration",
         "After Lilly terminated the ultra-rapid insulin partnership, French biotech Adocia pursued ICC arbitration seeking over "
         "$1 billion for breach of contract and trade-secret misuse. A 2018 partial award ordered Lilly to pay $11.6 million on one "
         "claim; the tribunal rejected the remaining claims in a later award. An arbitral award, not a negotiated settlement."),
    ]),
    ("Settled, but outside the commercial scope", [
        ("Axiron testosterone injury MDL (personal injury)",
         "About 400 product-liability suits over Lilly's Axiron testosterone gel, consolidated in MDL 2545 in the Northern District of "
         "Illinois before Judge Matthew Kennelly. Lilly reached a global settlement announced December 2017/January 2018; the amount "
         "is confidential. Personal-injury mass tort rather than a commercial dispute, so it sits here."),
        ("EEOC age-discrimination suit (government plaintiff)",
         "The EEOC sued Lilly USA over hiring bias against applicants 40 and older; settled in 2022 for $2.4 million plus programmatic "
         "relief. Government enforcement, so excluded from the main table."),
        ("Streck Medicaid rebate case (government-related, verdict)",
         "Whistleblower False Claims Act suit over Medicaid rebate underpayment; a 2022 jury verdict of $61 million was trebled to about "
         "$183 million. A verdict in a government-program case - excluded on both grounds."),
    ]),
    ("Pending as of August 2026 - no settlement", [
        ("Nektar Therapeutics v. Lilly - rezpegaldesleukin collaboration",
         "Nektar sued Lilly on August 7, 2023 in the Northern District of California (No. 3:23-cv-03943, Judge James Donato), "
         "alleging breach of contract, negligent misrepresentation and unfair competition: after buying Dermira (a competing "
         "atopic-dermatitis drug) for about $1.1 billion, Lilly allegedly botched the analysis of rezpeg's eczema and psoriasis "
         "trial data and schemed to bury the drug before returning it. No dollar amount is pleaded publicly - damages to be proven "
         "at trial; Nektar's later positive phase 2b results (stock up ~287%) strengthen its lost-value story. Lilly's countersuit "
         "(confidentiality breach and defamation) was voluntarily dismissed. Trial is set for September 8, 2026 with a pretrial "
         "conference August 13, 2026 - not settled as of this compilation, but a courthouse-steps settlement is a live possibility. "
         "If it settles, it becomes the closest breach-of-contract comp in this set - worth re-checking."),
        ("Teva v. Lilly - Forteo settlement breach",
         "Teva sued Lilly in November 2024 in the Southern District of Indiana (Judge Matthew Brookman), alleging Lilly breached the "
         "January 2018 Forteo settlement by using a later three-year FDA exclusivity to delay Teva's generic. Dismissed in 2025; the "
         "Seventh Circuit revived it on July 13, 2026 and remanded. Damages unspecified."),
        ("Tirzepatide compounding and telehealth campaign",
         "Lilly's April 2025 suits against telehealth sellers (Mochi Health, Fella Health, Henry Meds and others) and compounding "
         "pharmacies (Strive, Empower) remain pending; the suit against Willow Health was dismissed in September 2025 in the Central "
         "District of California (Judge Andre Birotte Jr.). A compounder has also sued Lilly and Novo Nordisk claiming they "
         "suppressed GLP-1 competition - also pending. More suits and settlements are likely - worth re-checking dockets."),
        ("Insulin pricing litigation, continued",
         "After the $13.5 million deal was scrapped, the New Jersey consumer case continues, and a separate MDL (No. 3080) consolidates "
         "payer and state-entity insulin-pricing suits. No Lilly settlement in the private tracks as of August 2026."),
    ]),
    ("Coverage caveats", [
        ("What this table can and cannot capture",
         "Confidential settlements with no public disclosure (common in commercial disputes) cannot be enumerated from public sources. "
         "Complaints often plead no dollar figure, so 'amount claimed' is frequently unspecified by design. Lilly's 10-K/10-Q legal "
         "proceedings notes and PACER dockets are the authoritative record. Settled-before-suit deals (demand letters) are also invisible. "
         "Pre-2017 items - for example the September 2015 Sanofi insulin glargine patent settlement - are excluded by the date cutoff."),
    ]),
]

r = 4
for title, items in sections:
    cx.cell(row=r, column=1, value=title).font = f(bold=True, size=11)
    cx.cell(row=r, column=1).fill = PatternFill("solid", fgColor=HDR_FILL)
    cx.cell(row=r, column=2).fill = PatternFill("solid", fgColor=HDR_FILL)
    r += 1
    for name, desc in items:
        cx.cell(row=r, column=1, value=name).font = f(bold=True, size=9)
        cx.cell(row=r, column=1).alignment = Alignment(vertical="top", wrap_text=True)
        c = cx.cell(row=r, column=2, value=desc)
        c.font = f(size=9)
        c.alignment = Alignment(vertical="top", wrap_text=True)
        cx.row_dimensions[r].height = 52
        r += 1
    r += 1

# -------------------------------------------------------------- sources sheet
src = wb.create_sheet("Sources")
src.sheet_view.showGridLines = False
src.column_dimensions["A"].width = 42
src.column_dimensions["B"].width = 95
src["A1"] = "Sources (accessed August 10, 2026)"
src["A1"].font = f(bold=True, size=13)

sources = [
    ("Cialis settlement", "Lilly press release, July 13, 2017 (prnewswire.com 300486978); Kirkland & Ellis news, July 2017 ('Eleventh Hour Settlement in Cialis Patent Suit'); Pharmaceutical Technology, 'Eli Lilly Resolves Patent Litigation Over Cialis'"),
    ("Forteo patent suit and settlement", "Finnegan case listing, Eli Lilly v. Teva, No. 1:16-cv-00596 (S.D. Ind.); Lilly 10-K FY2016/FY2017 legal proceedings; Bloomberg Law, 'Teva Revives Lilly Contract Suit Over Copy of Bone-Loss Drug'"),
    ("Eagle / Alimta settlement", "Eagle Pharmaceuticals 8-K, December 13, 2019 (SEC EDGAR); Justia docket, Lilly v. Eagle, No. 1:17-cv-01293 (D. Del.), and Eagle v. Lilly, No. 1:18-cv-01121; case caption 'Civ. No. 17-1293-MSG' (Judge Mitchell S. Goldberg); Law360, 'Eli Lilly Wins Stay In Eagle Antitrust Suit'"),
    ("Insulin pricing class action", "In re Insulin Pricing Litigation, No. 3:17-cv-00699 (D.N.J.), Judge Brian Martinotti; FiercePharma, May 2023 ('Eli Lilly inks $13.5M settlement') and April 2024 ('Eli Lilly, plaintiffs pull plug on $13.5M insulin pricing settlement'); Hagens Berman release, May 26, 2023 (settlement valued above $500 million); ClassAction.org and Top Class Actions coverage"),
    ("Totality MediSpa settlement", "Lilly investor release, 'Lilly Update on Mounjaro and Zepbound (tirzepatide) Compounding Litigation'; Xtalks and FiercePharma coverage, June 2024; Charleston Post and Courier, June 2024"),
    ("MangoRx settlement", "Mangoceuticals 10-Q filings, FY2025 (SEC EDGAR) - $20,000 payment, confidential settlement and mutual release dated June 23, 2025; Mangoceuticals 8-K, October 2024 (complaint filed October 31, 2024, N.D. Tex.)"),
    ("Emgality verdict history", "FiercePharma trial and appeal coverage; Pearce IP, April 16, 2026 ('Teva's US$176.5M damages award reinstated'); Bloomberg Law"),
    ("Forteo breach suit (pending)", "Teva Pharmaceuticals USA v. Eli Lilly, No. 25-2125 (7th Cir., July 13, 2026); The Indiana Lawyer, July 2026; Law360"),
    ("Nektar suit (pending)", "Nektar Therapeutics v. Eli Lilly, No. 3:23-cv-03943 (N.D. Cal., Judge James Donato), filed August 7, 2023 (CourtListener docket; N.D. Cal. case page); Nektar 10-Q for Q1 2026 (SEC EDGAR, nktr-20260331) - counterclaims dismissed with prejudice October 7, 2025, summary judgment denied March 18, 2026; STAT News and FierceBiotech, August 2023; BioSpace on the July 2017 deal terms ($150M upfront, up to $250M milestones) and Lilly-buyout rumors; Drug Discovery Trends on the phase 2b results, Lilly's data-miscalculation admission, and the September 8, 2026 trial date"),
    ("Taltz settlements", "Lilly 10-K FY2021 and FY2022 legal proceedings notes (SEC EDGAR): January 2021 German withdrawal, October 2022 cashless settlement and mutual release with Novartis; Genentech v. Lilly complaint, July 2018, S.D. Cal., Judge Dana M. Sabraw (Goodwin, Big Molecule Watch); FiercePharma, 'Roche demands royalties on Lilly's psoriasis drug Taltz'; Lexology on Novartis dropping IP actions after Swiss competition raids"),
    ("Compounding campaign", "Lilly investor releases, September-October 2023, June 2024, April 2025; CNBC, April 2025; BioSpace; Holland & Knight client alert, June 2025; Lengea Law on the Willow Health dismissal, September 2025"),
    ("Axiron MDL (context)", "Lexis Legal News, 'Global Settlement Reached In Eli Lilly Axiron Testosterone Injury Cases'; Drugwatch, January 2018; MDL 2545 (N.D. Ill., Judge Matthew Kennelly)"),
    ("Adocia arbitration (context)", "Adocia and Lilly press disclosures on ICC awards, 2018 and 2021"),
    ("Excluded government matters (context)", "EEOC release, 'Lilly to Pay $2.4 Million to Settle Nationwide EEOC Age Discrimination Lawsuit' (2022); PR Newswire, 'Jury Orders Eli Lilly to Pay $61 Million' (2022)"),
]
r = 3
for name, cite in sources:
    src.cell(row=r, column=1, value=name).font = f(bold=True, size=9)
    src.cell(row=r, column=1).alignment = Alignment(vertical="top", wrap_text=True)
    c = src.cell(row=r, column=2, value=cite)
    c.font = f(size=9)
    c.alignment = Alignment(vertical="top", wrap_text=True)
    src.row_dimensions[r].height = 40
    r += 1

src.cell(row=r + 1, column=1, value=("Compiled from public web reporting and SEC filings; no PACER access was used. "
         "Not legal advice; verify against dockets before relying on details."))
src.cell(row=r + 1, column=1).font = f(italic=True, size=9, color=NOTE_GREY)
src.merge_cells(start_row=r + 1, start_column=1, end_row=r + 1, end_column=2)

wb.save("/home/user/Mind-Map/research/Eli-Lilly-Settlements.xlsx")
print("saved")
