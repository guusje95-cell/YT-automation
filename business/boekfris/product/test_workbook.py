"""Recalculate the demo workbooks in LibreOffice and verify results.

    python test_workbook.py
Checks: no formula errors anywhere; totals match an independent Python
computation of the demo data; tax reserve matches tax_reference.py.
"""
import subprocess, sys, tempfile, shutil
from pathlib import Path
from openpyxl import load_workbook
sys.path.insert(0, str(Path(__file__).parent))
from tax_reference import reserve, PARAMS

HERE = Path(__file__).parent
ERRS = ("#VALUE!", "#REF!", "#NAME?", "#DIV/0!", "#N/A", "Err:", "#NUM!")
fails = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

def recalc(src):
    out = Path(tempfile.mkdtemp())
    subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir", str(out), str(src)],
                   check=True, capture_output=True, timeout=240)
    return out / src.name

for name in ["Boekfris-Zzp-Administratie-2027-VOORBEELD.xlsx", "Boekfris-Zzp-Administratie-Lite-VOORBEELD.xlsx",
             "Boekfris-Zzp-Administratie-2027.xlsx"]:
    print("==", name)
    calc = recalc(HERE / "dist" / name)
    v = load_workbook(calc, data_only=True)
    raw = load_workbook(HERE / "dist" / name, data_only=False)
    errs = []
    for ws in v.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith(ERRS):
                    errs.append(f"{ws.title}!{c.coordinate}={c.value}")
    check(not errs, f"no formula errors ({len(errs)}) {errs[:5]}")
    if "VOORBEELD" not in name:
        continue
    f = raw["Facturen"]
    excl = sum((f[f"F{r}"].value or 0) * (f[f"G{r}"].value or 0) for r in range(2, 1002) if f[f"A{r}"].value)
    d = v["Dashboard"]
    check(abs(d["B3"].value - excl) < 0.01, f"dashboard omzet {d['B3'].value:.2f} == {excl:.2f}")
    fv = v["Factuur"]
    inv = [(f[f"F{r}"].value * f[f"G{r}"].value) for r in range(2, 1002) if f[f"A{r}"].value == "2027-001"]
    check(abs(fv["G33"].value - sum(inv)) < 0.01 and fv["B17"].value not in ("", None), f"invoice 2027-001 subtotal {fv['G33'].value}")
    check(str(d["B8"].value).startswith("2027-"), f"next invoice suggestion {d['B8'].value}")
    if "Lite" in name:
        continue
    b = v["Belasting reserveren"]
    winst = b["B9"].value
    ok_uren = b["B12"].value == "Ja"
    ref = reserve(winst, "2027", urencriterium=ok_uren, starter=False)
    check(abs(b["B23"].value - ref["totaal"]) < 0.5, f"tax reserve sheet {b['B23'].value:.2f} == reference {ref['totaal']:.2f} (winst {winst:.0f}, uren ok {ok_uren})")
    # VAT: 1a btw Q1 = 21% of Q1 hoog omzet
    bt = v["Btw-aangifte"]
    q1h = sum(f[f"F{r}"].value * f[f"G{r}"].value for r in range(2, 1002)
              if f[f"I{r}"].value == "Hoog 21%" and f[f"B{r}"].value and f[f"B{r}"].value.month <= 3)
    check(abs(bt["B5"].value - q1h) < 0.01 and abs(bt["C5"].value - round(q1h * 0.21, 2)) < 0.05, f"btw 1a Q1 {bt['B5'].value} / {bt['C5'].value}")
    check(bt["C14"].value.day == 30 and bt["C14"].value.month == 4 if hasattr(bt["C14"].value, "day") else False, f"Q1 deadline {bt['C14'].value}")
    k = raw["Kosten"]
    print("     dashboard:", [(d[f"A{r}"].value, d[f"B{r}"].value) for r in range(3, 14)])
# independent tax-reference spot checks against hand calculation (2027, winst 45000)
r = reserve(45000, "2027")
check(abs(r["belastbaar"] - (45000 - 900) * 0.873) < 0.01, "reference: belastbare winst = (45000-900)*0.873")
print("\n", "ALL PASS" if not fails else f"{len(fails)} FAIL")
sys.exit(1 if fails else 0)
