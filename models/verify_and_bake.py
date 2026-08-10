#!/usr/bin/env python3
"""Verify the LBO workbook with the `formulas` engine (independent of LibreOffice),
print a sanity table, then bake computed values into the .xlsx as cached <v> results
so every viewer shows numbers. Formulas and formatting are preserved."""
import formulas, warnings, re, zipfile, shutil, os
from openpyxl import load_workbook
warnings.filterwarnings("ignore")

FN = "Alkami-ALKT-LBO.xlsx"

xl = formulas.ExcelModel().loads(FN).finish()
sol = xl.calculate()

def val(sheet_upper, coord):
    k = "'[%s]%s'!%s" % (FN, sheet_upper, coord)
    if k not in sol: return None
    v = sol[k].value
    try: return v[0, 0]
    except Exception: return v

# ---------- error scan ----------
errs = []
for k, v in sol.items():
    try:
        x = v.value
        try: x = x[0, 0]
        except Exception: pass
        s = str(x)
        if s.startswith("#") and s.endswith("!") or re.match(r"^#(REF|DIV|NAME|VALUE|N/A|NULL|NUM)", s):
            errs.append((k, s))
    except Exception: pass
print("=== ERROR SCAN ===  error cells:", len(errs))
for k, s in errs[:50]: print("   ", k, s)

# ---------- sanity table ----------
def num(x):
    try: return float(x)
    except Exception: return None
print("\n=== OPERATING MODEL ($mm) ===")
omcols = dict(zip(["FY23","FY24","FY25","FY26","FY27","FY28","FY29","FY30","FY31"], "BCDEFGHIJ"))
for lbl, r in [("Revenue",4),("  growth%",5),("Adj EBITDA",6),("  margin%",7)]:
    line = f"{lbl:12}"
    for y,c in omcols.items():
        v = num(val("OPERATING MODEL", f"{c}{r}"))
        line += f" {('' if v is None else (f'{v*100:5.1f}%' if 'growth' in lbl or 'margin' in lbl else f'{v:7.1f}')):>8}"
    print(line)

print("\n=== DEBT SCHEDULE ($mm) ===")
dcols = dict(zip(["FY27","FY28","FY29","FY30","FY31"], "BCDEF"))
for lbl, r in [("Begin TL",4),("Adj EBITDA",5),("Cash tax",6),("Capex",7),("dNWC",8),
               ("Interest",9),("CFADS",10),("Mand amort",11),("Sweep",12),("End TL",13),
               ("End cash",16),("Net debt",17),("Cov(x)",18),("ND/EBITDA",19)]:
    line = f"{lbl:11}"
    for y,c in dcols.items():
        v = num(val("DEBT SCHEDULE", f"{c}{r}"))
        line += f" {('' if v is None else f'{v:8.1f}'):>9}"
    print(line)

print("\n=== TRANSACTION / RETURNS ===")
for s,c,lbl in [("ASSUMPTIONS","B14","offer/share $"),("ASSUMPTIONS","B18","TEV"),
    ("ASSUMPTIONS","B24","new debt"),("ASSUMPTIONS","B55","EV/rev x"),("ASSUMPTIONS","B56","EV/EBITDA x"),
    ("TRANSACTION","B8","total uses"),("TRANSACTION","B14","sponsor equity"),("TRANSACTION","B15","total sources"),
    ("RETURNS","B6","total entry eq"),("RETURNS","B11","exit EBITDA"),("RETURNS","B13","exit EV"),
    ("RETURNS","B14","net debt exit"),("RETURNS","B15","exit equity"),
    ("RETURNS","B21","MOIC x"),("RETURNS","B22","IRR")]:
    v = num(val(s,c))
    print(f"  {s[:11]:11} {c:4} {lbl:16} = {v:,.3f}" if v is not None else f"  {s} {c} {lbl} = MISSING")

# balance check
tu = num(val("TRANSACTION","B8")); ts = num(val("TRANSACTION","B15"))
print(f"\n  Sources−Uses balance check: {ts-tu:+.4f}  (should be 0)")

# ---------- bake cached values into xlsx ----------
print("\n=== BAKING cached values ===")
wb = load_workbook(FN)  # formulas preserved
# map sheet title -> computed values dict {coord: value}
baked = 0
tmp = FN + ".tmp.xlsx"
shutil.copyfile(FN, tmp)

# Build {sheet_title: {coord: value}}
values_by_sheet = {}
for ws in wb.worksheets:
    up = ws.title.upper()
    d = {}
    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith("="):
                v = val(up, cell.coordinate)
                if v is not None:
                    d[cell.coordinate] = v
    values_by_sheet[ws.title] = d

# Rewrite worksheet XML injecting <v>
import xml.etree.ElementTree as ET
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

# map sheetX.xml -> title via workbook.xml + rels
zin = zipfile.ZipFile(FN, "r")
wbxml = zin.read("xl/workbook.xml").decode("utf-8")
relsxml = zin.read("xl/_rels/workbook.xml.rels").decode("utf-8")
rid_to_target = {}
for tag in re.findall(r'<Relationship\b[^>]*/?>', relsxml):
    idm = re.search(r'Id="([^"]+)"', tag); tm = re.search(r'Target="([^"]+)"', tag)
    if idm and tm: rid_to_target[idm.group(1)] = tm.group(1)
sheet_order = []
for tag in re.findall(r'<sheet\b[^>]*/?>', wbxml):
    nm = re.search(r'name="([^"]+)"', tag); rid = re.search(r'r:id="([^"]+)"', tag)
    if nm and rid: sheet_order.append((nm.group(1), rid.group(1)))
file_to_title = {}
for name, rid in sheet_order:
    tgt = rid_to_target.get(rid, "")
    fn = "xl/" + tgt if not tgt.startswith("/") else tgt.lstrip("/")
    file_to_title[fn] = name

def esc(s):
    return (s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"))

names = zin.namelist()
buf = {}
for nm in names:
    data = zin.read(nm)
    if nm in file_to_title:
        title = file_to_title[nm]
        vals = values_by_sheet.get(title, {})
        text = data.decode("utf-8")
        def repl(m):
            global baked
            cell_xml = m.group(0)
            if cell_xml.rstrip().endswith("/>"): return cell_xml  # self-closing empty cell
            rmatch = re.match(r'<c\b[^>]*?\br="([A-Z]+\d+)"', cell_xml)
            if not rmatch: return cell_xml
            coord = rmatch.group(1)
            if coord not in vals: return cell_xml
            if re.search(r'<v>\s*[^<\s]', cell_xml): return cell_xml  # already has a real value
            # strip empty placeholder <v/> / <v /> / <v></v> that openpyxl emits
            cell_xml = re.sub(r'<v\s*/>', '', cell_xml)
            cell_xml = re.sub(r'<v>\s*</v>', '', cell_xml)
            v = vals[coord]
            # numeric?
            if isinstance(v, bool):
                t_attr = ' t="b"'; vtxt = "1" if v else "0"
            elif isinstance(v, (int, float)):
                t_attr = ""; vtxt = repr(float(v))
            else:
                t_attr = ' t="str"'; vtxt = esc(str(v))
            # ensure cell tag has t attr set properly: replace existing t="..."? keep formula cells simple
            # insert <v> before </c>, add t_attr to opening <c ...> if str/bool
            open_tag = re.match(r'<c[^>]*>', cell_xml).group(0)
            rest = cell_xml[len(open_tag):]
            if t_attr:
                if ' t="' in open_tag:
                    open_tag2 = re.sub(r' t="[^"]*"', t_attr, open_tag)
                else:
                    open_tag2 = open_tag[:-1] + t_attr + ">"
            else:
                # numeric: strip any t attr
                open_tag2 = re.sub(r' t="[^"]*"', "", open_tag)
            new = open_tag2 + rest.replace("</c>", f"<v>{vtxt}</v></c>")
            baked += 1
            return new
        text = re.sub(r'<c\b[^>]*?(?:/>|>.*?</c>)', repl, text, flags=re.DOTALL)
        buf[nm] = text.encode("utf-8")
    else:
        buf[nm] = data
zin.close()

with zipfile.ZipFile(FN, "w", zipfile.ZIP_DEFLATED) as zout:
    for nm in names:
        zout.writestr(nm, buf[nm])
os.remove(tmp)
print("baked cached values into", baked, "cells")

# verify baking
wb2 = load_workbook(FN, data_only=True)
chk = [("Returns","B21"),("Returns","B22"),("Assumptions","B18"),("Operating Model","J6"),("Debt Schedule","F17")]
print("post-bake cached reads:")
for s,c in chk:
    print(f"   {s}!{c} =", wb2[s][c].value)
wb3 = load_workbook(FN)  # confirm formulas still present
print("formula still present Returns!B21 =", wb3["Returns"]["B21"].value)
