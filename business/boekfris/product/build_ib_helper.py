"""Boekfris IB-aangifte invulhulp 2026: from the 2026 bookkeeping to the amounts for the
income-tax return 2026 (filed in spring 2027), with checks.

    python build_ib_helper.py          # empty  -> dist/Boekfris-IB-aangifte-invulhulp-2026.xlsx
    python build_ib_helper.py --demo   # fictitious sample data -> ...-VOORBEELD.xlsx

Scope (stated in the product): one eenmanszaak, under AOW age, no partner allocation, no staff,
no oudedagsreserve/egalisatie/herinvesteringsreserve, no other box-1 income. Every figure comes
from params.json (year 2026), checked weekly against belastingdienst.nl by ops/params_check.py.
"""
import argparse
import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from build_workbook import BOX, EUR0, GREEN, H1, H2, HDR_FILL, HDR_FONT, IN_FILL, MINT_FILL, SMALL, name

HERE = Path(__file__).parent
PJ = json.loads((HERE / "params.json").read_text())
P = PJ["years"]["2026"]
EURC = '€ #,##0;[Red]-€ #,##0'
RED_FILL = PatternFill("solid", fgColor="FEE2E2")

PARAM_ROWS = [
    ("schijf1_grens", "Box 1: grens schijf 1"), ("schijf1_tarief", "Box 1: tarief schijf 1"),
    ("schijf2_grens", "Box 1: grens schijf 2"), ("schijf2_tarief", "Box 1: tarief schijf 2"),
    ("schijf3_tarief", "Box 1: tarief schijf 3"),
    ("ahk_max", "Algemene heffingskorting max"), ("ahk_start", "AHK: afbouw vanaf"), ("ahk_pct", "AHK: afbouw %"),
    ("ak_b1", "Arbeidskorting grens 1"), ("ak_p1", "Arbeidskorting % 1"), ("ak_b2", "Arbeidskorting grens 2"),
    ("ak_base2", "Arbeidskorting basis 2"), ("ak_p2", "Arbeidskorting % 2"), ("ak_b3", "Arbeidskorting grens 3"),
    ("ak_base3", "Arbeidskorting basis 3"), ("ak_p3", "Arbeidskorting % 3"), ("ak_max", "Arbeidskorting max"),
    ("ak_p4", "Arbeidskorting afbouw %"),
    ("zelfstandigenaftrek", "Zelfstandigenaftrek"), ("startersaftrek", "Startersaftrek"),
    ("urencriterium", "Urencriterium (uren)"), ("mkb_vrijstelling", "Mkb-winstvrijstelling"),
    ("tariefsaanpassing_pct", "Tariefsaanpassing aftrekposten"),
    ("zvw_pct", "Zvw-bijdrage ondernemer"), ("zvw_max", "Zvw: maximum bijdrage-inkomen"),
    ("km_tarief", "Kilometervergoeding privé-auto per km"),
    ("drempel_beperkt", "Drempel beperkt aftrekbare kosten"), ("beperkt_pct", "Of: aftrekbaar % beperkt aftrekbare kosten"),
    ("kia_min", "KIA: minimaal investeren"), ("kia_b1", "KIA: 28% tot en met"), ("kia_pct", "KIA: percentage"),
    ("kia_fixed", "KIA: vast bedrag"), ("kia_b2", "KIA: vast bedrag tot en met"), ("kia_afbouw", "KIA: afbouw %"),
    ("kia_max", "KIA: geen aftrek boven"),
]

# key, label, help  (single-value inputs)
INPUTS_WV = [
    ("omzet", "Omzet 2026 (excl. btw)", "Alle verkoopfacturen van 2026, zonder btw. Boekfris-administratie: Dashboard → omzet."),
    ("inkoop", "Inkoopkosten (voorraad, materiaal)", "Alleen spullen die je doorverkoopt of verwerkt. Geen voorraad? Laat 0."),
    ("afschr", "Afschrijvingen", "Boekfris-administratie: Investeringen → afschrijving dit jaar. Bedrijfsmiddelen ≥ € 450, max 20% per jaar."),
    ("kosten", "Bedrijfskosten (volledig aftrekbaar)", "Alle andere zakelijke kosten excl. btw: software, telefoon, verzekeringen, advies… Zonder eten/drinken/representatie en zonder km."),
    ("km", "Zakelijke km met je privé-auto (aantal)", "Woon-werk telt als zakelijk. Houd een rittenregistratie bij."),
    ("repr", "Eten, drinken, representatie, congressen (totaal)", "Beperkt aftrekbaar: het werkboek kiest automatisch de gunstigste regel (drempel of 80%)."),
    ("finb", "Financiële baten (rente ontvangen)", "Zakelijke bankrekening: jaaroverzicht."),
    ("finl", "Financiële lasten (rente/kosten lening)", "Rente op zakelijke leningen."),
    ("bijt", "Privégebruik auto van de zaak (bijtelling)", "Alleen als de auto op de balans staat. Maximaal je totale autokosten. Anders 0."),
    ("inv", "Investeringen 2026 voor KIA (totaal)", "Alleen bedrijfsmiddelen van minimaal € 450 per stuk, aangeschaft in 2026. Geen auto's (personenauto) of grond."),
]
INPUTS_OA = [
    ("uren", "Uren aan je onderneming in 2026", "Urencriterium: minimaal 1.225 uur (alles: declarabel, administratie, acquisitie)."),
    ("starter", "Recht op startersaftrek? (Ja/Nee)", "Ja als je in 1 of meer van de 5 jaren vóór 2026 geen ondernemer was, en in die jaren max. 2× zelfstandigenaftrek kreeg. Max 3× in totaal."),
    ("nza", "Niet-gerealiseerde zelfstandigenaftrek uit eerdere jaren", "Staat op je aanslagbiljet (beschikking). Nog niet verrekend deel invullen; anders 0."),
]
BALANS = [
    ("va", "Vaste activa (bedrijfsmiddelen na afschrijving)", "act"),
    ("vr", "Voorraden", "act"),
    ("vo", "Vorderingen (openstaande facturen, terug te krijgen btw)", "act"),
    ("lm", "Liquide middelen (zakelijke bank + kas)", "act"),
    ("ls", "Langlopende schulden (> 1 jaar)", "pas"),
    ("ks", "Kortlopende schulden (crediteuren, te betalen btw)", "pas"),
]
INPUTS_PRIVE = [
    ("stort", "Privéstortingen in 2026", "Geld van privé naar de zaak, plus zakelijke kosten die je privé betaalde en de km-vergoeding voor je privé-auto."),
    ("onttr", "Privéonttrekkingen in 2026", "Alles wat je voor jezelf uit de zaak haalde (overboekingen naar privé, privé-uitgaven via de zaak)."),
]
INPUTS_VA = [
    ("va_ib", "Voorlopige aanslag 2026: inkomstenbelasting betaald", "Wat je in 2026 via de voorlopige aanslag betaalde of nog moet betalen (IB-deel)."),
    ("va_zvw", "Voorlopige aanslag 2026: Zvw-bijdrage betaald", "Het Zvw-deel van je voorlopige aanslag (aparte aanslag)."),
]

DEMO = {"omzet": 62000, "inkoop": 1200, "afschr": 900, "kosten": 6400, "km": 3200, "repr": 1100, "finb": 15,
        "finl": 120, "bijt": 0, "inv": 3500, "uren": 1410, "starter": "Nee", "nza": 0,
        "stort": 1300, "onttr": 42000, "va_ib": 9000, "va_zvw": 2200,
        "bal": {"va": (2400, 5000), "vr": (0, 0), "vo": (3100, 4500), "lm": (8200, 16315), "ls": (0, 0), "ks": (4100, 5200)}}


def build(demo=False):
    wb = Workbook()
    st = wb.active
    st.title = "Start"
    st.sheet_view.showGridLines = False
    st.column_dimensions["B"].width = 110
    st["B2"] = "Boekfris IB-aangifte invulhulp 2026"
    st["B2"].font = H1
    lines = [
        ("Van je administratie 2026 naar de bedragen voor je aangifte inkomstenbelasting 2026 (in te dienen vóór 1 mei 2027).", None),
        ("", None),
        ("Zo werkt het", H2),
        ("1. Invoer: vul de gele cellen in. De toelichting zegt waar je elk bedrag vindt (de Boekfris-administratie geeft de meeste direct).", None),
        ("2. Aangifte: hier staan de bedragen per onderdeel van de aangifte, in dezelfde volgorde: winst-en-verliesrekening, balans,", None),
        ("   investeringsaftrek, ondernemersaftrek, mkb-winstvrijstelling. Neem ze over in Mijn Belastingdienst.", None),
        ("3. Controles: rode regels = iets klopt niet (bijvoorbeeld balans en winst sluiten niet aan). Los dat eerst op.", None),
        ("4. Schatting: wat je ongeveer moet bijbetalen of terugkrijgt ten opzichte van je voorlopige aanslag.", None),
        ("", None),
        ("Waarvoor dit werkboek geschikt is", H2),
        ("Eén eenmanszaak, onder de AOW-leeftijd, zonder personeel, zonder partnerverdeling, zonder oudedags-, egalisatie- of", None),
        ("herinvesteringsreserve en zonder ander inkomen in box 1 (loon, uitkering, eigen woning). Heb je die wel? Dan klopt de", None),
        ("belastingschatting niet; de bedragen van winst en balans blijven bruikbaar, maar laat de aangifte nakijken.", None),
        ("", None),
        ("Belangrijk", H2),
        ("De Belastingdienst berekent de definitieve aanslag. Dit is een hulpmiddel, geen fiscaal advies. Controleer de bedragen en", None),
        ("je situatie, en twijfel je: vraag een adviseur. Alle tarieven staan op het blad Tarieven 2026, met de officiële bron.", None),
        ("Gemaakt met AI-ondersteuning; formules getest met een onafhankelijke berekening.", SMALL),
    ]
    for i, (t, f) in enumerate(lines, start=4):
        st[f"B{i}"] = t
        if f:
            st[f"B{i}"].font = f

    # --- parameters
    tp = wb.create_sheet("Tarieven 2026")
    tp["A1"], tp["B1"], tp["C1"] = "Parameter", "Waarde 2026", "Bron"
    for c in tp[1]:
        c.font, c.fill = HDR_FONT, HDR_FILL
    for i, (k, lab) in enumerate(PARAM_ROWS, start=2):
        tp[f"A{i}"], tp[f"B{i}"] = lab, P[k]
        v = P[k]
        tp[f"B{i}"].number_format = '0.00%' if isinstance(v, float) and v < 1 and k != "km_tarief" else ('€ #,##0.00' if k == "km_tarief" else '#,##0')
        name(wb, f"p_{k}", f"'Tarieven 2026'!$B${i}")
    tp[f"A{len(PARAM_ROWS)+3}"] = "Bronnen (belastingdienst.nl), gecontroleerd door Boekfris:"
    srcs = [PJ["sources"].get(k, "") for k in ("kortingen_2026", "zvw", "kia", "ib_helper_2026")]
    for j, s in enumerate(srcs):
        tp[f"A{len(PARAM_ROWS)+4+j}"] = s
    tp.column_dimensions["A"].width = 44
    tp.column_dimensions["B"].width = 14
    tp.column_dimensions["C"].width = 30

    # --- inputs
    ws = wb.create_sheet("Invoer")
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 54
    ws.column_dimensions["B"].width = 16
    ws.column_dimensions["C"].width = 16
    ws.column_dimensions["D"].width = 95
    ws["A1"] = "Invoer 2026: vul de gele cellen in"
    ws["A1"].font = H1
    dv = DataValidation(type="list", formula1='"Ja,Nee"', allow_blank=False)
    ws.add_data_validation(dv)
    r = 3

    def section(title):
        nonlocal r
        ws[f"A{r}"] = title
        ws[f"A{r}"].font = H2
        r += 1

    def single(rows):
        nonlocal r
        for k, lab, hlp in rows:
            ws[f"A{r}"], ws[f"D{r}"] = lab, hlp
            ws[f"D{r}"].font = SMALL
            c = ws[f"B{r}"]
            c.fill, c.border = IN_FILL, BOX
            if k == "starter":
                c.value = DEMO[k] if demo else "Nee"
                dv.add(c)
            else:
                c.value = DEMO[k] if demo else 0
                c.number_format = '#,##0' if k in ("km", "uren") else EURC
            name(wb, f"in_{k}", f"Invoer!$B${r}")
            r += 1
        r += 1

    section("Winst-en-verliesrekening")
    single(INPUTS_WV[:9])
    section("Investeringsaftrek (KIA)")
    single(INPUTS_WV[9:])
    section("Ondernemersaftrek")
    single(INPUTS_OA)
    section("Balans")
    ws[f"B{r}"], ws[f"C{r}"] = "1 januari 2026", "31 december 2026"
    for c in (ws[f"B{r}"], ws[f"C{r}"]):
        c.font, c.fill, c.alignment = HDR_FONT, HDR_FILL, Alignment(horizontal="center")
    r += 1
    for k, lab, kind in BALANS:
        ws[f"A{r}"] = lab
        for col, idx in (("B", 0), ("C", 1)):
            c = ws[f"{col}{r}"]
            c.value = DEMO["bal"][k][idx] if demo else 0
            c.fill, c.border, c.number_format = IN_FILL, BOX, EURC
        name(wb, f"b_{k}_b", f"Invoer!$B${r}")
        name(wb, f"b_{k}_e", f"Invoer!$C${r}")
        r += 1
    r += 1
    section("Privé")
    single(INPUTS_PRIVE)
    section("Voorlopige aanslag 2026")
    single(INPUTS_VA)

    # --- results
    a = wb.create_sheet("Aangifte")
    a.sheet_view.showGridLines = False
    a.column_dimensions["A"].width = 60
    a.column_dimensions["B"].width = 18
    a.column_dimensions["C"].width = 90
    a["A1"] = "Aangifte IB 2026: over te nemen"
    a["A1"].font = H1
    r = 3
    out_rows = []

    def head(t):
        nonlocal r
        a[f"A{r}"] = t
        a[f"A{r}"].font = H2
        r += 1

    def row(key, label, formula, note="", bold=False, fmt=EURC):
        nonlocal r
        a[f"A{r}"], a[f"B{r}"], a[f"C{r}"] = label, formula, note
        a[f"B{r}"].number_format = fmt
        a[f"B{r}"].border = BOX
        a[f"C{r}"].font = SMALL
        if bold:
            a[f"A{r}"].font = Font(bold=True)
            a[f"B{r}"].font = Font(bold=True)
            a[f"B{r}"].fill = MINT_FILL
        if key:
            name(wb, f"r_{key}", f"Aangifte!$B${r}")
        out_rows.append((key, r))
        r += 1

    head("1. Winst-en-verliesrekening")
    row("omzet", "Opbrengsten (omzet excl. btw)", "=in_omzet")
    row("inkoop", "Inkoopkosten", "=in_inkoop")
    row("afschr", "Afschrijvingen", "=in_afschr")
    row("km", "Kilometervergoeding privé-auto", "=in_km*p_km_tarief", "Aantal zakelijke km × € 0,25.")
    row("repr_d", "Beperkt aftrekbaar: methode drempel", "=MAX(0,in_repr-p_drempel_beperkt)", "Alleen het deel boven € 5.700.")
    row("repr_p", "Beperkt aftrekbaar: methode 80%", "=in_repr*p_beperkt_pct", "Kies in de aangifte voor 80% als dit hoger is.")
    row("repr", "Beperkt aftrekbaar: gunstigste keuze", "=MAX(r_repr_d,r_repr_p)",
        '=IF(r_repr_p>r_repr_d,"Kies in de aangifte voor de 80%-regeling.","Gebruik de drempel (geen 80%-keuze).")')
    row("bedrijfskosten", "Bedrijfskosten (totaal)", "=in_kosten+r_km+r_repr", "Volledig aftrekbare kosten + km + aftrekbaar deel representatie.")
    row("fin", "Financiële baten en lasten (saldo)", "=in_finb-in_finl")
    row("buitengewoon", "Buitengewone baten (bijtelling auto van de zaak)", "=in_bijt")
    row("winst", "Winst uit onderneming (fiscale winst)", "=r_omzet-r_inkoop-r_afschr-r_bedrijfskosten+r_fin+r_buitengewoon", "", True)
    r += 1
    head("2. Balans")
    row("act_b", "Totaal bezittingen 1 januari", "=b_va_b+b_vr_b+b_vo_b+b_lm_b")
    row("act_e", "Totaal bezittingen 31 december", "=b_va_e+b_vr_e+b_vo_e+b_lm_e")
    row("schuld_b", "Totaal schulden 1 januari", "=b_ls_b+b_ks_b")
    row("schuld_e", "Totaal schulden 31 december", "=b_ls_e+b_ks_e")
    row("ov_b", "Ondernemingsvermogen 1 januari", "=r_act_b-r_schuld_b", "", True)
    row("ov_e", "Ondernemingsvermogen 31 december", "=r_act_e-r_schuld_e", "", True)
    row("stort", "Privéstortingen", "=in_stort")
    row("onttr", "Privéonttrekkingen", "=in_onttr")
    row("vv", "Winst volgens vermogensvergelijking", "=r_ov_e-r_ov_b+r_onttr-r_stort",
        "Eindvermogen − beginvermogen + onttrekkingen − stortingen. Moet gelijk zijn aan de winst hierboven.")
    row("vv_diff", "Verschil met winst-en-verliesrekening", "=ROUND(r_winst-r_vv,2)",
        '=IF(ABS(r_vv_diff)<1,"Sluit aan.","Sluit NIET aan: zoek het verschil (vergeten kosten, stortingen, onttrekkingen of balanspost).")')
    r += 1
    head("3. Investeringsaftrek")
    row("kia", "Kleinschaligheidsinvesteringsaftrek (KIA)",
        "=IF(in_inv<p_kia_min,0,IF(in_inv<=p_kia_b1,in_inv*p_kia_pct,IF(in_inv<=p_kia_b2,p_kia_fixed,IF(in_inv<=p_kia_max,MAX(0,p_kia_fixed-(in_inv-p_kia_b2)*p_kia_afbouw),0))))",
        "Over je totale investering van 2026 (min. € 2.901 in totaal, per bedrijfsmiddel min. € 450).")
    row("winst_kia", "Winst na investeringsaftrek", "=r_winst-r_kia", "", True)
    r += 1
    head("4. Ondernemersaftrek")
    row("urenok", "Urencriterium gehaald?", '=IF(in_uren>=p_urencriterium,"Ja","Nee")', "", False, "@")
    row("starterok", "Startersaftrek van toepassing?", '=IF(AND(r_urenok="Ja",in_starter="Ja"),"Ja","Nee")', "", False, "@")
    row("za_vol", "Zelfstandigenaftrek (vol bedrag)", '=IF(r_urenok="Ja",p_zelfstandigenaftrek,0)')
    row("za", "Zelfstandigenaftrek (toegepast)", '=IF(r_starterok="Ja",r_za_vol,MIN(r_za_vol,MAX(0,r_winst_kia)))',
        "Zonder startersaftrek nooit meer dan je winst.")
    row("nza_nieuw", "Niet-gerealiseerde zelfstandigenaftrek 2026 (bewaar dit)", "=r_za_vol-r_za",
        "Te verrekenen in de volgende 9 jaar. Houd dit zelf bij.")
    row("sa", "Startersaftrek", '=IF(r_starterok="Ja",p_startersaftrek,0)')
    row("verr", "Verrekening niet-gerealiseerde zelfstandigenaftrek eerdere jaren",
        '=IF(r_urenok="Ja",MIN(in_nza,MAX(0,r_winst_kia-r_za-r_sa)),0)', "Alleen als je winst hoger is dan je zelfstandigenaftrek van dit jaar.")
    row("oa", "Ondernemersaftrek totaal", "=r_za+r_sa+r_verr", "", True)
    r += 1
    head("5. Mkb-winstvrijstelling en belastbare winst")
    row("na_oa", "Winst na ondernemersaftrek", "=r_winst_kia-r_oa")
    row("mkb", "Mkb-winstvrijstelling (12,7%)", "=r_na_oa*p_mkb_vrijstelling", "Bij verlies verkleint de vrijstelling het verlies.")
    row("belastbaar", "Belastbare winst uit onderneming", "=r_na_oa-r_mkb", "", True)
    r += 1
    head("6. Schatting belasting 2026 (de Belastingdienst berekent het definitief)")
    row("box1", "Inkomstenbelasting box 1 (vóór kortingen)",
        "=MIN(MAX(0,r_belastbaar),p_schijf1_grens)*p_schijf1_tarief+MAX(0,MIN(MAX(0,r_belastbaar),p_schijf2_grens)-p_schijf1_grens)*p_schijf2_tarief+MAX(0,r_belastbaar-p_schijf2_grens)*p_schijf3_tarief")
    row("tas", "Tariefsaanpassing aftrekposten",
        "=p_tariefsaanpassing_pct*MIN(r_oa+MAX(0,r_mkb),MAX(0,r_belastbaar+r_oa+MAX(0,r_mkb)-p_schijf2_grens))",
        "Boven € 78.426 krijg je over ondernemersaftrek en mkb-vrijstelling maximaal 37,56% terug.")
    row("ahk", "Algemene heffingskorting", "=MAX(0,p_ahk_max-MAX(0,r_belastbaar-p_ahk_start)*p_ahk_pct)")
    row("ak", "Arbeidskorting",
        "=IF(r_belastbaar<=0,0,IF(r_belastbaar<=p_ak_b1,r_belastbaar*p_ak_p1,IF(r_belastbaar<=p_ak_b2,p_ak_base2+(r_belastbaar-p_ak_b1)*p_ak_p2,IF(r_belastbaar<=p_ak_b3,p_ak_base3+(r_belastbaar-p_ak_b2)*p_ak_p3,MAX(0,p_ak_max-(r_belastbaar-p_ak_b3)*p_ak_p4)))))")
    row("ib", "Inkomstenbelasting na kortingen", "=MAX(0,r_box1+r_tas-r_ahk-r_ak)", "", True)
    row("zvw", "Zvw-bijdrage", "=MIN(MAX(0,r_belastbaar),p_zvw_max)*p_zvw_pct", "", True)
    row("ib_verschil", "Inkomstenbelasting: bijbetalen (+) / terugkrijgen (−)", "=r_ib-in_va_ib", "Ten opzichte van je voorlopige aanslag.", True)
    row("zvw_verschil", "Zvw: bijbetalen (+) / terugkrijgen (−)", "=r_zvw-in_va_zvw", "", True)
    r += 1
    head("7. Controles")
    checks = [
        ('=IF(ABS(r_vv_diff)<1,"OK","LET OP")', "Balans en winst sluiten aan"),
        ('=IF(r_urenok="Ja","OK","LET OP")', "Urencriterium (1.225 uur): zonder haal je geen zelfstandigen- en startersaftrek"),
        ('=IF(OR(in_inv=0,in_inv>=p_kia_min),"OK","LET OP")', "Investeringen onder € 2.901 totaal geven geen KIA"),
        ('=IF(in_bijt=0,"OK","CHECK")', "Bijtelling ingevuld: niet meer dan je totale autokosten (incl. afschrijving)"),
        ('=IF(r_nza_nieuw=0,"OK","CHECK")', "Niet-gerealiseerde zelfstandigenaftrek: noteer dit bedrag voor volgend jaar"),
        ('=IF(in_omzet>0,"OK","LET OP")', "Omzet ingevuld"),
    ]
    first = r
    for f, lab in checks:
        a[f"A{r}"], a[f"B{r}"] = lab, f
        a[f"B{r}"].alignment = Alignment(horizontal="center")
        r += 1
    a.conditional_formatting.add(f"B{first}:B{r-1}", FormulaRule(formula=[f'B{first}="LET OP"'], fill=RED_FILL))
    a.conditional_formatting.add(f"A{first}:A{r-1}", FormulaRule(formula=[f'B{first}="LET OP"'], fill=RED_FILL))
    wb.move_sheet("Tarieven 2026", offset=2)
    out = HERE / "dist" / ("Boekfris-IB-aangifte-invulhulp-2026" + ("-VOORBEELD" if demo else "") + ".xlsx")
    out.parent.mkdir(exist_ok=True)
    wb.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    print(build(demo=ap.parse_args().demo))
