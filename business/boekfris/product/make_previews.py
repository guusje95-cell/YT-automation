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
         "Facturen": "A1:N18", "Uren": "A1:G18", "Investeringen": "A1:J6", "Herinnering": "B1:D33"}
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
from PIL import Image, ImageChops
ORDER = [n for n in wb.sheetnames if n in areas]  # pages come out in sheet order
SLUG = {"Dashboard": "dashboard", "Facturen": "facturen", "Factuur": "factuur", "Uren": "uren", "Investeringen": "investeringen",
        "Herinnering": "herinnering", "Btw-aangifte": "btw-aangifte", "Belasting reserveren": "belasting-reserveren"}
assert len(pages) == len(ORDER), (len(pages), ORDER)
for pg, sheet in zip(pages, ORDER):
    im = Image.open(pg).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    im.crop((max(0, bb[0] - 20), max(0, bb[1] - 20), min(im.width, bb[2] + 20), min(im.height, bb[3] + 20))).save(OUT / f"{SLUG[sheet]}.png", optimize=True)
print(sorted(x.name for x in OUT.iterdir()))

# cashflow planner screenshot
wb2 = load_workbook(HERE / "dist" / "Boekfris-Cashflowplanner-VOORBEELD.xlsx")
for ws in wb2.worksheets:
    if ws.title == "Planning":
        ws.print_area = "B1:O44"
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = ws.page_setup.fitToHeight = 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    else:
        ws.sheet_state = "hidden"
wb2.active = wb2.worksheets.index(wb2["Planning"])
p2 = tmp / "cash.xlsx"
wb2.save(p2)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(p2)], check=True, capture_output=True, timeout=300)
subprocess.run(["pdftoppm", "-png", "-r", "110", "-singlefile", str(tmp / "cash.pdf"), str(OUT / "cashflow")], check=True)
from PIL import Image, ImageChops
im = Image.open(OUT / "cashflow.png").convert("RGB")
bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
im.crop((max(0, bb[0] - 20), max(0, bb[1] - 20), min(im.width, bb[2] + 20), min(im.height, bb[3] + 20))).save(OUT / "cashflow.png", optimize=True)
print("cashflow.png")
