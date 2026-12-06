"""English edition: no formula errors, no Dutch sheet names, same numbers as the Dutch demo."""
import sys
from pathlib import Path
from openpyxl import load_workbook
from test_workbook import recalc
HERE = Path(__file__).parent
fails = []
def check(c, m):
    print(("PASS " if c else "FAIL ") + m)
    if not c: fails.append(m)
en = load_workbook(recalc(HERE / "dist" / "Boekfris-Dutch-Freelancer-Admin-2027-EN-EXAMPLE.xlsx"), data_only=True)
nl = load_workbook(recalc(HERE / "dist" / "Boekfris-Zzp-Administratie-2027-VOORBEELD.xlsx"), data_only=True)
errs = [f"{ws.title}!{c.coordinate}={c.value}" for ws in en.worksheets for row in ws.iter_rows() for c in row
        if isinstance(c.value, str) and c.value.startswith(("#VALUE", "#REF", "#NAME", "#DIV", "#N/A", "Err:"))]
check(not errs, f"no formula errors {errs[:5]}")
check(en.sheetnames[:4] == ["Start", "Dashboard", "Settings", "Invoices"], f"sheet names {en.sheetnames}")
for r in range(3, 14):
    a, b = en["Dashboard"][f"B{r}"].value, nl["Dashboard"][f"B{r}"].value
    same = (abs(a - b) < 0.01) if isinstance(a, (int, float)) and isinstance(b, (int, float)) else True
    check(same, f"dashboard row {r}: {en['Dashboard'][f'A{r}'].value} {a} == {b}")
check(en["Invoice"]["G35"].value == nl["Factuur"]["G35"].value, f"invoice total {en['Invoice']['G35'].value}")
check(abs(en["Tax reserve"]["B26"].value - nl["Belasting reserveren"]["B26"].value) < 0.01, f"tax reserve {en['Tax reserve']['B26'].value:.2f}")
check(en["Reminder"]["B18"].value.startswith("Dear "), "reminder letter in English: " + en["Reminder"]["B18"].value[:70].replace("\n", " "))
check(en["Invoices"]["N2"].value in ("Paid", "Open", "Overdue"), f"status literal translated: {en['Invoices']['N2'].value}")
check(en["VAT return"]["B5"].value == nl["Btw-aangifte"]["B5"].value, "VAT box 1a equal")
print("ALL PASS" if not fails else f"{len(fails)} FAIL"); sys.exit(1 if fails else 0)
