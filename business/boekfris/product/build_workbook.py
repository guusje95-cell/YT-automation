"""Build the Boekfris zzp-administratie workbook (.xlsx).

    python build_workbook.py                 # full edition, empty   -> dist/
    python build_workbook.py --demo          # full edition with fictitious sample data (for testing / screenshots)
    python build_workbook.py --lite          # free Lite edition (facturen + uren)

Formulas are restricted to functions that behave identically in Excel,
Google Sheets, LibreOffice and Numbers (SUMIFS, COUNTIFS, INDEX/MATCH,
IFERROR, SUMPRODUCT). No dynamic arrays, no macros.
"""
import argparse
import datetime as dt
import json
import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

HERE = Path(__file__).parent
PARAMS = json.loads((HERE / "params.json").read_text())
N = 1000  # data rows per register
LAST = N + 1

# ---------- brand styles ----------
INK = "1F2A37"
GREEN = "0F766E"     # Boekfris teal
MINT = "CCFBF1"
INPUT = "FFF9DB"     # light yellow = user input
GREY = "F3F4F6"
EUR = '€ #,##0.00;[Red]-€ #,##0.00'
EUR0 = '€ #,##0;[Red]-€ #,##0'
DATE = 'DD-MM-YYYY'
PCT = '0.0%'
H1 = Font(name="Calibri", size=18, bold=True, color=GREEN)
H2 = Font(name="Calibri", size=12, bold=True, color=INK)
HDR_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
HDR_FILL = PatternFill("solid", fgColor=GREEN)
IN_FILL = PatternFill("solid", fgColor=INPUT)
GREY_FILL = PatternFill("solid", fgColor=GREY)
MINT_FILL = PatternFill("solid", fgColor=MINT)
THIN = Side(style="thin", color="D1D5DB")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
SMALL = Font(size=9, italic=True, color="6B7280")

BTW_OPTIONS = ["Hoog 21%", "Laag 9%", "0% / niet in NL (1e)", "Verlegd NL (1e)", "EU-dienst B2B (3b)", "Geen btw (KOR)"]
BTW_RATES = [0.21, 0.09, 0, 0, 0, 0]
KOST_BTW = ["21%", "9%", "0% / geen"]
KOST_RATES = [0.21, 0.09, 0]
CATEGORIEEN = ["Software & abonnementen", "Hardware (<€450)", "Investering (≥€450)", "Telefoon & internet",
               "Kantoor & werkplek", "Reiskosten OV", "Auto (zakelijk)", "Opleiding & boeken",
               "Marketing & website", "Verzekeringen", "Bankkosten", "Advies & boekhouding",
               "Representatie", "Overig"]
SOORT_UREN = ["Declarabel", "Administratie", "Acquisitie", "Scholing", "Overig indirect"]
MAANDEN = ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]


def name(wb, nm, ref):
    wb.defined_names[nm] = DefinedName(nm, attr_text=ref)


def header(ws, row, labels, widths=None):
    for i, lab in enumerate(labels, start=1):
        c = ws.cell(row=row, column=i, value=lab)
        c.font, c.fill, c.border = HDR_FONT, HDR_FILL, BOX
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = 32
    if widths:
        for i, w in enumerate(widths, start=1):
            ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def style_range(ws, cols, first, last, fill=None, fmt=None):
    for col in cols:
        for r in range(first, last + 1):
            c = ws[f"{col}{r}"]
            if fill:
                c.fill = fill
            if fmt:
                c.number_format = fmt


# ---------------------------------------------------------------- sheets
def sheet_lijsten(wb):
    ws = wb.create_sheet("Lijsten")
    ws["A1"], ws["B1"] = "Btw-soort verkoop", "Tarief"
    for i, (o, r) in enumerate(zip(BTW_OPTIONS, BTW_RATES), start=2):
        ws[f"A{i}"], ws[f"B{i}"] = o, r
    ws["D1"], ws["E1"] = "Btw kosten", "Tarief"
    for i, (o, r) in enumerate(zip(KOST_BTW, KOST_RATES), start=2):
        ws[f"D{i}"], ws[f"E{i}"] = o, r
    ws["G1"] = "Categorie"
    for i, c in enumerate(CATEGORIEEN, start=2):
        ws[f"G{i}"] = c
    ws["I1"] = "Soort uren"
    for i, s in enumerate(SOORT_UREN, start=2):
        ws[f"I{i}"] = s
    ws["K1"] = "Ja/Nee"
    ws["K2"], ws["K3"] = "Ja", "Nee"
    name(wb, "lst_btw", f"Lijsten!$A$2:$A${len(BTW_OPTIONS)+1}")
    name(wb, "lst_btw_rate", f"Lijsten!$B$2:$B${len(BTW_OPTIONS)+1}")
    name(wb, "lst_kbtw", f"Lijsten!$D$2:$D${len(KOST_BTW)+1}")
    name(wb, "lst_kbtw_rate", f"Lijsten!$E$2:$E${len(KOST_BTW)+1}")
    name(wb, "lst_cat", f"Lijsten!$G$2:$G${len(CATEGORIEEN)+1}")
    name(wb, "lst_uren", f"Lijsten!$I$2:$I${len(SOORT_UREN)+1}")
    name(wb, "lst_jn", "Lijsten!$K$2:$K$3")
    ws.sheet_state = "hidden"


def sheet_start(wb, lite):
    ws = wb.active
    ws.title = "Start"
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 100
    ws["B2"] = "Boekfris — Zzp-administratie" + (" Lite" if lite else " 2027")
    ws["B2"].font = H1
    ws["B3"] = "Facturen, uren, kosten, kilometers, btw-aangifte en belastingreservering in één bestand. Geen abonnement."
    if lite:
        ws["B3"] = "Gratis Lite-editie: facturen maken en je uren (urencriterium 1.225) bijhouden."
    lines = [
        ("Zo begin je (5 minuten)", H2),
        ("1. Vul het tabblad Instellingen in: je bedrijfsgegevens, boekjaar en betaaltermijn.", None),
        ("2. Gele cellen zijn invoer. Witte/grijze cellen rekenen automatisch — die hoef je niet aan te raken.", None),
        ("3. Nieuwe factuur? Voeg een regel toe in Facturen (meerdere regels met hetzelfde factuurnummer = één factuur met meerdere regels).", None),
        ("4. Typ het factuurnummer in tabblad Factuur → printen of 'Opslaan als PDF'.", None),
    ]
    if not lite:
        lines += [
            ("5. Kosten, Uren en Kilometers bijhouden zoals ze komen. Bonnetjes bewaar je apart (bewaarplicht 7 jaar).", None),
            ("   Aankopen vanaf € 450 (laptop, camera): btw via Kosten, het bedrag zelf in Investeringen (afschrijving + KIA gaan automatisch).", None),
            ("   Klant betaalt niet? Tabblad Herinnering maakt de brief, met wettelijke rente en incassokosten.", None),
            ("6. Elk kwartaal: tabblad Btw-aangifte toont de bedragen per rubriek voor Mijn Belastingdienst Zakelijk.", None),
            ("7. Tabblad Dashboard: omzet, winst, urencriterium-voortgang, openstaande facturen en hoeveel je opzij moet zetten.", None),
        ]
    lines += [
        ("", None),
        ("Werkt in", H2),
        ("Microsoft Excel (2016+/365), Google Spreadsheets (Bestand → Importeren), LibreOffice Calc en Apple Numbers. Geen macro's.", None),
        ("", None),
        ("Belangrijk", H2),
        ("Dit is een hulpmiddel voor je eigen administratie, geen fiscaal advies en geen aangifteprogramma. De belastingreservering is een "
         "schatting (alleen inkomen uit één eenmanszaak, onder de AOW-leeftijd, zonder partnerverdeling of andere "
         "aftrekposten dan de KIA). Controleer bedragen in Mijn Belastingdienst of met een adviseur. Tarieven staan in Instellingen, met bron en "
         "status (definitief/voorlopig); je kunt ze zelf aanpassen.", None),
        ("", None),
        ("Versie 2027.1. Updates van deze editie zijn gratis: de nieuwste versie en wat er veranderd is staan op boekfris.pages.dev/update. Hulp of een fout gevonden? Mail support (adres op de productpagina).", None),
    ]
    for i, (t, f) in enumerate(lines, start=5):
        c = ws.cell(row=i, column=2, value=t)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if f:
            c.font = f
    ws.sheet_view.showGridLines = False


def sheet_instellingen(wb, lite):
    ws = wb.create_sheet("Instellingen")
    ws.column_dimensions["A"].width = 38
    for col in "BCD":
        ws.column_dimensions[col].width = 18
    ws.column_dimensions["E"].width = 60
    ws["A1"] = "Instellingen"
    ws["A1"].font = H1
    fields = [
        ("Bedrijfsnaam", "set_bedrijf", "Jouw Bedrijf"),
        ("Naam", "set_naam", ""),
        ("Adres", "set_adres", ""),
        ("Postcode en plaats", "set_plaats", ""),
        ("KvK-nummer", "set_kvk", ""),
        ("Btw-identificatienummer", "set_btwid", ""),
        ("IBAN", "set_iban", ""),
        ("E-mail", "set_email", ""),
        ("Telefoon", "set_tel", ""),
        ("Betaaltermijn (dagen)", "set_termijn", 14),
        ("Boekjaar", "set_jaar", 2027),
    ]
    if not lite:
        fields += [
            ("Startersaftrek van toepassing? (Ja/Nee)", "set_starter", "Nee"),
            ("Kleineondernemersregeling (KOR)? (Ja/Nee)", "set_kor", "Nee"),
            ("Verwachte jaarwinst (optioneel; leeg = automatisch)", "set_verwacht", None),
            ("Urencriterium halen? (Auto/Ja/Nee)", "set_urenkeuze", "Auto"),
        ]
    r = 3
    for label, nm, default in fields:
        ws.cell(row=r, column=1, value=label)
        c = ws.cell(row=r, column=2, value=default)
        c.fill, c.border = IN_FILL, BOX
        name(wb, nm, f"Instellingen!$B${r}")
        r += 1
    dv_jn = DataValidation(type="list", formula1="=lst_jn", allow_blank=True)
    ws.add_data_validation(dv_jn)
    if not lite:
        dv_jn.add("B14")
        dv_jn.add("B15")
        dv_ur = DataValidation(type="list", formula1='"Auto,Ja,Nee"', allow_blank=False)
        ws.add_data_validation(dv_ur)
        dv_ur.add("B17")
        ws["B16"].number_format = EUR0
    dv_y = DataValidation(type="list", formula1='"2026,2027"', allow_blank=False)
    ws.add_data_validation(dv_y)
    dv_y.add("B13")

    r += 1
    ws.cell(row=r, column=1, value="Fiscale parameters (onder AOW-leeftijd)").font = H2
    r += 1
    for i, lab in enumerate(["Parameter", "2026", "2027", "Gebruikt", "Toelichting"], start=1):
        c = ws.cell(row=r, column=i, value=lab)
        c.font, c.fill = HDR_FONT, HDR_FILL
    r += 1
    labels = {
        "schijf1_grens": ("Box 1 schijf 1 t/m", EUR0, "Tarief inclusief premies volksverzekeringen"),
        "schijf1_tarief": ("Box 1 tarief schijf 1", '0.00%', ""),
        "schijf2_grens": ("Box 1 schijf 2 t/m", EUR0, ""),
        "schijf2_tarief": ("Box 1 tarief schijf 2", '0.00%', ""),
        "schijf3_tarief": ("Box 1 tarief schijf 3", '0.00%', ""),
        "ahk_max": ("Algemene heffingskorting max", EUR0, ""),
        "ahk_start": ("AHK afbouw vanaf", EUR0, ""),
        "ahk_pct": ("AHK afbouwpercentage", '0.000%', ""),
        "ak_b1": ("Arbeidskorting grens 1", EUR0, ""),
        "ak_p1": ("Arbeidskorting % tot grens 1", '0.000%', ""),
        "ak_b2": ("Arbeidskorting grens 2", EUR0, ""),
        "ak_base2": ("Arbeidskorting bij grens 1", EUR0, ""),
        "ak_p2": ("Arbeidskorting % grens 1–2", '0.000%', ""),
        "ak_b3": ("Arbeidskorting grens 3 (afbouw vanaf)", EUR0, ""),
        "ak_base3": ("Arbeidskorting bij grens 2", EUR0, ""),
        "ak_p3": ("Arbeidskorting % grens 2–3", '0.000%', ""),
        "ak_max": ("Arbeidskorting maximum", EUR0, ""),
        "ak_p4": ("Arbeidskorting afbouw %", '0.000%', ""),
        "zelfstandigenaftrek": ("Zelfstandigenaftrek", EUR0, "Alleen als je het urencriterium haalt"),
        "startersaftrek": ("Startersaftrek", EUR0, "2027: € 10 volgens Belastingplan 2027"),
        "mkb_vrijstelling": ("MKB-winstvrijstelling", '0.0%', ""),
        "zvw_pct": ("Bijdrage Zvw (ondernemer)", '0.00%', ""),
        "zvw_max": ("Maximumbijdrage-inkomen Zvw", EUR0, ""),
        "km_tarief": ("Kilometeraftrek privé-auto per km", EUR, ""),
        "kor_drempel": ("KOR omzetgrens", EUR0, ""),
        "urencriterium": ("Urencriterium (uren per jaar)", '0', ""),
        "kia_min": ("KIA: minimaal investeren", EUR0, "Per bedrijfsmiddel minimaal € 450"),
        "kia_b1": ("KIA: 28% tot en met", EUR0, ""),
        "kia_pct": ("KIA: percentage", '0%', ""),
        "kia_fixed": ("KIA: vast bedrag", EUR0, ""),
        "kia_b2": ("KIA: vast bedrag tot en met", EUR0, ""),
        "kia_afbouw": ("KIA: afbouw %", '0.00%', ""),
        "kia_max": ("KIA: geen aftrek boven", EUR0, "2027: tabel nog niet gepubliceerd, 2026-tabel gebruikt"),
        "rente_consument": ("Wettelijke rente consumenten", '0.0%', "Wijzigt per half jaar"),
        "rente_handel": ("Wettelijke handelsrente", '0.0%', "Wijzigt per half jaar"),
    }
    y26, y27 = PARAMS["years"]["2026"], PARAMS["years"]["2027"]
    for key, (lab, fmt, note) in labels.items():
        ws.cell(row=r, column=1, value=lab)
        b = ws.cell(row=r, column=2, value=y26[key])
        c = ws.cell(row=r, column=3, value=y27[key])
        d = ws.cell(row=r, column=4, value=f"=IF(set_jaar=2026,B{r},C{r})")
        for cell in (b, c):
            cell.fill = IN_FILL
        for cell in (b, c, d):
            cell.number_format = fmt
        d.fill = GREY_FILL
        ws.cell(row=r, column=5, value=note).font = SMALL
        name(wb, f"p_{key}", f"Instellingen!$D${r}")
        r += 1
    ws.cell(row=r, column=1, value="Status 2026").font = SMALL
    ws.cell(row=r, column=2, value=y26["status"]).font = SMALL
    ws.cell(row=r + 1, column=1, value="Status 2027").font = SMALL
    ws.cell(row=r + 1, column=2, value=y27["status"]).font = SMALL
    ws.cell(row=r + 2, column=1, value="Bronnen: belastingdienst.nl (tarieven, heffingskortingen, Zvw), Belastingplan 2027. Gecontroleerd 6-12-2026.").font = SMALL
    ws.sheet_view.showGridLines = False


def sheet_facturen(wb):
    ws = wb.create_sheet("Facturen")
    header(ws, 1, ["Factuurnr", "Datum", "Klant", "Klantadres", "Omschrijving", "Aantal", "Prijs p/st (excl.)",
                   "Bedrag excl.", "Btw-soort", "Btw", "Totaal incl.", "Vervaldatum", "Betaald op", "Status",
                   "Jaar", "Kwartaal", "Maand", "hulp"],
           [12, 12, 24, 28, 36, 8, 14, 14, 20, 12, 14, 13, 13, 11, 7, 9, 7, 5])
    for r in range(2, LAST + 1):
        ws[f"H{r}"] = f'=IF(OR(F{r}="",G{r}=""),"",F{r}*G{r})'
        ws[f"J{r}"] = f'=IF(H{r}="","",ROUND(H{r}*IFERROR(INDEX(lst_btw_rate,MATCH(I{r},lst_btw,0)),0),2))'
        ws[f"K{r}"] = f'=IF(H{r}="","",H{r}+J{r})'
        ws[f"L{r}"] = f'=IF(B{r}="","",B{r}+set_termijn)'
        ws[f"N{r}"] = f'=IF(A{r}="","",IF(M{r}<>"","Betaald",IF(TODAY()>L{r},"Te laat","Open")))'
        ws[f"O{r}"] = f'=IF(B{r}="","",YEAR(B{r}))'
        ws[f"P{r}"] = f'=IF(B{r}="","",ROUNDUP(MONTH(B{r})/3,0))'
        ws[f"Q{r}"] = f'=IF(B{r}="","",MONTH(B{r}))'
        ws[f"R{r}"] = f'=IF(AND(A{r}<>"",A{r}=Factuur!$G$4),COUNTIF(A$2:A{r},Factuur!$G$4),"")'
    style_range(ws, "ABCDEFGIM", 2, LAST, fill=IN_FILL)
    style_range(ws, "BLM", 2, LAST, fmt=DATE)
    style_range(ws, "GHJK", 2, LAST, fmt=EUR)
    ws.column_dimensions["R"].hidden = True
    dv = DataValidation(type="list", formula1="=lst_btw", allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"I2:I{LAST}")
    ws.conditional_formatting.add(f"N2:N{LAST}", CellIsRule(operator="equal", formula=['"Te laat"'],
                                                             font=Font(color="B91C1C", bold=True)))
    ws.conditional_formatting.add(f"N2:N{LAST}", CellIsRule(operator="equal", formula=['"Betaald"'],
                                                             font=Font(color=GREEN)))
    name(wb, "f_nr", f"Facturen!$A$2:$A${LAST}")
    for col, nm in zip("CDEFGHIJKLMNOPQR", ["f_klant", "f_adres", "f_oms", "f_aantal", "f_prijs", "f_excl", "f_soort",
                                             "f_btw", "f_incl", "f_verval", "f_betaald", "f_status", "f_jaar",
                                             "f_kw", "f_maand", "f_hulp"]):
        name(wb, nm, f"Facturen!${col}$2:${col}${LAST}")
    name(wb, "f_datum", f"Facturen!$B$2:$B${LAST}")


def sheet_factuur(wb):
    ws = wb.create_sheet("Factuur")
    ws.sheet_view.showGridLines = False
    widths = {"A": 3, "B": 44, "C": 10, "D": 14, "E": 12, "F": 14, "G": 16}
    for k, v in widths.items():
        ws.column_dimensions[k].width = v
    ws["B2"] = "=set_bedrijf"
    ws["B2"].font = Font(size=20, bold=True, color=GREEN)
    ws["F4"] = "Factuurnummer:"
    ws["G4"] = ""
    ws["G4"].fill, ws["G4"].border = IN_FILL, BOX
    ws["F3"] = "← typ hier het nummer"
    ws["F3"].font = SMALL
    for i, (lab, f) in enumerate([("", '=IF(set_naam="","",set_naam)'), ("", '=IF(set_adres="","",set_adres)'),
                                  ("", '=IF(set_plaats="","",set_plaats)'), ("", '=IF(set_kvk="","","KvK "&set_kvk)'),
                                  ("", '=IF(set_btwid="","","Btw-id "&set_btwid)'), ("", '=IF(set_email="","",set_email)')], start=3):
        ws[f"B{i}"] = f
        ws[f"B{i}"].font = Font(size=10, color="374151")
    ws["B11"] = "Factuur aan"
    ws["B11"].font = H2
    first = 'MATCH(1,f_hulp,0)'
    ws["B12"] = f'=IFERROR(INDEX(f_klant,{first}),"")'
    ws["B13"] = f'=IFERROR(INDEX(f_adres,{first}),"")'
    ws["F11"], ws["G11"] = "Factuurdatum:", f'=IFERROR(INDEX(f_datum,{first}),"")'
    ws["F12"], ws["G12"] = "Vervaldatum:", f'=IFERROR(INDEX(f_verval,{first}),"")'
    for c in ("G11", "G12"):
        ws[c].number_format = DATE
    hdr = ["Omschrijving", "Aantal", "Prijs", "Btw", "Btw-bedrag", "Bedrag excl."]
    for i, h in enumerate(hdr, start=2):
        c = ws.cell(row=16, column=i, value=h)
        c.font, c.fill = HDR_FONT, HDR_FILL
    for k in range(1, 16):
        r = 16 + k
        m = f"MATCH({k},f_hulp,0)"
        ws[f"B{r}"] = f'=IFERROR(INDEX(f_oms,{m}),"")'
        ws[f"C{r}"] = f'=IFERROR(INDEX(f_aantal,{m}),"")'
        ws[f"D{r}"] = f'=IFERROR(INDEX(f_prijs,{m}),"")'
        ws[f"E{r}"] = f'=IFERROR(INDEX(f_soort,{m}),"")'
        ws[f"F{r}"] = f'=IFERROR(INDEX(f_btw,{m}),"")'
        ws[f"G{r}"] = f'=IFERROR(INDEX(f_excl,{m}),"")'
        for col in "DFG":
            ws[f"{col}{r}"].number_format = EUR
        for col in "BCDEFG":
            ws[f"{col}{r}"].border = Border(bottom=THIN)
    ws["F33"], ws["G33"] = "Subtotaal", '=SUMIFS(f_excl,f_nr,$G$4)'
    ws["F34"], ws["G34"] = "Btw", '=SUMIFS(f_btw,f_nr,$G$4)'
    ws["F35"], ws["G35"] = "Totaal", "=G33+G34"
    for c in ("G33", "G34", "G35"):
        ws[c].number_format = EUR
    ws["F35"].font = ws["G35"].font = Font(bold=True, size=12)
    ws["B37"] = ('="Graag binnen "&set_termijn&" dagen overmaken op "&set_iban&" t.n.v. '
                 '"&set_bedrijf&" o.v.v. factuurnummer "&$G$4&"."')
    ws["B38"] = ('=IF(COUNTIFS(f_nr,$G$4,f_soort,"Verlegd*")+COUNTIFS(f_nr,$G$4,f_soort,"EU-dienst*")>0,'
                 '"Btw verlegd. Btw-nummer afnemer: ____________","")')
    ws["B39"] = '=IF(COUNTIFS(f_nr,$G$4,f_soort,"Geen btw (KOR)")>0,"Vrijgesteld van btw op grond van de kleineondernemersregeling.","")'
    ws["B40"] = "Leverings-/prestatiedatum gelijk aan factuurdatum, tenzij anders vermeld in de omschrijving."
    for c in ("B37", "B38", "B39", "B40"):
        ws[c].alignment = Alignment(wrap_text=True)
        ws[c].font = Font(size=10)
    ws.print_area = "A1:G41"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def sheet_kosten(wb):
    ws = wb.create_sheet("Kosten")
    header(ws, 1, ["Datum", "Leverancier", "Omschrijving", "Categorie", "Bedrag incl.", "Btw-tarief", "Btw",
                   "Bedrag excl.", "Zakelijk %", "Aftrekbaar excl.", "Btw terug", "Let op", "Jaar", "Kwartaal", "Maand"],
           [12, 22, 32, 24, 13, 11, 11, 13, 10, 14, 12, 30, 7, 9, 7])
    for r in range(2, LAST + 1):
        ws[f"G{r}"] = (f'=IF(E{r}="","",ROUND(E{r}-E{r}/(1+IFERROR(INDEX(lst_kbtw_rate,MATCH(F{r},lst_kbtw,0)),0)),2))')
        ws[f"H{r}"] = f'=IF(E{r}="","",E{r}-G{r})'
        ws[f"J{r}"] = f'=IF(E{r}="","",IF(D{r}="Investering (≥€450)",0,H{r}*IF(I{r}="",1,I{r})))'
        ws[f"K{r}"] = f'=IF(E{r}="","",IF(set_kor="Ja",0,G{r}*IF(I{r}="",1,I{r})))'
        ws[f"L{r}"] = (f'=IF(E{r}="","",IF(OR(D{r}="Investering (≥€450)",H{r}>=450),IF(D{r}="Investering (≥€450)","Btw terug; afschrijven via tabblad Investeringen","Mogelijk afschrijven: kies categorie Investering"),'
                       f'IF(D{r}="Representatie","Representatie: aftrek beperkt","")))')
        ws[f"M{r}"] = f'=IF(A{r}="","",YEAR(A{r}))'
        ws[f"N{r}"] = f'=IF(A{r}="","",ROUNDUP(MONTH(A{r})/3,0))'
        ws[f"O{r}"] = f'=IF(A{r}="","",MONTH(A{r}))'
    style_range(ws, "ABCDEFI", 2, LAST, fill=IN_FILL)
    style_range(ws, "A", 2, LAST, fmt=DATE)
    style_range(ws, "EGHJK", 2, LAST, fmt=EUR)
    style_range(ws, "I", 2, LAST, fmt='0%')
    ws["L1"].alignment = Alignment(wrap_text=True)
    for f, rng in (("=lst_cat", f"D2:D{LAST}"), ("=lst_kbtw", f"F2:F{LAST}")):
        dv = DataValidation(type="list", formula1=f, allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(rng)
    for col, nm in zip("DGHJKMNO", ["k_cat", "k_btw", "k_excl", "k_aftrek", "k_btwterug", "k_jaar", "k_kw", "k_maand"]):
        name(wb, nm, f"Kosten!${col}$2:${col}${LAST}")


def sheet_uren(wb):
    ws = wb.create_sheet("Uren")
    header(ws, 1, ["Datum", "Klant / project", "Activiteit", "Uren", "Soort", "Jaar", "Maand"],
           [12, 26, 40, 8, 18, 7, 7])
    for r in range(2, LAST + 1):
        ws[f"F{r}"] = f'=IF(A{r}="","",YEAR(A{r}))'
        ws[f"G{r}"] = f'=IF(A{r}="","",MONTH(A{r}))'
    style_range(ws, "ABCDE", 2, LAST, fill=IN_FILL)
    style_range(ws, "A", 2, LAST, fmt=DATE)
    style_range(ws, "D", 2, LAST, fmt='0.00')
    dv = DataValidation(type="list", formula1="=lst_uren", allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"E2:E{LAST}")
    for col, nm in zip("BDEFG", ["u_klant", "u_uren", "u_soort", "u_jaar", "u_maand"]):
        name(wb, nm, f"Uren!${col}$2:${col}${LAST}")


def sheet_km(wb):
    ws = wb.create_sheet("Kilometers")
    header(ws, 1, ["Datum", "Van", "Naar", "Doel / klant", "Km", "Aftrek", "Jaar", "Maand"],
           [12, 22, 22, 32, 8, 12, 7, 7])
    for r in range(2, LAST + 1):
        ws[f"F{r}"] = f'=IF(E{r}="","",E{r}*p_km_tarief)'
        ws[f"G{r}"] = f'=IF(A{r}="","",YEAR(A{r}))'
        ws[f"H{r}"] = f'=IF(A{r}="","",MONTH(A{r}))'
    style_range(ws, "ABCDE", 2, LAST, fill=IN_FILL)
    style_range(ws, "A", 2, LAST, fmt=DATE)
    style_range(ws, "F", 2, LAST, fmt=EUR)
    ws["J1"] = "Alleen voor een privé-auto die je zakelijk gebruikt. Auto van de zaak? Dan kosten in tabblad Kosten."
    ws["J1"].font = SMALL
    for col, nm in zip("EFGH", ["km_km", "km_aftrek", "km_jaar", "km_maand"]):
        name(wb, nm, f"Kilometers!${col}$2:${col}${LAST}")


def sheet_btw(wb):
    ws = wb.create_sheet("Btw-aangifte")
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 52
    for col in "BCDEFGHI":
        ws.column_dimensions[col].width = 14
    ws["A1"] = "Btw-aangifte per kwartaal"
    ws["A1"].font = H1
    ws["A2"] = '="Boekjaar "&set_jaar&IF(set_kor="Ja","  —  KOR actief: je doet geen btw-aangifte (tenzij de Belastingdienst anders aangeeft)","")'
    hdr = ["Rubriek", "K1 omzet", "K1 btw", "K2 omzet", "K2 btw", "K3 omzet", "K3 btw", "K4 omzet", "K4 btw"]
    for i, h in enumerate(hdr, start=1):
        c = ws.cell(row=4, column=i, value=h)
        c.font, c.fill = HDR_FONT, HDR_FILL
    rows = [
        ("1a Leveringen/diensten belast met hoog tarief", "Hoog 21%", True),
        ("1b Leveringen/diensten belast met laag tarief", "Laag 9%", True),
        ("1e Belast met 0% of niet bij u belast (incl. verlegd NL)", "0%*", False),
        ("   waarvan verlegd binnen NL", "Verlegd NL (1e)", False),
        ("3b Diensten naar landen binnen de EU (B2B)", "EU-dienst B2B (3b)", False),
    ]
    r = 5
    for lab, crit, has_btw in rows:
        ws.cell(row=r, column=1, value=lab)
        for q in range(1, 5):
            co = 2 * q
            if crit == "0%*":
                f_o = (f'=SUMIFS(f_excl,f_soort,"0% / niet in NL (1e)",f_jaar,set_jaar,f_kw,{q})'
                       f'+SUMIFS(f_excl,f_soort,"Verlegd NL (1e)",f_jaar,set_jaar,f_kw,{q})')
            else:
                f_o = f'=SUMIFS(f_excl,f_soort,"{crit}",f_jaar,set_jaar,f_kw,{q})'
            ws.cell(row=r, column=co, value=f_o).number_format = EUR0
            ws.cell(row=r, column=co + 1,
                    value=(f'=SUMIFS(f_btw,f_soort,"{crit}",f_jaar,set_jaar,f_kw,{q})' if has_btw else None)).number_format = EUR
        r += 1
    r += 1
    ws.cell(row=r, column=1, value="5a Verschuldigde btw (1a + 1b)").font = Font(bold=True)
    ws.cell(row=r + 1, column=1, value="5b Voorbelasting (btw op je kosten)")
    ws.cell(row=r + 2, column=1, value="Te betalen (+) / terug te vragen (–)").font = Font(bold=True)
    ws.cell(row=r + 3, column=1, value="Uiterlijk aangeven en betalen")
    for q in range(1, 5):
        col = 2 * q + 1
        L = ws.cell(row=5, column=col).column_letter
        ws.cell(row=r, column=col, value=f"={L}5+{L}6").number_format = EUR
        ws.cell(row=r + 1, column=col, value=f"=SUMIFS(k_btwterug,k_jaar,set_jaar,k_kw,{q})").number_format = EUR
        c = ws.cell(row=r + 2, column=col, value=f"={L}{r}-{L}{r+1}")
        c.number_format, c.font, c.fill = EUR, Font(bold=True), MINT_FILL
        dl = f"DATE(set_jaar,{q * 3 + 2},0)" if q < 4 else "DATE(set_jaar+1,1,31)"  # last day of month after quarter
        c2 = ws.cell(row=r + 3, column=col, value=f"={dl}")
        c2.number_format = DATE
    ws.cell(row=r + 2, column=10, value=f"=C{r+2}+E{r+2}+G{r+2}+I{r+2}").number_format = EUR
    ws.cell(row=4, column=10, value="Jaar").font = HDR_FONT
    ws.cell(row=4, column=10).fill = HDR_FILL
    name(wb, "btw_jaar", f"'Btw-aangifte'!$J${r+2}")
    ws.cell(row=r + 5, column=1, value=("Niet meegenomen: btw op diensten/goederen uit het buitenland (rubriek 2a, 4a, 4b), privégebruik (1d), "
                                        "suppletie en de ICP-opgave. Verkoop je diensten aan EU-ondernemers (3b), dan moet je ook een ICP-opgave doen.")).font = SMALL
    ws.cell(row=r + 5, column=1).alignment = Alignment(wrap_text=True)
    ws.merge_cells(start_row=r + 5, start_column=1, end_row=r + 5, end_column=9)
    ws.row_dimensions[r + 5].height = 30
    return r + 2  # row with te betalen


def sheet_belasting(wb):
    ws = wb.create_sheet("Belasting reserveren")
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 50
    ws.column_dimensions["B"].width = 16
    ws.column_dimensions["C"].width = 70
    ws["A1"] = "Hoeveel moet ik opzij zetten?"
    ws["A1"].font = H1
    ws["A2"] = "Schatting inkomstenbelasting + bijdrage Zvw over je winst uit onderneming. Geen aangifte, geen advies."
    ws["A2"].font = SMALL
    # (key, label, formula with {key} placeholders -> B<row>, number format, note)
    rows = [
        ("omzet", "Omzet excl. btw (boekjaar, tot nu toe)", "=SUMIFS(f_excl,f_jaar,set_jaar)", EUR, "Uit tabblad Facturen"),
        ("kosten", "Kosten aftrekbaar (tot nu toe)", "=SUMIFS(k_aftrek,k_jaar,set_jaar)", EUR, "Uit tabblad Kosten (investeringen niet: die worden afgeschreven)"),
        ("km", "Kilometeraftrek (tot nu toe)", "=SUMIFS(km_aftrek,km_jaar,set_jaar)", EUR, "Uit tabblad Kilometers"),
        ("afs", "Afschrijvingen (heel boekjaar)", "=inv_afschr_jaar", EUR, "Uit tabblad Investeringen"),
        ("mnd", "Maanden verstreken in boekjaar", "=IF(YEAR(TODAY())=set_jaar,MAX(1,MONTH(TODAY()),MAX(E4:E15)),MAX(1,IF(YEAR(TODAY())>set_jaar,12,MAX(E4:E15))))", '0', "Lopend jaar: huidige maand; anders laatste maand met gegevens"),
        ("ytd", "Winst tot nu toe", "={omzet}-{kosten}-{km}-{afs}*{mnd}/12", EUR, "Afschrijving naar rato"),
        ("verw", "Verwachte jaarwinst", '=IF(set_verwacht<>"",set_verwacht,({omzet}-{kosten}-{km})/{mnd}*12-{afs})', EUR, "Jouw invoer in Instellingen, anders doorgetrokken"),
        ("kia", "Kleinschaligheidsinvesteringsaftrek (KIA)",
         "=IF(inv_kia_basis<p_kia_min,0,IF(inv_kia_basis<=p_kia_b1,inv_kia_basis*p_kia_pct,IF(inv_kia_basis<=p_kia_b2,p_kia_fixed,IF(inv_kia_basis<=p_kia_max,MAX(0,p_kia_fixed-(inv_kia_basis-p_kia_b2)*p_kia_afbouw),0))))",
         EUR, "Over investeringen ≥ € 450 in het boekjaar"),
        ("winst", "Winst na investeringsaftrek", "={verw}-{kia}", EUR, ""),
        ("uren", "Uren tot nu toe", "=SUMIFS(u_uren,u_jaar,set_jaar)", '0', "Uit tabblad Uren"),
        ("urenj", "Verwachte uren op jaarbasis", "={uren}/{mnd}*12", '0', ""),
        ("urenok", "Urencriterium gehaald?", '=IF(set_urenkeuze="Ja","Ja",IF(set_urenkeuze="Nee","Nee",IF({urenj}>=p_urencriterium,"Ja","Nee")))', None, "Auto = op basis van verwachte uren"),
        ("za", "Zelfstandigenaftrek", '=IF({urenok}="Ja",p_zelfstandigenaftrek,0)', EUR, ""),
        ("sa", "Startersaftrek", '=IF(AND({urenok}="Ja",set_starter="Ja"),p_startersaftrek,0)', EUR, ""),
        ("na", "Winst na ondernemersaftrek", "=MAX(0,{winst}-{za}-{sa})", EUR, ""),
        ("mkb", "MKB-winstvrijstelling", "={na}*p_mkb_vrijstelling", EUR, ""),
        ("bel", "Belastbare winst (box 1)", "={na}-{mkb}", EUR, ""),
        ("ib", "Inkomstenbelasting box 1 (bruto)",
         "=MIN({bel},p_schijf1_grens)*p_schijf1_tarief+MAX(0,MIN({bel},p_schijf2_grens)-p_schijf1_grens)*p_schijf2_tarief+MAX(0,{bel}-p_schijf2_grens)*p_schijf3_tarief", EUR, ""),
        ("ahk", "Algemene heffingskorting", "=MAX(0,p_ahk_max-MAX(0,{bel}-p_ahk_start)*p_ahk_pct)", EUR, "Aanname: geen ander inkomen"),
        ("ak", "Arbeidskorting",
         "=IF({bel}<=p_ak_b1,{bel}*p_ak_p1,IF({bel}<=p_ak_b2,p_ak_base2+({bel}-p_ak_b1)*p_ak_p2,IF({bel}<=p_ak_b3,p_ak_base3+({bel}-p_ak_b2)*p_ak_p3,MAX(0,p_ak_max-({bel}-p_ak_b3)*p_ak_p4))))", EUR, ""),
        ("ibn", "Inkomstenbelasting na kortingen", "=MAX(0,{ib}-{ahk}-{ak})", EUR, ""),
        ("zvw", "Inkomensafhankelijke bijdrage Zvw", "=MIN({bel},p_zvw_max)*p_zvw_pct", EUR, ""),
        ("tot", "Totaal te reserveren voor het jaar (schatting)", "={ibn}+{zvw}", EUR, ""),
        ("pct", "Effectief % van verwachte winst", "=IF({verw}>0,{tot}/{verw},0)", PCT, ""),
        ("nu", "Nu al opzij zetten (naar rato)", "={tot}*{mnd}/12", EUR, "Schatting voor de verstreken maanden"),
    ]
    rown = {k: 4 + i for i, (k, *_r) in enumerate(rows)}
    refs = {k: f"B{r}" for k, r in rown.items()}
    for k, lab, f, fmt, note in rows:
        r = rown[k]
        ws.cell(row=r, column=1, value=lab)
        c = ws.cell(row=r, column=2, value=f.format(**refs))
        if fmt:
            c.number_format = fmt
        ws.cell(row=r, column=3, value=note).font = SMALL
    for m in range(1, 13):  # helper: months that contain data
        ws.cell(row=3 + m, column=5, value=f"=IF(COUNTIFS(f_jaar,set_jaar,f_maand,{m})+COUNTIFS(u_jaar,set_jaar,u_maand,{m})>0,{m},0)")
        ws.cell(row=3 + m, column=5).font = Font(color="FFFFFF")
    ws.column_dimensions["E"].hidden = True
    for k in ("tot", "nu"):
        ws[f"A{rown[k]}"].font = Font(bold=True)
        ws[f"B{rown[k]}"].font = Font(bold=True)
        ws[f"B{rown[k]}"].fill = MINT_FILL
    for k in ("tot", "nu", "pct", "urenok", "ytd", "verw", "kia", "winst"):
        name(wb, f"res_{k}", f"'Belasting reserveren'!$B${rown[k]}")
    note_row = rown["nu"] + 2
    ws[f"A{note_row}"] = ("Let op: heffingskortingen worden in de praktijk deels via je partner of loon verrekend. Heb je naast je onderneming "
                          "een baan, dan valt je reservering hoger uit dan hier berekend. Vraag bij twijfel een voorlopige aanslag aan in Mijn Belastingdienst.")
    ws[f"A{note_row}"].font = SMALL
    ws[f"A{note_row}"].alignment = Alignment(wrap_text=True)
    ws.merge_cells(f"A{note_row}:C{note_row}")
    ws.row_dimensions[note_row].height = 42


def sheet_investeringen(wb):
    ws = wb.create_sheet("Investeringen")
    header(ws, 1, ["Omschrijving", "Aanschafdatum", "Bedrag excl. btw", "Restwaarde", "Jaren afschrijven", "Telt mee voor KIA",
                   "Afgeschreven vóór boekjaar", "Afschrijving boekjaar", "Boekwaarde eind boekjaar", "Let op"],
           [30, 13, 15, 12, 10, 11, 15, 15, 15, 40])
    LASTI = 101
    for r in range(2, LASTI + 1):
        base = f"(C{r}-D{r})"
        mb = f"MAX(0,(set_jaar-YEAR(B{r}))*12-(MONTH(B{r})-1))"          # months used before book year
        mt = f"IF(YEAR(B{r})>set_jaar,0,IF(YEAR(B{r})=set_jaar,13-MONTH(B{r}),12))"  # months in book year
        ws[f"F{r}"] = f'=IF(OR(B{r}="",C{r}=""),"",IF(AND(YEAR(B{r})=set_jaar,C{r}>=450),"Ja","Nee"))'
        ws[f"G{r}"] = f'=IF(OR(B{r}="",C{r}=""),"",MIN({base},{base}/MAX(1,E{r})/12*{mb}))'
        ws[f"H{r}"] = f'=IF(OR(B{r}="",C{r}=""),"",MAX(0,MIN({base}-G{r},{base}/MAX(1,E{r})/12*{mt})))'
        ws[f"I{r}"] = f'=IF(OR(B{r}="",C{r}=""),"",IF(YEAR(B{r})>set_jaar,"",C{r}-G{r}-H{r}))'
        ws[f"J{r}"] = (f'=IF(C{r}="","",IF(C{r}<450,"Onder € 450: gewoon als kosten boeken",IF(E{r}<5,"Minimaal 5 jaar (max. 20% per jaar)",'
                       f'IF(D{r}>C{r},"Restwaarde hoger dan aanschaf",""))))')
        ws[f"E{r}"] = 5 if r == 2 else None
    style_range(ws, "ABCDE", 2, LASTI, fill=IN_FILL)
    style_range(ws, "B", 2, LASTI, fmt=DATE)
    style_range(ws, "CDGHI", 2, LASTI, fmt=EUR)
    ws["L1"] = "Bedrijfsmiddelen vanaf € 450 excl. btw schrijf je af (max. 20% per jaar). Btw op de aankoop vraag je wél direct terug via tabblad Kosten (categorie Investering)."
    ws["L1"].font = SMALL
    name(wb, "inv_afschr_jaar", f"Investeringen!$K$2")
    ws["K1"] = "Totaal afschrijving"
    ws["K2"] = f"=SUM(H2:H{LASTI})"
    ws["K3"] = "Investeringen KIA"
    ws["K4"] = f'=SUMIFS(C2:C{LASTI},F2:F{LASTI},"Ja")'
    for c in ("K2", "K4"):
        ws[c].number_format = EUR
        ws[c].fill = MINT_FILL
    name(wb, "inv_kia_basis", "Investeringen!$K$4")


def sheet_herinnering(wb):
    ws = wb.create_sheet("Herinnering")
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 42
    ws.column_dimensions["C"].width = 18
    ws.column_dimensions["D"].width = 60
    ws["B1"] = "Betalingsherinnering & aanmaning"
    ws["B1"].font = H1
    inputs = [("Factuurnummer", ""), ("Klant is een", "Bedrijf"), ("Soort brief", "Herinnering"), ("Datum brief", "=TODAY()")]
    for i, (lab, v) in enumerate(inputs, start=3):
        ws[f"B{i}"] = lab
        ws[f"C{i}"] = v
        ws[f"C{i}"].fill, ws[f"C{i}"].border = IN_FILL, BOX
    ws["C6"].number_format = DATE
    dv1 = DataValidation(type="list", formula1='"Bedrijf,Consument"')
    dv2 = DataValidation(type="list", formula1='"Herinnering,Aanmaning,Laatste aanmaning"')
    ws.add_data_validation(dv1); dv1.add("C4")
    ws.add_data_validation(dv2); dv2.add("C5")
    calc = [
        ("Klant", '=IFERROR(INDEX(f_klant,MATCH($C$3,f_nr,0)),"")', None),
        ("Openstaand bedrag (incl. btw)", "=SUMIFS(f_incl,f_nr,$C$3)", EUR),
        ("Vervaldatum", '=IFERROR(INDEX(f_verval,MATCH($C$3,f_nr,0)),"")', DATE),
        ("Dagen te laat", '=IF(C10="","",MAX(0,$C$6-C10))', '0'),
        ("Wettelijke rente per jaar", '=IF($C$4="Consument",p_rente_consument,p_rente_handel)', '0.0%'),
        ("Wettelijke rente tot briefdatum", '=IF(C11="",0,ROUND(C9*C12*C11/365,2))', EUR),
        ("Incassokosten (wettelijke staffel)",
         "=MAX(40,MIN(6775,0.15*MIN(C9,2500)+0.1*MAX(0,MIN(C9,5000)-2500)+0.05*MAX(0,MIN(C9,10000)-5000)+0.01*MAX(0,MIN(C9,200000)-10000)+0.005*MAX(0,C9-200000)))", EUR),
        ("Mag je incassokosten nu rekenen?",
         '=IF(C11="","",IF(C11<=0,"Nee, nog niet te laat",IF($C$4="Bedrijf","Ja (bedrijf: vanaf de dag na de vervaldatum, tenzij anders afgesproken)",'
         'IF($C$5="Laatste aanmaning","Ja, als de eerdere aanmaning een 14-dagenbrief was","Nog niet: stuur eerst de aanmaning (14-dagenbrief)"))))', None),
    ]
    for i, (lab, f, fmt) in enumerate(calc, start=8):
        ws[f"B{i}"] = lab
        ws[f"C{i}"] = f
        if fmt:
            ws[f"C{i}"].number_format = fmt
        ws[f"C{i}"].fill = GREY_FILL
    ws["B17"] = "Brieftekst (kopieer naar je e-mail)"
    ws["B17"].font = H2
    ws["B18"] = ('=IF($C$3="","Typ hierboven een factuurnummer.",'
                 'IF($C$5="Herinnering","Beste "&C8&","&CHAR(10)&CHAR(10)&"Volgens onze administratie staat factuur "&$C$3&" van "&"€ "&FIXED(C9,2)&" nog open. De vervaldatum was "&DAY(C10)&"-"&MONTH(C10)&"-"&YEAR(C10)&". Waarschijnlijk is dit aan je aandacht ontsnapt. Wil je het bedrag binnen 7 dagen overmaken op "&set_iban&" o.v.v. "&$C$3&"? Is de betaling al onderweg, dan kun je deze herinnering negeren."&CHAR(10)&CHAR(10)&"Met vriendelijke groet,"&CHAR(10)&set_naam&CHAR(10)&set_bedrijf,'
                 'IF($C$4="Consument","Beste "&C8&","&CHAR(10)&CHAR(10)&"Factuur "&$C$3&" van "&"€ "&FIXED(C9,2)&" is ondanks onze herinnering nog niet betaald. Wij geven je de gelegenheid het bedrag binnen 14 dagen na ontvangst van deze brief te betalen, op "&set_iban&" o.v.v. "&$C$3&". Betaal je niet binnen deze termijn, dan zijn wij genoodzaakt incassokosten in rekening te brengen van "&"€ "&FIXED(C14,2)&", vermeerderd met de wettelijke rente."&CHAR(10)&CHAR(10)&"Met vriendelijke groet,"&CHAR(10)&set_naam&CHAR(10)&set_bedrijf,'
                 '"Geachte heer/mevrouw,"&CHAR(10)&CHAR(10)&"Factuur "&$C$3&" van "&"€ "&FIXED(C9,2)&" is "&C11&" dagen na de vervaldatum nog niet voldaan. Wij verzoeken u het openstaande bedrag, vermeerderd met de wettelijke handelsrente ("&"€ "&FIXED(C13,2)&") en buitengerechtelijke incassokosten ("&"€ "&FIXED(C14,2)&"), totaal "&"€ "&FIXED(C9+C13+C14,2)&", binnen 7 dagen over te maken op "&set_iban&" o.v.v. "&$C$3&"."&CHAR(10)&CHAR(10)&"Met vriendelijke groet,"&CHAR(10)&set_naam&CHAR(10)&set_bedrijf)))')
    ws["B18"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("B18:D30")
    ws["B32"] = ("Staffel: Besluit vergoeding voor buitengerechtelijke incassokosten (15% over de eerste € 2.500, min. € 40, max. € 6.775). "
                 "Consumenten: incassokosten pas na een 14-dagenbrief die aan de wettelijke eisen voldoet. Rente: Rijksoverheid, wettelijke rente. "
                 "Geen juridisch advies; bij twijfel: Juridisch Loket.")
    ws["B32"].font = SMALL
    ws["B32"].alignment = Alignment(wrap_text=True)
    ws.merge_cells("B32:D33")
    ws.row_dimensions[32].height = 30


def sheet_dashboard(wb, lite):
    ws = wb.create_sheet("Dashboard", 1)
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 30
    for col in "BCDEFGH":
        ws.column_dimensions[col].width = 15
    ws["A1"] = '="Dashboard "&set_jaar&" — "&set_bedrijf'
    ws["A1"].font = H1
    kpis = [
        ("Omzet excl. btw", "=SUMIFS(f_excl,f_jaar,set_jaar)", EUR0),
        ("Openstaand (incl. btw)", '=SUMIFS(f_incl,f_status,"Open")+SUMIFS(f_incl,f_status,"Te laat")', EUR0),
        ("Waarvan te laat", '=SUMIFS(f_incl,f_status,"Te laat")', EUR0),
        ("Uren dit jaar", "=SUMIFS(u_uren,u_jaar,set_jaar)", '0'),
        ("Urencriterium voortgang", "=SUMIFS(u_uren,u_jaar,set_jaar)/1225", '0%'),
        ("Volgend factuurnummer (suggestie)",
         '=set_jaar&"-"&TEXT(SUMPRODUCT((f_nr<>"")/COUNTIF(f_nr,f_nr&""))+1,"000")', None),
    ]
    if not lite:
        kpis[4] = ("Urencriterium voortgang", "=SUMIFS(u_uren,u_jaar,set_jaar)/p_urencriterium", '0%')
        kpis += [
            ("Kosten (aftrekbaar)", "=SUMIFS(k_aftrek,k_jaar,set_jaar)+SUMIFS(km_aftrek,km_jaar,set_jaar)", EUR0),
            ("Winst tot nu toe", "=res_ytd", EUR0),
            ("Reserveer nu voor IB + Zvw", "=res_nu", EUR0),
            ("Btw te betalen dit jaar (som)", "=btw_jaar", EUR0),
            ("KOR-check", '=IF(B3>p_kor_drempel,"Omzet boven KOR-grens",IF(B3>0.8*p_kor_drempel,"Let op: bijna KOR-grens","OK"))', None),
        ]
    for i, (lab, f, fmt) in enumerate(kpis, start=3):
        ws.cell(row=i, column=1, value=lab).font = Font(bold=True, color=INK)
        c = ws.cell(row=i, column=2, value=f)
        c.fill, c.border = MINT_FILL, BOX
        c.font = Font(bold=True, size=12, color=GREEN)
        if fmt:
            c.number_format = fmt
    # monthly table
    top = 3
    hdr = ["Maand", "Omzet", "Uren"] if lite else ["Maand", "Omzet", "Kosten", "Winst", "Uren"]
    for i, h in enumerate(hdr):
        c = ws.cell(row=top, column=4 + i, value=h)
        c.font, c.fill = HDR_FONT, HDR_FILL
    for m in range(1, 13):
        r = top + m
        ws.cell(row=r, column=4, value=MAANDEN[m - 1])
        ws.cell(row=r, column=5, value=f"=SUMIFS(f_excl,f_jaar,set_jaar,f_maand,{m})").number_format = EUR0
        if lite:
            ws.cell(row=r, column=6, value=f"=SUMIFS(u_uren,u_jaar,set_jaar,u_maand,{m})").number_format = '0'
        else:
            ws.cell(row=r, column=6, value=f"=SUMIFS(k_aftrek,k_jaar,set_jaar,k_maand,{m})+SUMIFS(km_aftrek,km_jaar,set_jaar,km_maand,{m})").number_format = EUR0
            ws.cell(row=r, column=7, value=f"=E{r}-F{r}").number_format = EUR0
            ws.cell(row=r, column=8, value=f"=SUMIFS(u_uren,u_jaar,set_jaar,u_maand,{m})").number_format = '0'
    chart = BarChart()
    chart.type = "col"
    chart.title = "Omzet" + ("" if lite else " en kosten") + " per maand"
    chart._bf_title = "Omzet" + ("" if lite else " en kosten") + " per maand"
    chart.height, chart.width = 7.5, 18
    ncols = 1 if lite else 2
    data = Reference(ws, min_col=5, max_col=4 + ncols, min_row=top, max_row=top + 12)
    cats = Reference(ws, min_col=4, min_row=top + 1, max_row=top + 12)
    chart.add_data(data, titles_from_data=True)
    for ser, color in zip(chart.series, (GREEN, "9CA3AF")):
        ser.graphicalProperties.solidFill = color
        ser.graphicalProperties.line.solidFill = color
    chart.set_categories(cats)
    ws.add_chart(chart, "A18")
    ws.conditional_formatting.add("B5", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="B91C1C", bold=True)))


# ---------------------------------------------------------------- demo data
def fill_demo(wb, lite):
    rnd = random.Random(42)
    year = 2027
    ws = wb["Facturen"]
    clients = [("Studio Noord B.V.", "Kade 12, 1013 AA Amsterdam"), ("Gemeente Voorbeeld", "Plein 1, 3500 AA Utrecht"),
               ("Bakkerij De Korst", "Dorpsstraat 4, 5611 AB Eindhoven"), ("Acme GmbH", "Hauptstr. 1, 10115 Berlin")]
    r, nr = 2, 1
    for month in range(1, 13):
        for _ in range(2):
            cl, adr = rnd.choice(clients)
            d = dt.date(year, month, rnd.randint(1, 26))
            soort = "EU-dienst B2B (3b)" if cl == "Acme GmbH" else "Hoog 21%"
            lines = [("Ontwerpwerk", rnd.randint(8, 30), 85.0)]
            if rnd.random() < 0.4:
                lines.append(("Drukwerk (boek)", 1, 120.0))
            for oms, qty, price in lines:
                s = "Laag 9%" if oms.startswith("Drukwerk") and soort != "EU-dienst B2B (3b)" else soort
                ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"], ws[f"D{r}"] = f"{year}-{nr:03d}", d, cl, adr
                ws[f"E{r}"], ws[f"F{r}"], ws[f"G{r}"], ws[f"I{r}"] = oms, qty, price, s
                if month <= 10:
                    ws[f"M{r}"] = d + dt.timedelta(days=rnd.randint(5, 30))
                r += 1
            nr += 1
    wb["Factuur"]["G4"] = f"{year}-001"
    wu = wb["Uren"]
    r = 2
    for month in range(1, 13):
        for day in range(1, 26, 2):
            d = dt.date(year, month, day)
            wu[f"A{r}"], wu[f"B{r}"], wu[f"C{r}"] = d, rnd.choice(clients)[0], "Werkzaamheden"
            wu[f"D{r}"], wu[f"E{r}"] = rnd.choice([4, 6, 8]), rnd.choice(SOORT_UREN[:3])
            r += 1
    if lite:
        return
    wk = wb["Kosten"]
    costs = [("Adobe", "Creative Cloud", "Software & abonnementen", 72.59, "21%"),
             ("KPN", "Mobiel", "Telefoon & internet", 30.0, "21%"),
             ("NS", "Reizen", "Reiskosten OV", 45.0, "9%"),
             ("Bank", "Zakelijke rekening", "Bankkosten", 9.5, "0% / geen")]
    r = 2
    for month in range(1, 13):
        for lev, oms, cat, amt, b in costs:
            wk[f"A{r}"], wk[f"B{r}"], wk[f"C{r}"], wk[f"D{r}"] = dt.date(year, month, 3), lev, oms, cat
            wk[f"E{r}"], wk[f"F{r}"] = amt, b
            r += 1
    wk[f"A{r}"], wk[f"B{r}"], wk[f"C{r}"], wk[f"D{r}"], wk[f"E{r}"], wk[f"F{r}"] = (
        dt.date(year, 3, 10), "Apple", "Laptop", "Investering (≥€450)", 1999.0, "21%")
    wi = wb["Investeringen"]
    for i, (oms, d, amt, rest) in enumerate([("Laptop", dt.date(year, 3, 10), 1652.07, 0), ("Camera (2025)", dt.date(year - 2, 6, 1), 2400, 400),
                                             ("Bureau + stoel", dt.date(year, 9, 1), 1450, 0)], start=2):
        wi[f"A{i}"], wi[f"B{i}"], wi[f"C{i}"], wi[f"D{i}"], wi[f"E{i}"] = oms, d, amt, rest, 5
    wb["Herinnering"]["C3"] = f"{year}-023"
    wb["Herinnering"]["C6"] = dt.date(year + 1, 1, 20)
    wm = wb["Kilometers"]
    for i in range(2, 40):
        wm[f"A{i}"], wm[f"B{i}"], wm[f"C{i}"], wm[f"D{i}"], wm[f"E{i}"] = (
            dt.date(year, (i % 12) + 1, 15), "Utrecht", "Amsterdam", "Klantbezoek Studio Noord", 86)


def build(lite=False, demo=False, out=None, lang="nl"):
    wb = Workbook()
    sheet_start(wb, lite)
    sheet_lijsten(wb)
    sheet_instellingen(wb, lite)
    sheet_facturen(wb)
    sheet_factuur(wb)
    if not lite:
        sheet_kosten(wb)
    sheet_uren(wb)
    if not lite:
        sheet_km(wb)
        sheet_investeringen(wb)
        sheet_herinnering(wb)
        sheet_btw(wb)
        sheet_belasting(wb)
    sheet_dashboard(wb, lite)
    if demo:
        fill_demo(wb, lite)
        for cell, val in zip(["B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10"],
                             ["Voorbeeld Ontwerp (fictief)", "Sam de Vries", "Voorbeeldlaan 1", "1234 AB Voorbeeldstad",
                              "00000000", "NL000000000B01", "NL00 BANK 0000 0000 00", "info@voorbeeld.invalid"]):
            wb["Instellingen"][cell] = val
    order = ["Start", "Dashboard", "Instellingen", "Facturen", "Factuur"] + ([] if lite else ["Kosten"]) + ["Uren"] + \
            ([] if lite else ["Kilometers", "Investeringen", "Herinnering", "Btw-aangifte", "Belasting reserveren"]) + ["Lijsten"]
    wb._sheets = [wb[s] for s in order]
    for s in wb.worksheets:
        s.sheet_properties.tabColor = GREEN if s.title in ("Start", "Dashboard") else None
    wb.calculation.fullCalcOnLoad = True
    edition = "Lite" if lite else "2027"
    if lang == "en":
        from translate_en import translate_wb, T as EN
        areas = {ws.title: ws.print_area for ws in wb.worksheets if ws.print_area}
        translate_wb(wb)
        for ws in wb.worksheets:
            for ch in ws._charts:
                if getattr(ch, "_bf_title", None):
                    ch.title = EN[ch._bf_title]
        from translate_en import SHEETS
        wb["Dashboard"].column_dimensions["A"].width = 36  # English labels and KOR text are longer
        wb["Dashboard"].column_dimensions["B"].width = 28
        for nl, area in areas.items():
            wb[SHEETS[nl]].print_area = area.split("!")[-1].replace("$", "")
        fname = out or HERE / "dist" / f"Boekfris-Dutch-Freelancer-Admin-{edition}-EN{'-EXAMPLE' if demo else ''}.xlsx"
        wb.save(fname)
        return fname
    fname = out or HERE / "dist" / f"Boekfris-Zzp-Administratie-{edition}{'-VOORBEELD' if demo else ''}.xlsx"
    wb.save(fname)
    return fname


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lite", action="store_true")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--all", action="store_true", help="build every edition")
    a = ap.parse_args()
    if a.all:
        for lang in ("nl", "en"):
            for lite in (False, True):
                for demo in (False, True):
                    print(build(lite, demo, lang=lang))
    else:
        print(build(a.lite, a.demo))
