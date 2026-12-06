"""Boekfris Cashflowplanner: 12-month liquidity forecast for zzp'ers (.xlsx).

    python build_cashflow.py           # empty  -> dist/Boekfris-Cashflowplanner.xlsx
    python build_cashflow.py --demo    # fictitious sample inputs

Shows month by month what lands in the bank account: invoices paid (incl. btw, optional payment delay),
costs, private withdrawals, the quarterly btw payment in the month after each quarter, monthly income-tax
instalments, and warns when the balance drops below the chosen buffer.
"""
import argparse
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

from build_workbook import (BOX, EUR0, GREEN, GREY_FILL, H1, H2, HDR_FILL, HDR_FONT, IN_FILL, MINT_FILL, SMALL, name)

HERE = Path(__file__).parent
COLS = [chr(ord("C") + i) for i in range(12)]  # C..N = month 1..12


def build(demo=False):
    wb = Workbook()
    st = wb.active
    st.title = "Start"
    st.sheet_view.showGridLines = False
    st.column_dimensions["B"].width = 100
    st["B2"] = "Boekfris Cashflowplanner — 12 maanden vooruit"
    st["B2"].font = H1
    for i, t in enumerate([
        "Weet vooruit of je de btw-aangifte, je voorlopige aanslag en je vaste lasten kunt betalen.",
        "",
        "1. Instellingen: startmaand, banksaldo, buffer en hoe snel klanten betalen.",
        "2. Planning: vul per maand je verwachte omzet, kosten en privé-opnames in (gele cellen).",
        "3. Lees af: eindsaldo per maand, de maanden onder je buffer (rood) en het laagste punt.",
        "",
        "Btw wordt automatisch betaald in de maand na elk kwartaal (jan/apr/jul/okt), zoals bij de kwartaalaangifte.",
        "Werkt in Excel, Google Spreadsheets, LibreOffice en Numbers. Geen macro's. Een planning, geen garantie.",
    ], start=4):
        st[f"B{i}"] = t
    st["B4"].font = H2

    s = wb.create_sheet("Instellingen")
    s.column_dimensions["A"].width = 46
    s.column_dimensions["B"].width = 16
    s.column_dimensions["C"].width = 60
    s["A1"] = "Instellingen"
    s["A1"].font = H1
    fields = [
        ("Startjaar", "cf_jaar", 2027, "0", ""),
        ("Startmaand (1-12)", "cf_maand", 1, "0", ""),
        ("Banksaldo aan het begin", "cf_saldo", 0, EUR0, "Zakelijke + privérekening die je hiervoor gebruikt"),
        ("Klanten betalen na (maanden)", "cf_vertraging", 1, "0", "0 = dezelfde maand, 1 = een maand later"),
        ("Nog te ontvangen facturen bij start (incl. btw)", "cf_debiteuren", 0, EUR0, "Komt binnen in maand 1"),
        ("Btw nog te betalen bij start", "cf_btwschuld", 0, EUR0, "Wordt betaald bij de eerste btw-betaling"),
        ("Deel van je omzet met 21% btw", "cf_btw_deel", 1, "0%", "Rest: 0% of verlegd"),
        ("Deel van je kosten met 21% btw", "cf_kost_btw", 0.6, "0%", "Btw die je terugkrijgt"),
        ("Buffer: aantal maanden vaste lasten + privé", "cf_buffer", 2, "0", ""),
    ]
    for i, (lab, nm, v, fmt, note) in enumerate(fields, start=3):
        s[f"A{i}"] = lab
        c = s[f"B{i}"]
        c.value, c.number_format, c.fill, c.border = v, fmt, IN_FILL, BOX
        s[f"C{i}"] = note
        s[f"C{i}"].font = SMALL
        name(wb, nm, f"Instellingen!$B${i}")
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="12")
    s.add_data_validation(dv)
    dv.add("B4")
    dv2 = DataValidation(type="list", formula1='"0,1,2"')
    s.add_data_validation(dv2)
    dv2.add("B6")

    p = wb.create_sheet("Planning", 1)
    p.sheet_view.showGridLines = False
    p.column_dimensions["A"].width = 3
    p.column_dimensions["B"].width = 40
    for c in COLS + ["O"]:
        p.column_dimensions[c].width = 11
    p["B1"] = "Cashflowplanning"
    p["B1"].font = H1
    p["B3"] = "Maand"
    p["O3"] = "Totaal"
    for i, c in enumerate(COLS):
        p[f"{c}3"] = f'=TEXT(DATE(cf_jaar,cf_maand+{i},1),"mm")&"-"&YEAR(DATE(cf_jaar,cf_maand+{i},1))'
        p[f"{c}4"] = f"=MONTH(DATE(cf_jaar,cf_maand+{i},1))"  # calendar month helper
    for c in COLS + ["B", "O"]:
        p[f"{c}3"].font, p[f"{c}3"].fill = HDR_FONT, HDR_FILL
    p["B4"] = "kalendermaand"
    p.row_dimensions[4].hidden = True
    inputs = [(6, "Verwachte omzet excl. btw"), (7, "Vaste kosten excl. btw"), (8, "Variabele kosten excl. btw"),
              (9, "Investeringen excl. btw"), (10, "Privé-opnames (je 'salaris')"), (11, "Voorlopige aanslag IB/Zvw per maand")]
    p["B5"] = "Invoer"
    p["B5"].font = H2
    for r, lab in inputs:
        p[f"B{r}"] = lab
        for c in COLS:
            p[f"{c}{r}"].fill, p[f"{c}{r}"].number_format = IN_FILL, EUR0
    p["B13"] = "Berekend"
    p["B13"].font = H2
    calc = {
        14: "Beginsaldo",
        15: "Ontvangsten van klanten (incl. btw)",
        16: "Kosten + investeringen (incl. btw)",
        17: "Btw-betaling (kwartaalaangifte)",
        18: "Privé-opnames",
        19: "Voorlopige aanslag",
        20: "Eindsaldo",
        21: "Buffer nodig",
        22: "Btw-schuld opgebouwd deze maand",
    }
    for r, lab in calc.items():
        p[f"B{r}"] = lab
    for i, c in enumerate(COLS):
        prev = COLS[i - 1] if i else None
        p[f"{c}14"] = "=cf_saldo" if i == 0 else f"={prev}20"
        if i == 0:
            p[f"{c}15"] = f"=IF(cf_vertraging=0,{c}6*(1+0.21*cf_btw_deel),0)+cf_debiteuren"
        else:
            src = [f"IF(cf_vertraging=0,{c}6,0)"]
            if i >= 1:
                src.append(f"IF(cf_vertraging=1,{COLS[i-1]}6,0)")
            if i >= 2:
                src.append(f"IF(cf_vertraging=2,{COLS[i-2]}6,0)")
            p[f"{c}15"] = f"=({'+'.join(src)})*(1+0.21*cf_btw_deel)"
        p[f"{c}16"] = f"=({c}7+{c}8+{c}9)*(1+0.21*cf_kost_btw)"
        p[f"{c}22"] = f"={c}6*0.21*cf_btw_deel-({c}7+{c}8+{c}9)*0.21*cf_kost_btw"
        prev3 = [COLS[j] for j in range(max(0, i - 3), i)]
        owed = "+".join(f"{x}22" for x in prev3) if prev3 else "0"
        first_payment = f"COUNTIF($C$4:{c}4,1)+COUNTIF($C$4:{c}4,4)+COUNTIF($C$4:{c}4,7)+COUNTIF($C$4:{c}4,10)=1"
        p[f"{c}17"] = f"=IF(MOD({c}4-1,3)=0,MAX(0,{owed})+IF({first_payment},cf_btwschuld,0),0)" if i else \
            f"=IF(MOD({c}4-1,3)=0,cf_btwschuld,0)"
        p[f"{c}18"] = f"={c}10"
        p[f"{c}19"] = f"={c}11"
        p[f"{c}20"] = f"={c}14+{c}15-{c}16-{c}17-{c}18-{c}19"
        p[f"{c}21"] = f"=cf_buffer*({c}7*(1+0.21*cf_kost_btw)+{c}10+{c}11)"
        for r in range(14, 23):
            p[f"{c}{r}"].number_format = EUR0
        p[f"{c}20"].font = Font(bold=True)
        p[f"{c}20"].fill = MINT_FILL
    for r in list(range(6, 12)) + [15, 16, 17, 18, 19]:
        p[f"O{r}"] = f"=SUM(C{r}:N{r})"
        p[f"O{r}"].number_format = EUR0
    p.row_dimensions[22].hidden = False
    p["B22"].font = SMALL
    p.conditional_formatting.add("C20:N20", CellIsRule(operator="lessThan", formula=["C21"], font=Font(color="B91C1C", bold=True)))
    p["B24"] = "Laagste eindsaldo"
    p["C24"] = "=MIN(C20:N20)"
    p["B25"] = "Maanden onder je buffer"
    p["C25"] = "=SUMPRODUCT((C20:N20<C21:N21)*1)"
    p["B26"] = "Saldo na 12 maanden"
    p["C26"] = "=N20"
    for c in ("C24", "C26"):
        p[c].number_format = EUR0
    for c in ("C24", "C25", "C26"):
        p[c].font = Font(bold=True, color=GREEN, size=12)
        p[c].fill = MINT_FILL
    ch = LineChart()
    ch.title = "Eindsaldo per maand"
    ch.height, ch.width = 7, 22
    ch.add_data(Reference(p, min_col=3, max_col=14, min_row=20), from_rows=True, titles_from_data=False)
    ch.add_data(Reference(p, min_col=3, max_col=14, min_row=21), from_rows=True, titles_from_data=False)
    ch.set_categories(Reference(p, min_col=3, max_col=14, min_row=3))
    ch.series[0].graphicalProperties.line.solidFill = GREEN
    ch.series[1].graphicalProperties.line.solidFill = "F59E0B"
    for ser in ch.series:
        ser.smooth = False
    ch.legend = None
    p.add_chart(ch, "B28")
    p.freeze_panes = "C4"
    if demo:
        s["B5"], s["B7"], s["B8"] = 6000, 3500, 1800
        rev = [5200, 6100, 6800, 4300, 7000, 6500, 2500, 3000, 7200, 7400, 6800, 5900]
        for i, c in enumerate(COLS):
            p[f"{c}6"], p[f"{c}7"], p[f"{c}8"], p[f"{c}10"], p[f"{c}11"] = rev[i], 350, 150, 3000, 600
        p["E9"] = 1650
    wb.calculation.fullCalcOnLoad = True
    out = HERE / "dist" / f"Boekfris-Cashflowplanner{'-VOORBEELD' if demo else ''}.xlsx"
    wb.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    for d in ((False, True) if a.all else (a.demo,)):
        print(build(d))
