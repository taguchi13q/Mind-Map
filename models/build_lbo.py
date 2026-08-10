#!/usr/bin/env python3
"""
Fully-linked LBO model for Alkami Technology (ALKT).
Every computed cell is an Excel formula; the Assumptions tab drives all sheets.
Sources are documented on the Precedents tab and in cell comments.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import column_index_from_string as ci

# ---------------- style helpers ----------------
FONT = "Arial"
BLUE, GREEN, BLACK, WHITE = "0000FF", "008000", "000000", "FFFFFF"
NAVY, LBLUE, YELLOW, GREY = "1F3864", "D9E1F2", "FFF2CC", "F2F2F2"

def f(bold=False, color=BLACK, size=10, italic=False):
    return Font(name=FONT, bold=bold, color=color, size=size, italic=italic)

thin = Side(style="thin", color="BFBFBF")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
topline = Border(top=Side(style="thin", color="000000"))
dbl = Border(top=Side(style="thin", color="000000"), bottom=Side(style="double", color="000000"))

NF_USD  = '#,##0.0;(#,##0.0);"-"'
NF_USD0 = '#,##0;(#,##0);"-"'
NF_PX   = '$#,##0.00'
NF_PCT  = '0.0%;(0.0%);"-"'
NF_PCT2 = '0.00%;(0.00%);"-"'
NF_MULT = '0.0"x"'
NF_INT  = '#,##0'

def hdr(ws, cell, text, span=None, size=11):
    ws[cell] = text
    ws[cell].font = f(bold=True, color=WHITE, size=size)
    ws[cell].alignment = Alignment("left", "center")
    if span:
        ws.merge_cells(span)
        for row in ws[span]:
            for c in row:
                c.fill = PatternFill("solid", fgColor=NAVY)
    ws[cell].fill = PatternFill("solid", fgColor=NAVY)

def section(ws, row, text, lastcol="C"):
    ws[f"A{row}"] = text
    ws[f"A{row}"].font = f(bold=True, color=NAVY, size=10)
    for col in range(1, ci(lastcol)+1):
        c = ws.cell(row=row, column=col)
        c.fill = PatternFill("solid", fgColor=LBLUE)
        c.border = Border(bottom=Side(style="thin", color=NAVY))

def put(ws, cell, val, nf=None, font=None, note=None, align=None, fill=None, border=None):
    ws[cell] = val
    if nf: ws[cell].number_format = nf
    ws[cell].font = font or f()
    if align: ws[cell].alignment = Alignment(horizontal=align)
    if fill: ws[cell].fill = PatternFill("solid", fgColor=fill)
    if border: ws[cell].border = border
    if note:
        ws[cell].comment = Comment(note, "LBO model")

wb = openpyxl.Workbook()

# =====================================================================
# 1. COVER
# =====================================================================
cov = wb.active
cov.title = "Cover"
cov.sheet_view.showGridLines = False
for col in "ABCDEFGH": cov.column_dimensions[col].width = 14
cov.column_dimensions["A"].width = 3
cov.column_dimensions["B"].width = 34
put(cov, "B2", "Alkami Technology, Inc.  (NASDAQ: ALKT)", font=f(bold=True, color=NAVY, size=20))
put(cov, "B3", "Leveraged Buyout (LBO) Model — Illustrative Take-Private", font=f(bold=True, size=13))
put(cov, "B4", "Fully-linked & toggle-driven  ·  Entry LTM = FY2026E (guidance)  ·  5-yr hold to FY2031E",
    font=f(italic=True, color="595959"))
put(cov, "B6", "Prepared", font=f(bold=True)); put(cov, "C6", "August 10, 2026")
put(cov, "B7", "Spot price (Aug 7, 2026)", font=f(bold=True)); put(cov, "C7", 19.85, NF_PX, f(color=BLUE))
put(cov, "B8", "Base offer / share", font=f(bold=True))
put(cov, "C8", "=Assumptions!B14", NF_PX, f(color=GREEN))
put(cov, "D8", "(spot × (1 + base premium))", font=f(italic=True, color="595959"))

hdr(cov, "B10", "  Headline Outputs — Base Case (live-linked)", span="B10:E10")
outs = [
    ("Transaction Enterprise Value ($mm)", "=Assumptions!B18", NF_USD0),
    ("Entry EV / FY2026E Revenue", "=Assumptions!B55", NF_MULT),
    ("Entry EV / FY2026E Adj. EBITDA", "=Assumptions!B56", NF_MULT),
    ("New debt raised ($mm)", "=Assumptions!B24", NF_USD0),
    ("Debt % of Enterprise Value", "=Transaction!B23", NF_PCT),
    ("Sponsor equity invested ($mm)", "=Transaction!B26", NF_USD0),
    ("Exit EV / EBITDA (FY2031E)", "=Assumptions!B54", NF_MULT),
    ("Sponsor MOIC", "=Returns!B21", NF_MULT),
    ("Sponsor IRR (5-yr)", "=Returns!B22", NF_PCT),
]
r = 11
for lbl, formula, nf in outs:
    put(cov, f"B{r}", lbl); cov.merge_cells(f"B{r}:D{r}")
    put(cov, f"E{r}", formula, nf, f(bold=True, color=GREEN), align="right")
    for c in "BCDE": cov[f"{c}{r}"].border = box
    r += 1

hdr(cov, "B22", "  Contents", span="B22:E22")
toc = [
    ("Assumptions", "All toggles, scenario selector & operating drivers — EDIT HERE"),
    ("Transaction", "Sources & Uses, purchase price, entry multiples"),
    ("Operating Model", "Revenue → Adj. EBITDA build, FY2023A–FY2031E"),
    ("Debt Schedule", "Term-loan paydown, cash sweep, interest & coverage"),
    ("Returns", "Exit, MOIC, IRR + two-way sensitivity tables"),
    ("Precedents", "Comparable take-privates & debt/equity refs (sources)"),
]
r = 23
for name, desc in toc:
    put(cov, f"B{r}", f"→  {name}", font=f(bold=True, color=NAVY))
    put(cov, f"C{r}", desc, font=f(color="595959", size=9)); cov.merge_cells(f"C{r}:E{r}")
    r += 1
put(cov, f"B{r+1}", "Color key:  blue = input / lever   ·   black = formula   ·   green = cross-sheet link   ·   yellow = key toggle",
    font=f(italic=True, size=9, color="595959")); cov.merge_cells(f"B{r+1}:H{r+1}")
put(cov, f"B{r+2}", "Illustrative educational model from public filings & consensus press — not investment advice. "
    "Projections beyond FY2026 are the modeler's estimates, not company guidance.",
    font=f(italic=True, size=8, color="808080"))
cov.merge_cells(f"B{r+2}:H{r+3}")
cov[f"B{r+2}"].alignment = Alignment(wrap_text=True, vertical="top")

# =====================================================================
# 2. ASSUMPTIONS  (single source of truth)
# =====================================================================
a = wb.create_sheet("Assumptions")
a.sheet_view.showGridLines = False
a.column_dimensions["A"].width = 42
a.column_dimensions["B"].width = 13
a.column_dimensions["C"].width = 52
for col in "DEFGHIJKL": a.column_dimensions[col].width = 9
hdr(a, "A1", "  ALKAMI (ALKT) — LBO ASSUMPTIONS & TOGGLES", span="A1:C1", size=13)
put(a, "A2", "Edit blue / yellow cells. Scenario selector below drives growth, margin & exit multiple.  ($ in millions unless noted)",
    font=f(italic=True, color="595959"))

# scenario selector
section(a, 4, "ACTIVE SCENARIO")
put(a, "A5", "Scenario (Base / Bull / Bear)", font=f(bold=True))
put(a, "B5", "Base", font=f(bold=True, color=BLUE), fill=YELLOW, align="center", border=box)
put(a, "C5", "◄ pick from dropdown; recolors all scenario-driven cells", font=f(italic=True, color="595959"))
dv_sc = DataValidation(type="list", formula1='"Base,Bull,Bear"', allow_blank=False)
a.add_data_validation(dv_sc); dv_sc.add(a["B5"])

def row(cell_r, label, value, nf=None, note=None, blue=False, yellowcell=False, unit=""):
    put(a, f"A{cell_r}", label)
    fnt = f(color=BLUE) if (blue or isinstance(value, (int, float))) and not str(value).startswith("=") else f()
    if str(value).startswith("="): fnt = f(color=BLACK)
    put(a, f"B{cell_r}", value, nf, fnt, align="right", border=box,
        fill=YELLOW if yellowcell else None)
    if note: put(a, f"C{cell_r}", note, font=f(italic=True, color="595959", size=9))

# MARKET & OFFER
section(a, 7, "MARKET DATA & OFFER")
row(8,  "Current share price ($)", 19.85, NF_PX, "Aug 7, 2026 close (public quote)", blue=True)
row(9,  "Fully diluted shares (mm)", 106.4, NF_USD, "Q1'26 10-Q wtd-avg diluted ≈106.4mm", blue=True)
row(10, "Existing gross debt ($mm)", 0.0, NF_USD, "Alkami carries no funded debt (net cash)", blue=True)
row(11, "Cash & investments ($mm)", 99.1, NF_USD, "Cash + marketable securities, 12/31/25", blue=True)
row(12, "Offer premium to spot (%)", 0.30, NF_PCT, "Toggle — 30% ≈ typical SaaS take-private premium",
    blue=True, yellowcell=True)
put(a, "A14", "Offer price per share ($)", font=f(bold=True))
put(a, "B14", "=B8*(1+B12)", NF_PX, f(bold=True), align="right", border=box)
put(a, "A15", "Fully diluted equity purchase price", font=f(bold=True))
put(a, "B15", "=B14*B9", NF_USD, f(bold=True), align="right", border=box)
row(16, "  Plus: existing debt", "=B10", NF_USD)
row(17, "  Less: cash & investments", "=-B11", NF_USD)
put(a, "A18", "Transaction Enterprise Value (TEV)", font=f(bold=True, color=NAVY))
put(a, "B18", "=B15+B16+B17", NF_USD, f(bold=True, color=NAVY), align="right", border=dbl)

# STRUCTURE
section(a, 20, "TRANSACTION STRUCTURE (TOGGLES)")
put(a, "A21", "Debt sizing method", font=f(bold=True))
put(a, "B21", "% of TEV", None, f(color=BLUE), align="center", border=box)
a["B21"].fill = PatternFill("solid", fgColor=YELLOW)
put(a, "C21", "◄ '% of TEV' or 'x EBITDA'", font=f(italic=True, color="595959"))
dv_dm = DataValidation(type="list", formula1='"% of TEV,x EBITDA"', allow_blank=False)
a.add_data_validation(dv_dm); dv_dm.add(a["B21"])
row(22, "Debt as % of TEV", 0.35, NF_PCT, "Base 35% — high-growth SaaS take-privates: ~30–45% debt", blue=True, yellowcell=True)
row(23, "Debt leverage (x FY2026E Adj. EBITDA)", 5.0, NF_MULT, "Used only if method = 'x EBITDA'", blue=True)
put(a, "A24", "New debt raised ($mm)", font=f(bold=True))
put(a, "B24", '=IF(B21="% of TEV",B22*B18,B23*B35)', NF_USD, f(bold=True), align="right", border=box)
put(a, "C24", "ARR / recurring-revenue term loan (unitranche)", font=f(italic=True, color="595959"))
put(a, "A25", "Use target cash to fund deal?", font=f(bold=True))
put(a, "B25", "Yes", None, f(color=BLUE), align="center", border=box); a["B25"].fill = PatternFill("solid", fgColor=YELLOW)
dv_yn = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False)
a.add_data_validation(dv_yn); dv_yn.add(a["B25"])
row(26, "  Excess cash applied ($mm)", '=IF(B25="Yes",MAX(0,B11-B31),0)', NF_USD, "Cash above min stays a source of funds")
row(27, "Management / rollover equity (% of equity)", 0.00, NF_PCT, "Toggle — rolled equity earns same MOIC", blue=True, yellowcell=True)
row(28, "Advisory / transaction fees (% of TEV)", 0.020, NF_PCT, "M&A advisory, legal, other", blue=True)
row(29, "Financing fees (% of new debt)", 0.025, NF_PCT, "OID + arrangement fees", blue=True)
row(31, "Minimum cash to balance sheet ($mm)", 25.0, NF_USD, "Operating cash retained post-close", blue=True)

# OPERATING
section(a, 33, "OPERATING ASSUMPTIONS")
row(34, "FY2026E revenue — guidance midpoint ($mm)", 529.5, NF_USD, "Guidance $528–531mm (Q2'26 call); consensus ~$529.7mm", blue=True, yellowcell=True)
row(35, "FY2026E Adj. EBITDA — guidance mid ($mm)", 97.0, NF_USD, "Guidance $96–98mm (Q2'26 call)", blue=True, yellowcell=True)
put(a, "A36", "  FY2026E Adj. EBITDA margin", font=f()); put(a, "B36", "=B35/B34", NF_PCT, f(), align="right", border=box)
row(37, "D&A (% of revenue)", 0.030, NF_PCT, "≈ capitalized software + PP&E amort", blue=True)
row(38, "Capex + cap. software (% of revenue)", 0.020, NF_PCT, "FY25 capex ≈2% of rev (FCF $34.2mm vs OCF $42.9mm)", blue=True)
row(39, "Change in NWC (% of Δrevenue; +=cash source)", 0.020, NF_PCT, "Deferred-revenue benefit typical of SaaS", blue=True)
row(40, "Cash tax rate (%)", 0.15, NF_PCT, "Modest — sizeable NOLs from historical losses", blue=True)
row(41, "Years NOLs fully shield cash tax", 2, NF_INT, "Hold yrs 1–2 assumed ~zero cash tax", blue=True)
row(42, "Stock-based comp (% of revenue, memo)", 0.11, NF_PCT, "Memo only; excluded from Adj. EBITDA", blue=True)

# DEBT TERMS
section(a, 44, "DEBT TERMS")
row(45, "Cash interest rate — all-in (%)", 0.095, NF_PCT, "≈ SOFR ~4.5% + ~500bps unitranche spread", blue=True, yellowcell=True)
row(46, "Revolver commitment ($mm, undrawn)", 50.0, NF_USD, "Liquidity backstop", blue=True)
row(47, "Mandatory amortization (% of orig. debt / yr)", 0.010, NF_PCT, "1% annual TLB-style amort", blue=True)
row(48, "Cash-flow sweep (% of excess FCF)", 0.75, NF_PCT, "Excess FCF swept to debt paydown", blue=True, yellowcell=True)

# EXIT & TIMING
section(a, 50, "EXIT & TIMING")
row(51, "Hold period (years)", 5, NF_INT, "Entry 12/31/26 → exit 12/31/31", blue=True, yellowcell=True)
put(a, "A52", "Exit year", font=f()); put(a, "B52", "=2026+B51", '0', f(), align="right", border=box)
put(a, "A53", "Exit basis", font=f()); put(a, "B53", "EV/EBITDA", None, f(), align="center", border=box)
put(a, "A54", "Exit EV / EBITDA multiple (active scenario)", font=f(bold=True))
put(a, "B54", "=L65", NF_MULT, f(bold=True, color=GREEN), align="right", border=box)
put(a, "A55", "Entry EV / FY2026E revenue", font=f()); put(a, "B55", "=B18/B34", NF_MULT, f(), align="right", border=box)
put(a, "A56", "Entry EV / FY2026E Adj. EBITDA", font=f()); put(a, "B56", "=B18/B35", NF_MULT, f(), align="right", border=box)

# SCENARIO DRIVER MATRIX
section(a, 59, "SCENARIO DRIVERS  (edit rows 61–63)", lastcol="L")
heads = ["Scenario","Rev gr '27","'28","'29","'30","'31","EBITDA mgn '27","'28","'29","'30","'31","Exit EV/EBITDA"]
for i, h in enumerate(heads):
    c = a.cell(row=60, column=1+i, value=h)
    c.font = f(bold=True, color=WHITE, size=9); c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment("center", "center", wrap_text=True); c.border = box
scen = {
    61: ("Base", 0.18,0.16,0.14,0.13,0.12, 0.21,0.24,0.26,0.28,0.30, 16.0),
    62: ("Bull", 0.21,0.19,0.17,0.15,0.14, 0.225,0.26,0.29,0.31,0.33, 18.0),
    63: ("Bear", 0.15,0.12,0.10,0.09,0.08, 0.195,0.21,0.22,0.23,0.24, 13.0),
}
for rr, vals in scen.items():
    put(a, f"A{rr}", vals[0], font=f(bold=True, color=BLUE), border=box, align="center")
    for j in range(1, 6):
        put(a, f"{chr(66+j-1)}{rr}", vals[j], NF_PCT, f(color=BLUE), align="right", border=box)
    for j in range(6, 11):
        put(a, f"{chr(66+j-1)}{rr}", vals[j], NF_PCT, f(color=BLUE), align="right", border=box)
    put(a, f"L{rr}", vals[11], NF_MULT, f(color=BLUE), align="right", border=box)
# active row 65 via INDEX/MATCH
put(a, "A65", "ACTIVE →", font=f(bold=True, color=NAVY), border=box, align="center")
for col in "BCDEFGHIJK":
    put(a, f"{col}65", f"=INDEX({col}61:{col}63,MATCH($B$5,$A$61:$A$63,0))", NF_PCT,
        f(bold=True, color=BLACK), align="right", border=box)
put(a, "L65", "=INDEX(L61:L63,MATCH($B$5,$A$61:$A$63,0))", NF_MULT, f(bold=True), align="right", border=box)
put(a, "A67", "Growth & margin here reflect FY26 guidance + a decelerating street-consensus glide path; "
    "flex per scenario. Exit multiple compresses vs. entry as growth matures.",
    font=f(italic=True, color="595959", size=9)); a.merge_cells("A67:L68")
a["A67"].alignment = Alignment(wrap_text=True, vertical="top")

# =====================================================================
# 3. TRANSACTION — Sources & Uses
# =====================================================================
t = wb.create_sheet("Transaction")
t.sheet_view.showGridLines = False
t.column_dimensions["A"].width = 40; t.column_dimensions["B"].width = 13
t.column_dimensions["C"].width = 10; t.column_dimensions["D"].width = 40
hdr(t, "A1", "  TRANSACTION — SOURCES & USES  ($mm)", span="A1:D1", size=13)

section(t, 3, "USES OF FUNDS", lastcol="C")
uses = [
    ("Purchase fully-diluted equity", "=Assumptions!B15"),
    ("Refinance existing debt", "=Assumptions!B10"),
    ("Advisory / transaction fees", "=Assumptions!B28*Assumptions!B18"),
    ("Financing fees (OID + arrangement)", "=Assumptions!B29*Assumptions!B24"),
]
r = 4
for lbl, formula in uses:
    put(t, f"A{r}", lbl); put(t, f"B{r}", formula, NF_USD, f(color=GREEN), align="right", border=box); r += 1
put(t, f"A{r}", "Total uses", font=f(bold=True))
put(t, f"B{r}", f"=SUM(B4:B{r-1})", NF_USD, f(bold=True), align="right", border=dbl)
uses_total = r

section(t, r+2, "SOURCES OF FUNDS", lastcol="C")
sr = r+3
srcs = [
    ("New term loan (unitranche)", "=Assumptions!B24"),
    ("Excess cash on balance sheet", "=Assumptions!B26"),
    ("Management / rollover equity", "=Assumptions!B27*Assumptions!B15"),
]
for lbl, formula in srcs:
    put(t, f"A{sr}", lbl); put(t, f"B{sr}", formula, NF_USD, f(color=GREEN), align="right", border=box); sr += 1
put(t, f"A{sr}", "Sponsor equity (plug)", font=f(bold=True))
put(t, f"B{sr}", f"=B{uses_total}-SUM(B{r+3}:B{sr-1})", NF_USD, f(bold=True, color=BLUE), align="right", border=box)
sponsor_row = sr
sr += 1
put(t, f"A{sr}", "Total sources", font=f(bold=True))
put(t, f"B{sr}", f"=SUM(B{r+3}:B{sr-1})", NF_USD, f(bold=True), align="right", border=dbl)
put(t, f"C{sr}", f"=IF(ROUND(B{sr}-B{uses_total},1)=0,\"✓ balances\",\"CHECK\")",
    font=f(italic=True, color=GREEN)); t[f"C{sr}"].alignment = Alignment("left")

# capitalization summary
section(t, sr+2, "CAPITALIZATION & ENTRY METRICS", lastcol="D")
cap = sr+3
mets = [
    ("Enterprise Value ($mm)", "=Assumptions!B18", NF_USD),
    ("Net debt at close ($mm)", "=Assumptions!B24-Assumptions!B31", NF_USD),
    ("Total equity (sponsor + rollover) ($mm)", f"=B{sponsor_row}+B{r+5}", NF_USD),
    ("Debt % of Enterprise Value", "=Assumptions!B24/Assumptions!B18", NF_PCT),
    ("Equity % of Enterprise Value", "=1-Assumptions!B24/Assumptions!B18", NF_PCT),
    ("Sponsor equity invested ($mm)", f"=B{sponsor_row}", NF_USD),
    ("Sponsor ownership at close", f"=B{sponsor_row}/(B{sponsor_row}+B{r+5})", NF_PCT),
    ("Entry net-debt / FY2026E Adj. EBITDA", "=(Assumptions!B24-Assumptions!B31)/Assumptions!B35", NF_MULT),
    ("Entry EV / FY2026E revenue", "=Assumptions!B55", NF_MULT),
    ("Entry EV / FY2026E Adj. EBITDA", "=Assumptions!B56", NF_MULT),
]
for lbl, formula, nf in mets:
    put(t, f"A{cap}", lbl); put(t, f"B{cap}", formula, nf, f(color=BLACK if lbl.startswith("Debt %") or "/" in lbl or "%" in lbl else GREEN), align="right", border=box)
    cap += 1
# fix ownership/debt% fonts (they are formulas referencing sheets -> keep black ok)

# NOTE: B23 used by Cover = Debt % of EV. Map it: it's at row (cap start +3)
# We'll expose a stable ref: put Debt % of EV explicitly at B23
put(t, "F1", "")  # noop
# stable cells referenced elsewhere:
#   Transaction!B23 -> Debt % of EV ; Transaction!B26 -> Sponsor equity
# Ensure those rows: we can't guarantee 23/26, so add explicit anchor cells:
put(t, "A21", "Anchor: Debt % of EV", font=f(size=8, color="BFBFBF"))
put(t, "B23", "=Assumptions!B24/Assumptions!B18", NF_PCT, f(color=BLACK), align="right")
put(t, "A25", "Anchor: Sponsor equity", font=f(size=8, color="BFBFBF"))
put(t, "B26", f"=B{sponsor_row}", NF_USD, f(color=BLACK), align="right")
put(t, "A28b" if False else "A27", "(anchor cells for Cover links)", font=f(size=8, italic=True, color="BFBFBF"))

# store sponsor_row & rollover_row for Returns
ROLLOVER_ROW = r+5
SPONSOR_ROW = sponsor_row

# =====================================================================
# 4. OPERATING MODEL
# =====================================================================
om = wb.create_sheet("Operating Model")
om.sheet_view.showGridLines = False
om.column_dimensions["A"].width = 34
for col in "BCDEFGHIJ": om.column_dimensions[col].width = 11
hdr(om, "A1", "  OPERATING MODEL — Revenue to Adj. EBITDA & Free Cash Flow", span="A1:J1", size=12)
put(om, "A2", "($ in millions)", font=f(italic=True, color="595959"))
yrs = ["FY2023A","FY2024A","FY2025A","FY2026E","FY2027E","FY2028E","FY2029E","FY2030E","FY2031E"]
put(om, "A3", "Fiscal year", font=f(bold=True))
for i, y in enumerate(yrs):
    c = om.cell(row=3, column=2+i, value=y)
    c.font = f(bold=True, color=WHITE, size=9); c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment("center"); c.border = box
# columns: B..J = index 2..10 ; projected E..J = 5..10; FY26=E(5)
cols = "BCDEFGHIJ"
# Revenue (row4)
put(om, "A4", "Revenue", font=f(bold=True))
put(om, "B4", 265.0, NF_USD, f(color=BLUE), align="right", note="FY2023A ≈ $265mm (FY24 $333.8mm ÷ 1.26)")
put(om, "C4", 333.8, NF_USD, f(color=BLUE), align="right", note="FY2024A total revenue (+26% y/y)")
put(om, "D4", 443.6, NF_USD, f(color=BLUE), align="right", note="FY2025A total revenue (+32.9% y/y)")
put(om, "E4", "=Assumptions!B34", NF_USD, f(color=GREEN), align="right")
growth_active = ["Assumptions!B65","Assumptions!C65","Assumptions!D65","Assumptions!E65","Assumptions!F65"]
for k, col in enumerate("FGHIJ"):
    prev = cols[cols.index(col)-1]
    put(om, f"{col}4", f"={prev}4*(1+{growth_active[k]})", NF_USD, f(), align="right")
# growth (row5)
put(om, "A5", "  % growth", font=f(italic=True))
for col in "CDEFGHIJ":
    prev = cols[cols.index(col)-1]
    put(om, f"{col}5", f"=IFERROR({col}4/{prev}4-1,\"\")", NF_PCT, f(italic=True, color="595959"), align="right")
# Adj EBITDA (row6)
put(om, "A6", "Adjusted EBITDA", font=f(bold=True))
put(om, "B6", -1.6, NF_USD, f(color=BLUE), align="right", note="FY2023A Adj. EBITDA $(1.6)mm")
put(om, "C6", 26.9, NF_USD, f(color=BLUE), align="right", note="FY2024A Adj. EBITDA $26.9mm")
put(om, "D6", 59.1, NF_USD, f(color=BLUE), align="right", note="FY2025A Adj. EBITDA $59.1mm (13.3% margin)")
put(om, "E6", "=Assumptions!B35", NF_USD, f(color=GREEN), align="right")
mgn_active = ["Assumptions!G65","Assumptions!H65","Assumptions!I65","Assumptions!J65","Assumptions!K65"]
for k, col in enumerate("FGHIJ"):
    put(om, f"{col}6", f"={col}4*{mgn_active[k]}", NF_USD, f(), align="right")
# margin (row7)
put(om, "A7", "  % margin", font=f(italic=True))
for col in "BCDEFGHIJ":
    put(om, f"{col}7", f"=IFERROR({col}6/{col}4,\"\")", NF_PCT, f(italic=True, color="595959"), align="right")
# D&A (row8)
put(om, "A8", "Less: D&A", font=f())
for col in "EFGHIJ":
    put(om, f"{col}8", f"=-{col}4*Assumptions!$B$37", NF_USD, f(), align="right")
# EBIT (row9)
put(om, "A9", "Adj. EBIT", font=f(bold=True))
for col in "EFGHIJ":
    put(om, f"{col}9", f"={col}6+{col}8", NF_USD, f(bold=True), align="right", border=topline)
# Capex (row10)
put(om, "A10", "Capex + cap. software", font=f())
for col in "EFGHIJ":
    put(om, f"{col}10", f"={col}4*Assumptions!$B$38", NF_USD, f(), align="right")
# Change in NWC (row11)
put(om, "A11", "Δ Net working capital (cash source)", font=f())
for k, col in enumerate("FGHIJ"):
    prev = cols[cols.index(col)-1]
    put(om, f"{col}11", f"=({col}4-{prev}4)*Assumptions!$B$39", NF_USD, f(), align="right")
put(om, "E11", "=(E4-D4)*Assumptions!$B$39", NF_USD, f(), align="right")
# SBC memo (row12)
put(om, "A12", "Memo: stock-based comp", font=f(italic=True, color="595959"))
for col in "EFGHIJ":
    put(om, f"{col}12", f"={col}4*Assumptions!$B$42", NF_USD, f(italic=True, color="595959"), align="right")
put(om, "A14", "Actuals (FY23A–FY25A) are reported figures; FY26E = guidance midpoint; FY27E–FY31E driven by the "
    "active scenario on Assumptions. Adj. EBITDA excludes SBC (shown as memo).",
    font=f(italic=True, color="595959", size=9)); om.merge_cells("A14:J15")
om["A14"].alignment = Alignment(wrap_text=True, vertical="top")

# =====================================================================
# 5. DEBT SCHEDULE
# =====================================================================
d = wb.create_sheet("Debt Schedule")
d.sheet_view.showGridLines = False
d.column_dimensions["A"].width = 36
for col in "BCDEF": d.column_dimensions[col].width = 12
hdr(d, "A1", "  DEBT SCHEDULE & FREE-CASH-FLOW SWEEP", span="A1:F1", size=12)
put(d, "A2", "($mm) · interest accrues on beginning balance (no circularity)", font=f(italic=True, color="595959"))
dyrs = ["FY2027E","FY2028E","FY2029E","FY2030E","FY2031E"]
put(d, "A3", "Fiscal year", font=f(bold=True))
for i, y in enumerate(dyrs):
    c = d.cell(row=3, column=2+i, value=y)
    c.font = f(bold=True, color=WHITE, size=9); c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment("center"); c.border = box
# map: Debt col B..F  <->  Operating Model col F..J
om_map = {"B":"F","C":"G","D":"H","E":"I","F":"J"}
dcols = "BCDEF"
# Row plan
# 4 Beginning term loan
# 5 Adj EBITDA
# 6 Less cash taxes
# 7 Less capex
# 8 Add change in NWC
# 9 Less cash interest
# 10 Cash flow avail for debt service (CFADS)
# 11 Less mandatory amortization
# 12 Less optional cash sweep
# 13 Ending term loan
# 14 -- cash --
# 15 Beginning cash
# 16 Ending cash
# 17 Net debt (end)
# 18 memo interest coverage
# 19 memo net debt / EBITDA
put(d, "A4", "Beginning term loan", font=f(bold=True))
put(d, "B4", "=Transaction!B" + str(4), NF_USD, f(color=GREEN), align="right")  # New term loan is Transaction!B(r+3)= B? -> use Assumptions
put(d, "B4", "=Assumptions!B24", NF_USD, f(color=GREEN), align="right")
for col in "CDEF":
    prev = dcols[dcols.index(col)-1]
    put(d, f"{col}4", f"={prev}13", NF_USD, f(), align="right")
put(d, "A5", "Adj. EBITDA", font=f())
for col in dcols:
    put(d, f"{col}5", f"='Operating Model'!{om_map[col]}6", NF_USD, f(color=GREEN), align="right")
# taxes: year index B=1..F=5 ; shield if index<=NOLyears
put(d, "A6", "Less: cash taxes", font=f())
for i, col in enumerate(dcols):
    yi = i+1
    ebit = f"'Operating Model'!{om_map[col]}9"
    interest = f"{col}9"
    put(d, f"{col}6", f"=-IF({yi}>Assumptions!$B$41,MAX(0,({ebit}-{interest}))*Assumptions!$B$40,0)",
        NF_USD, f(), align="right")
put(d, "A7", "Less: capex + cap. software", font=f())
for col in dcols:
    put(d, f"{col}7", f"=-'Operating Model'!{om_map[col]}10", NF_USD, f(color=GREEN), align="right")
put(d, "A8", "Add: Δ net working capital", font=f())
for col in dcols:
    put(d, f"{col}8", f"='Operating Model'!{om_map[col]}11", NF_USD, f(color=GREEN), align="right")
put(d, "A9", "Less: cash interest", font=f())
for col in dcols:
    put(d, f"{col}9", f"=-{col}4*Assumptions!$B$45", NF_USD, f(), align="right")
put(d, "A10", "Cash flow avail. for debt service", font=f(bold=True))
for col in dcols:
    put(d, f"{col}10", f"={col}5+{col}6+{col}7+{col}8+{col}9", NF_USD, f(bold=True), align="right", border=topline)
put(d, "A11", "Less: mandatory amortization", font=f())
for col in dcols:
    put(d, f"{col}11", f"=-MIN({col}4,Assumptions!$B$24*Assumptions!$B$47)", NF_USD, f(), align="right")
put(d, "A12", "Less: optional cash sweep", font=f())
for col in dcols:
    # sweep = sweep% * max(0, CFADS + mand(neg)) capped at remaining balance
    put(d, f"{col}12",
        f"=-MIN(MAX(0,({col}10+{col}11)*Assumptions!$B$48),{col}4+{col}11)",
        NF_USD, f(), align="right")
put(d, "A13", "Ending term loan", font=f(bold=True))
for col in dcols:
    put(d, f"{col}13", f"={col}4+{col}11+{col}12", NF_USD, f(bold=True), align="right", border=topline)
put(d, "A15", "Beginning cash", font=f())
put(d, "B15", "=Assumptions!B31", NF_USD, f(color=GREEN), align="right")
for col in "CDEF":
    prev = dcols[dcols.index(col)-1]
    put(d, f"{col}15", f"={prev}16", NF_USD, f(), align="right")
put(d, "A16", "Ending cash", font=f(bold=True))
for col in dcols:
    put(d, f"{col}16", f"={col}15+{col}10+{col}11+{col}12", NF_USD, f(bold=True), align="right", border=topline)
put(d, "A17", "Net debt (end of year)", font=f(bold=True, color=NAVY))
for col in dcols:
    put(d, f"{col}17", f"={col}13-{col}16", NF_USD, f(bold=True, color=NAVY), align="right", border=dbl)
put(d, "A18", "Memo: interest coverage (EBITDA/int.)", font=f(italic=True, color="595959"))
for col in dcols:
    put(d, f"{col}18", f"=IFERROR({col}5/-{col}9,\"\")", NF_MULT, f(italic=True, color="595959"), align="right")
put(d, "A19", "Memo: net debt / Adj. EBITDA", font=f(italic=True, color="595959"))
for col in dcols:
    put(d, f"{col}19", f"=IFERROR({col}17/{col}5,\"\")", NF_MULT, f(italic=True, color="595959"), align="right")
put(d, "A21", "Base-case FCF is positive every year, so the $50mm revolver stays undrawn (liquidity backstop only). "
    "75% of excess FCF sweeps to the term loan; the remainder builds cash, so net debt falls faster than gross debt.",
    font=f(italic=True, color="595959", size=9)); d.merge_cells("A21:F23")
d["A21"].alignment = Alignment(wrap_text=True, vertical="top")

# =====================================================================
# 6. RETURNS
# =====================================================================
rr = wb.create_sheet("Returns")
rr.sheet_view.showGridLines = False
rr.column_dimensions["A"].width = 38; rr.column_dimensions["B"].width = 13
rr.column_dimensions["C"].width = 4
hdr(rr, "A1", "  RETURNS — EXIT, MOIC & IRR", span="A1:B1", size=13)
section(rr, 3, "ENTRY (12/31/2026)", lastcol="B")
entry = [
    ("Sponsor equity invested ($mm)", f"=Transaction!B{SPONSOR_ROW}", NF_USD),
    ("Rollover equity ($mm)", f"=Transaction!B{ROLLOVER_ROW}", NF_USD),
    ("Total entry equity ($mm)", f"=B4+B5", NF_USD),
    ("Entry net debt ($mm)", "=Assumptions!B24-Assumptions!B31", NF_USD),
    ("Entry Enterprise Value ($mm)", "=Assumptions!B18", NF_USD),
]
r = 4
for lbl, formula, nf in entry:
    put(rr, f"A{r}", lbl); put(rr, f"B{r}", formula, nf,
        f(bold=("Total" in lbl), color=GREEN if "=Transaction" in formula or "=Assumptions" in formula else BLACK),
        align="right", border=box); r += 1
section(rr, 10, "EXIT (12/31/2031)", lastcol="B")
exit_rows = [
    ("Exit-year Adj. EBITDA ($mm)", "='Operating Model'!J6", NF_USD),
    ("Exit EV / EBITDA multiple", "=Assumptions!B54", NF_MULT),
    ("Exit Enterprise Value ($mm)", "=B11*B12", NF_USD),
    ("Less: net debt at exit ($mm)", "='Debt Schedule'!F17", NF_USD),
    ("Exit equity value ($mm)", "=B13-B14", NF_USD),
    ("Memo: exit EV / exit revenue", "=B13/'Operating Model'!J4", NF_MULT),
]
r = 11
for lbl, formula, nf in exit_rows:
    grn = ("Operating Model" in formula) or ("Debt Schedule" in formula) or ("Assumptions" in formula)
    put(rr, f"A{r}", lbl); put(rr, f"B{r}", formula, nf,
        f(bold=("equity value" in lbl or "Enterprise" in lbl), color=GREEN if grn and "B1" not in formula.replace("B11","").replace("B12","").replace("B13","").replace("B14","") else (GREEN if grn else BLACK)),
        align="right", border=box); r += 1

section(rr, 19, "SPONSOR RETURNS", lastcol="B")
put(rr, "A20", "Sponsor exit proceeds ($mm)", font=f())
put(rr, "B20", "=B15*(B4/B6)", NF_USD, f(), align="right", border=box)
put(rr, "A21", "Sponsor MOIC", font=f(bold=True))
put(rr, "B21", "=B20/B4", NF_MULT, f(bold=True, color=NAVY, size=12), align="right", border=box)
put(rr, "A22", "Sponsor IRR (5-yr, no interim dividends)", font=f(bold=True))
put(rr, "B22", "=IFERROR((B20/B4)^(1/Assumptions!B51)-1,\"\")", NF_PCT, f(bold=True, color=NAVY, size=12), align="right", border=box)
put(rr, "A24", "Value-creation bridge ($mm):", font=f(bold=True, color=NAVY))
bridge = [
    ("EBITDA growth (entry mult.)", "=(‘Operating Model’!J6-Assumptions!B35)*Assumptions!B56"),
    ("Multiple change", "=(‘Operating Model’!J6)*(Assumptions!B54-Assumptions!B56)"),
    ("Debt paydown / FCF", "=(Assumptions!B24-Assumptions!B31)-'Debt Schedule'!F17"),
]
r = 25
# use straight quotes
bridge = [
    ("EBITDA growth × entry multiple", "=('Operating Model'!J6-Assumptions!B35)*Assumptions!B56"),
    ("Multiple change × exit EBITDA", "='Operating Model'!J6*(Assumptions!B54-Assumptions!B56)"),
    ("Net-debt paydown (de-levering)", "=(Assumptions!B24-Assumptions!B31)-'Debt Schedule'!F17"),
]
for lbl, formula in bridge:
    put(rr, f"A{r}", "   "+lbl, font=f(italic=True, color="595959"))
    put(rr, f"B{r}", formula, NF_USD, f(color=BLACK), align="right", border=box); r += 1
put(rr, f"A{r}", "   = Equity value created", font=f(bold=True, italic=True))
put(rr, f"B{r}", f"=SUM(B25:B{r-1})", NF_USD, f(bold=True), align="right", border=topline)

# ---- Sensitivity tables ----
# Engine (non-circular): entry debt held at BASE $; operating case & exit net debt fixed.
# IRR(prem,mult) = ((mult*exitEBITDA - netDebtExit)/(equityPurch(prem)+finfees+txnFees(prem)-newDebt-excessCash))^(1/hold)-1
srow = 33
put(rr, f"A{srow-1}", "SENSITIVITIES — entry debt held at base $mm; operating case fixed",
    font=f(bold=True, color=WHITE)); rr[f"A{srow-1}"].fill = PatternFill("solid", fgColor=NAVY)
rr.merge_cells(f"A{srow-1}:J{srow-1}")
# engine reference cells
eng = {
    "price":"Assumptions!$B$8","shares":"Assumptions!$B$9","netcash":"(Assumptions!$B$11-Assumptions!$B$10)",
    "txnpct":"Assumptions!$B$28","finfees":"(Assumptions!$B$29*Assumptions!$B$24)","newdebt":"Assumptions!$B$24",
    "excess":"Assumptions!$B$26","roll":"Assumptions!$B$27","exitEBITDA":"'Operating Model'!$J$6",
    "netdebtexit":"'Debt Schedule'!$F$17","hold":"Assumptions!$B$51",
}
# Two-way IRR table: rows = premium, cols = exit multiple
prem_vals = [0.20,0.25,0.30,0.35,0.40]
mult_vals = [12.0,14.0,16.0,18.0,20.0]
def irr_formula(prem_cell, mult_cell):
    equityP = f"{eng['price']}*(1+{prem_cell})*{eng['shares']}"
    tev = f"({equityP}-{eng['netcash']})"
    txn = f"{eng['txnpct']}*{tev}"
    uses = f"({equityP}+{eng['finfees']}+{txn})"
    roll = f"{eng['roll']}*({equityP})"
    totalEq = f"({uses}-{eng['newdebt']}-{eng['excess']})"
    exitEq = f"({mult_cell}*{eng['exitEBITDA']}-{eng['netdebtexit']})"
    return f"=IFERROR(({exitEq}/{totalEq})^(1/{eng['hold']})-1,\"\")"
def moic_formula(prem_cell, mult_cell):
    equityP = f"{eng['price']}*(1+{prem_cell})*{eng['shares']}"
    tev = f"({equityP}-{eng['netcash']})"
    txn = f"{eng['txnpct']}*{tev}"
    uses = f"({equityP}+{eng['finfees']}+{txn})"
    totalEq = f"({uses}-{eng['newdebt']}-{eng['excess']})"
    exitEq = f"({mult_cell}*{eng['exitEBITDA']}-{eng['netdebtexit']})"
    return f"=IFERROR({exitEq}/{totalEq},\"\")"

def build_table(title, top_row, valuefn, corner):
    put(rr, f"A{top_row}", title, font=f(bold=True, color=NAVY))
    put(rr, f"A{top_row+1}", corner, font=f(italic=True, size=8, color="595959"))
    put(rr, f"B{top_row+1}", "Exit EV / EBITDA →", font=f(bold=True, size=8)); rr.merge_cells(f"B{top_row+1}:F{top_row+1}")
    # header multiples
    for j, m in enumerate(mult_vals):
        cc = rr.cell(row=top_row+2, column=2+j, value=m)
        cc.number_format = NF_MULT; cc.font = f(bold=True, color=BLUE); cc.alignment = Alignment("center"); cc.border = box
        cc.fill = PatternFill("solid", fgColor=LBLUE)
    put(rr, f"A{top_row+2}", "Premium ↓", font=f(bold=True, size=8), align="right")
    for i, p in enumerate(prem_vals):
        rc = rr.cell(row=top_row+3+i, column=1, value=p)
        rc.number_format = NF_PCT; rc.font = f(bold=True, color=BLUE); rc.alignment = Alignment("right"); rc.border = box
        rc.fill = PatternFill("solid", fgColor=LBLUE)
        for j, m in enumerate(mult_vals):
            prem_cell = f"$A{top_row+3+i}"
            mult_cell = f"{chr(66+j)}${top_row+2}"
            cell = rr.cell(row=top_row+3+i, column=2+j)
            cell.value = valuefn(prem_cell, mult_cell)
            cell.number_format = NF_PCT if "IRR" in title else NF_MULT
            cell.font = f(); cell.alignment = Alignment("right"); cell.border = box
    return top_row+3+len(prem_vals)

nxt = build_table("Table A — Sponsor IRR", srow, irr_formula, "IRR")
nxt = build_table("Table B — Sponsor MOIC", nxt+2, moic_formula, "MOIC")
put(rr, f"A{nxt+2}", "Blue cells are the flexed axes. Base-case column/row = 30% premium, 16.0x exit "
    "(reads across to the live model outputs above).", font=f(italic=True, color="595959", size=9))
rr.merge_cells(f"A{nxt+2}:J{nxt+3}")
rr[f"A{nxt+2}"].alignment = Alignment(wrap_text=True, vertical="top")

# =====================================================================
# 7. PRECEDENTS & SOURCES
# =====================================================================
p = wb.create_sheet("Precedents")
p.sheet_view.showGridLines = False
p.column_dimensions["A"].width = 26
for col in "BCDEF": p.column_dimensions[col].width = 16
p.column_dimensions["G"].width = 40
hdr(p, "A1", "  PRECEDENT TAKE-PRIVATES & CAPITAL-STRUCTURE REFERENCES", span="A1:G1", size=12)
put(p, "A2", "Used to frame the base-case ~35% debt / ~65% equity split and entry/exit multiples for a high-growth, thin-EBITDA SaaS asset.",
    font=f(italic=True, color="595959"))
cols_h = ["Deal / Company","Sponsor(s)","Year","EV ($bn)","Structure / leverage","EV/Rev (approx)","Note"]
for i, h in enumerate(cols_h):
    c = p.cell(row=4, column=1+i, value=h)
    c.font = f(bold=True, color=WHITE, size=9); c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment("center", "center", wrap_text=True); c.border = box
precedents = [
    ["Dayforce","Thoma Bravo","2025","12.3","Large take-private","~5–6x","HCM SaaS; sponsor + private credit"],
    ["Smartsheet","Vista / Blackstone","2024","8.4","PE + private credit","~7x","Collaboration SaaS; ARR-based debt"],
    ["Avalara","Vista Equity","2022","8.4","~$2.5bn private credit (~30% debt)","~8x","Tax-compliance SaaS; Blue Owl-led credit"],
    ["Olo","Thoma Bravo","2025","2.0","Take-private","~5x","Restaurant SaaS"],
    ["Verint Systems","Thoma Bravo","2025","2.0","Take-private","~3x","CX / analytics"],
    ["Anaplan","Thoma Bravo","2022","10.7","LBO","~13x (high-growth)","Planning SaaS; premium multiple"],
]
r = 5
for rowvals in precedents:
    for i, v in enumerate(rowvals):
        c = p.cell(row=r, column=1+i, value=v)
        c.font = f(size=9); c.border = box
        if i in (2,3,5): c.alignment = Alignment("center")
    r += 1
put(p, f"A{r+1}", "Takeaways for structuring ALKT", font=f(bold=True, color=NAVY))
takeaways = [
    "High-growth SaaS with thin EBITDA is levered on recurring revenue / ARR, not EBITDA turns — headline net-debt/EBITDA looks high at entry but de-levers fast as margin scales.",
    "Debt typically funds ~30–45% of purchase price (Avalara ~30%); base case uses 35% of EV, a toggle.",
    "Take-private premiums cluster ~25–35% to unaffected price; base uses 30%.",
    "Entry EV/revenue ~5x for a ~19% grower at Rule-of-40 ≈ 37; exit multiple compresses vs. entry as growth matures.",
]
r += 2
for tk in takeaways:
    put(p, f"A{r}", "•  "+tk, font=f(size=9)); p.merge_cells(f"A{r}:G{r}")
    p[f"A{r}"].alignment = Alignment(wrap_text=True, vertical="top"); p.row_dimensions[r].height = 28
    r += 1

r += 1
put(p, f"A{r}", "DATA SOURCES", font=f(bold=True, color=WHITE)); p[f"A{r}"].fill = PatternFill("solid", fgColor=NAVY)
p.merge_cells(f"A{r}:G{r}")
r += 1
sources = [
    "Alkami Q4/FY2025 results (Feb 25, 2026): FY25 revenue $443.6mm (+32.9%), Adj. EBITDA $59.1mm, non-GAAP GM 64.1%, OCF $42.9mm, FCF $34.2mm, cash+securities $99.1mm — investors.alkami.com / SEC 8-K.",
    "Alkami Q2 2026 results & call (Aug 7, 2026): Q2 revenue $129.84mm, Adj. EBITDA $19.4mm; FY2026 guidance revenue $528–531mm, Adj. EBITDA $96–98mm; 313 clients, 23.6mm users — fool.com transcript / SEC 8-K.",
    "Alkami Q1 2026 10-Q: weighted-avg diluted shares ≈106.4mm; $100mm buyback authorization — SEC EDGAR.",
    "FY2024 results: revenue $333.8mm (+26%), Adj. EBITDA $26.9mm; FY2023 Adj. EBITDA $(1.6)mm — investors.alkami.com.",
    "Spot price ~$19.85 and market cap ~$2.1bn as of Aug 7, 2026 — public quote (stockanalysis / CNN).",
    "Consensus FY2026 revenue ~$529.7mm — TipRanks/TheFly.",
    "Precedent take-privates & SaaS leverage/multiples — SaaStr, PitchGrade, Aventis Advisors, deal press (2022–2026).",
]
for s in sources:
    put(p, f"A{r}", "·  "+s, font=f(size=8, color="595959")); p.merge_cells(f"A{r}:G{r}")
    p[f"A{r}"].alignment = Alignment(wrap_text=True, vertical="top"); p.row_dimensions[r].height = 26
    r += 1

# freeze panes for model tabs
for ws, cell in [(om,"B4"),(d,"B4"),(a,"B5")]:
    ws.freeze_panes = cell

wb.save("/home/user/Mind-Map/models/Alkami-ALKT-LBO.xlsx")
print("Workbook written. SPONSOR_ROW=%d ROLLOVER_ROW=%d" % (SPONSOR_ROW, ROLLOVER_ROW))
