"""Builds bol_calculator.xlsx: margin per product and the €500 budget split.
All example inputs are ESTIMATES (marked yellow) until replaced by real supplier quotes and bol data."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

YELLOW = PatternFill("solid", fgColor="FFF2CC")
BOLD = Font(bold=True)

# name, price incl VAT, purchase €/unit, kg/unit, duty %, commission %, fixed comm €, LVB fee €
PRODUCTS = [
    ("Meubelviltjes set (zelfklevend, 100+ st.)", 12.95, 1.10, 0.12, 0.04, 0.10, 0.60, 2.95),
    ("Kabelclips / kabelorganizer set", 11.95, 0.90, 0.08, 0.04, 0.10, 0.60, 2.95),
    ("Waszakken wasmachine (set van 5)", 12.95, 1.20, 0.20, 0.08, 0.10, 0.60, 2.95),
    ("Ladeverdeler-bakjes set", 16.95, 2.20, 0.45, 0.04, 0.10, 0.60, 3.50),
    ("Elastische veters (no-tie, 2 paar)", 9.95, 0.70, 0.05, 0.08, 0.12, 0.60, 2.95),
    ("Poepzakjeshouder + 300 zakjes", 13.95, 1.60, 0.35, 0.065, 0.10, 0.60, 3.20),
    ("Weerstandsbanden set (5 st.)", 17.95, 2.00, 0.30, 0.04, 0.10, 0.60, 3.20),
    ("Deurbuffers / deurstoppers (6 st.)", 11.95, 0.90, 0.10, 0.04, 0.10, 0.60, 2.95),
]

wb = Workbook()
wb.remove(wb.active)


def product_sheet(title, products, vat, freight, note):
    ws = wb.create_sheet(title)
    hdr = ["Product", "Verkoopprijs incl. btw", "Inkoop per stuk", "Gewicht kg/stuk", "Vracht €/kg",
           "Invoerrecht %", "Commissie %", "Vaste commissie €", "Fulfilment-fee €", "Advertenties % van prijs",
           "Retour %", "Prijs excl. btw", "Kostprijs geland", "Commissie €", "Advertentie €",
           "Retourverlies €", "NETTO per stuk", "Marge % (excl. btw)", "Stuks/mnd voor €3.000",
           "Stuks in batch van €300", "Winst als batch op is"]
    ws.append(hdr)
    for c in ws[1]:
        c.font = BOLD
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for i, (n, p, buy, kg, duty, cp, cf, ful) in enumerate(products, start=2):
        ws.append([n, p, buy, kg, freight, duty, cp, cf, ful, 0.12, 0.04,
                   f"=B{i}/{1+vat}",
                   f"=C{i}*(1+F{i})+D{i}*E{i}",
                   f"=B{i}*G{i}+H{i}",
                   f"=B{i}*J{i}",
                   f"=K{i}*(M{i}+I{i})",
                   f"=L{i}-M{i}-N{i}-I{i}-O{i}-P{i}",
                   f"=IF(L{i}>0,Q{i}/L{i},0)",
                   f"=IF(Q{i}>0,ROUNDUP(3000/Q{i},0),\"verlies\")",
                   f"=ROUNDDOWN(300/M{i},0)",
                   f"=T{i}*Q{i}"])
        for col in range(2, 12):
            ws.cell(i, col).fill = YELLOW
    last = len(products) + 1
    for row in ws.iter_rows(min_row=2, max_row=last):
        for c in row[1:]:
            c.number_format = '€ #,##0.00'
        for idx in (5, 6, 9, 10, 17):
            row[idx].number_format = '0.0%'
        row[3].number_format = '0.00'
        row[18].number_format = '0'
        row[19].number_format = '0'
    ws.column_dimensions["A"].width = 40
    for col in range(2, len(hdr) + 1):
        ws.column_dimensions[get_column_letter(col)].width = 13
    ws.row_dimensions[1].height = 60
    ws.freeze_panes = "B2"
    ws.cell(last + 2, 1, "Geel = invoer/schatting. Vervang door echte offerte, echte marktprijzen (Cowork) en de tarieven in je verkopersaccount.").font = Font(italic=True)
    ws.cell(last + 3, 1, note).font = Font(italic=True)


product_sheet("bol (fase 1)", PRODUCTS, 0.21, 7.0,
              "bol: commissie % over prijs incl. btw + vast bedrag; fulfilment = LVB (schatting). Import-btw niet meegerekend (aftrekbaar).")
# Amazon.de: 19% VAT, ~15% referral (most home categories), FBA small parcel ~€3.30 (DE, Amalytix 2026), +€39/mnd Professional niet per stuk
AMAZON = [(n, p, buy, kg, duty, 0.15, 0.0, 3.30) for (n, p, buy, kg, duty, *_rest) in PRODUCTS]
product_sheet("Amazon.de (fase 2)", AMAZON, 0.19, 7.0,
              "Amazon.de: ~15% referral, FBA kleine zending ~€3,30 (schatting 2026). Plus €39/mnd Professional-abonnement en een Duits btw-nummer (~€229+), niet per stuk meegerekend.")

b = wb.create_sheet("Budget €500")
rows = [
    ("Post", "Bedrag", "Toelichting"),
    ("KvK", 0, "€0 als je al ingeschreven bent (btw-id als zzp ⇒ meestal wel). Anders €85,15."),
    ("EAN-code (GS1, 1 code)", 55, "Schatting; eenmalig pakket 1–5 codes. Geen goedkope wederverkopers gebruiken."),
    ("Samples (2–3 leveranciers)", 60, "Inclusief verzending; vóór de grote order."),
    ("Eerste batch incl. vracht en invoerrecht", 300, "Bijv. 150–250 stuks van een product van ~€1–1,50."),
    ("Bol-advertenties eerste 6 weken", 70, "Sponsored Products; stoppen als ACoS > marge."),
    ("Buffer (inklaring, verpakking, labels)", 15, "Douane-afhandeling, LVB-labels."),
]
for r in rows:
    b.append(r)
b.append(("Totaal", "=SUM(B2:B7)", ""))
for c in b[1]:
    c.font = BOLD
b["A8"].font = BOLD
for r in range(2, 9):
    b.cell(r, 2).number_format = '€ #,##0'
b.column_dimensions["A"].width = 42
b.column_dimensions["B"].width = 10
b.column_dimensions["C"].width = 80

wb.save("bol_calculator.xlsx")
print("ok")
