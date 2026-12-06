"""Render real screenshots of the demo workbook (LibreOffice -> PDF -> PNG) for the sales page."""
import subprocess, tempfile, shutil
from pathlib import Path
from openpyxl import load_workbook
HERE = Path(__file__).parent
OUT = HERE.parent / "site" / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)
tmp = Path(tempfile.mkdtemp())
src = HERE / "dist" / "Boekfris-Zzp-Administratie-2027-VOORBEELD.xlsx"
wb = load_workbook(src)
areas = {"Dashboard": "A1:H33", "Factuur": "A1:G41", "Btw-aangifte": "A1:J20", "Belasting reserveren": "A1:C27",
         "Facturen": "A1:N18", "Uren": "A1:G18"}
for ws in wb.worksheets:
    if ws.title in areas:
        ws.print_area = areas[ws.title]
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_options.gridLines = False
    else:
        ws.sheet_state = "hidden"
wb.active = wb.worksheets.index(wb["Dashboard"])
p = tmp / "preview.xlsx"
wb.save(p)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(p)], check=True, capture_output=True, timeout=300)
subprocess.run(["pdftoppm", "-png", "-r", "110", str(tmp / "preview.pdf"), str(tmp / "pg")], check=True)
pages = sorted(tmp.glob("pg*.png"))
print(len(pages), "pages")
for i, pg in enumerate(pages):
    shutil.copy(pg, OUT / f"preview-{i+1}.png")
print(sorted(x.name for x in OUT.iterdir()))
