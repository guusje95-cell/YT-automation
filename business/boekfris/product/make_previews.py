"""Render real screenshots of the demo workbook (LibreOffice -> PDF -> PNG) for the sales page."""
import subprocess, tempfile, shutil
from pathlib import Path
from openpyxl import load_workbook
HERE = Path(__file__).parent
OUT = HERE.parent / "site" / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)
tmp = Path(tempfile.mkdtemp())
from PIL import Image, ImageChops


def crop(path):
    im = Image.open(path).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    im.crop((max(0, bb[0] - 20), max(0, bb[1] - 20), min(im.width, bb[2] + 20), min(im.height, bb[3] + 20))).save(path, optimize=True)


def render(src, areas, slug, out, tag, dpi=110):
    """Print the given areas of a demo workbook to PNG, one file per sheet (slug[sheet].png in out)."""
    out.mkdir(parents=True, exist_ok=True)
    wb = load_workbook(src)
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
    wb.active = wb.worksheets.index(wb[next(n for n in wb.sheetnames if n in areas)])
    p = tmp / f"{tag}.xlsx"
    wb.save(p)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(p)], check=True, capture_output=True, timeout=300)
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), str(tmp / f"{tag}.pdf"), str(tmp / f"{tag}-pg")], check=True)
    pages = sorted(tmp.glob(f"{tag}-pg*.png"))
    order = [n for n in wb.sheetnames if n in areas]  # pages come out in sheet order
    assert len(pages) == len(order), (len(pages), order)
    for pg, sheet in zip(pages, order):
        shutil.move(pg, out / f"{slug[sheet]}.png")
        crop(out / f"{slug[sheet]}.png")
    print(tag, sorted(x.name for x in out.glob("*.png")))


areas = {"Dashboard": "A1:H33", "Factuur": "A1:G41", "Btw-aangifte": "A1:J20", "Belasting reserveren": "A1:C27",
         "Facturen": "A1:N18", "Uren": "A1:G18", "Investeringen": "A1:J6", "Herinnering": "B1:D33"}
SLUG = {"Dashboard": "dashboard", "Facturen": "facturen", "Factuur": "factuur", "Uren": "uren", "Investeringen": "investeringen",
        "Herinnering": "herinnering", "Btw-aangifte": "btw-aangifte", "Belasting reserveren": "belasting-reserveren"}
render(HERE / "dist" / "Boekfris-Zzp-Administratie-2027-VOORBEELD.xlsx", areas, SLUG, OUT, "nl")

# English edition: same areas under the translated sheet names
from translate_en import SHEETS
render(HERE / "dist" / "Boekfris-Dutch-Freelancer-Admin-2027-EN-EXAMPLE.xlsx", {SHEETS.get(k, k): v for k, v in areas.items()},
       {SHEETS.get(k, k): v for k, v in SLUG.items()}, OUT / "en", "en")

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
crop(OUT / "cashflow.png")
print("cashflow.png")

# IB-aangifte invulhulp 2026
render(HERE / "dist" / "Boekfris-IB-aangifte-invulhulp-2026-VOORBEELD.xlsx",
       {"Invoer": "A1:C30", "Aangifte": "A1:B44"}, {"Invoer": "ib-invoer", "Aangifte": "ib-aangifte"}, OUT, "ib", dpi=220)
