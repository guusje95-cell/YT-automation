"""Recalculate the cashflow demo in LibreOffice and compare with an independent Python simulation."""
import sys
from openpyxl import load_workbook
from test_workbook import recalc  # noqa (reuses LibreOffice recalculation)
from pathlib import Path
HERE = Path(__file__).parent
fails = []
def check(c, m):
    print(("PASS " if c else "FAIL ") + m)
    if not c: fails.append(m)

for nm in ("Boekfris-Cashflowplanner-VOORBEELD.xlsx", "Boekfris-Cashflowplanner.xlsx"):
    v = load_workbook(recalc(HERE / "dist" / nm), data_only=True)
    errs = [f"{ws.title}!{c.coordinate}" for ws in v.worksheets for row in ws.iter_rows() for c in row
            if isinstance(c.value, str) and c.value.startswith(("#", "Err:"))]
    check(not errs, f"{nm}: no formula errors {errs[:5]}")
# independent simulation of the demo
saldo, delay, deb, btwschuld, d21, k21 = 6000, 1, 3500, 1800, 1.0, 0.6
rev = [5200, 6100, 6800, 4300, 7000, 6500, 2500, 3000, 7200, 7400, 6800, 5900]
cost = [500] * 12; inv = [0] * 12; inv[2] = 1650
owed, ends, first = [], [], True
for i in range(12):
    cal = i + 1  # start Jan
    rec = (rev[i - delay] if i - delay >= 0 else 0) * (1 + 0.21 * d21) + (deb if i == 0 else 0)
    out = (cost[i] + inv[i]) * (1 + 0.21 * k21)
    pay = 0
    if (cal - 1) % 3 == 0:
        pay = max(0, sum(owed[max(0, i - 3):i])) + (btwschuld if first else 0); first = False
    owed.append(rev[i] * 0.21 * d21 - (cost[i] + inv[i]) * 0.21 * k21)
    saldo = saldo + rec - out - pay - 3000 - 600
    ends.append(saldo)
p = load_workbook(recalc(HERE / "dist" / "Boekfris-Cashflowplanner-VOORBEELD.xlsx"), data_only=True)["Planning"]
got = [p.cell(row=20, column=3 + i).value for i in range(12)]
check(all(abs(a - b) < 0.01 for a, b in zip(got, ends)), f"end balances match simulation: {[round(x) for x in got]}")
check(abs(p["C24"].value - min(ends)) < 0.01, f"lowest balance {p['C24'].value:.0f}")
print("ALL PASS" if not fails else f"{len(fails)} FAIL"); sys.exit(1 if fails else 0)
