"""Builds food-business/model/financial_model.xlsx (formula-driven).
Run:  python build_model.py  then recalc with LibreOffice (see README) to read values."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L

wb = Workbook()
BLUE = Font(color="0000CC")
BOLD = Font(bold=True)
HDR = PatternFill("solid", fgColor="DDEBF7")
SCEN = ["Conservative", "Base", "Aggressive"]
SC = {"Conservative": "C", "Base": "D", "Aggressive": "E"}

# ------------------------------------------------------------------ Assumptions
A = wb.active
A.title = "Assumptions"
A["A1"] = "Assumptions (blue = input). All money in EUR. Estimates unless noted; see 04_financial_model.md for derivation."
A["A1"].font = BOLD
A.append([])
A.append(["key", "parameter", "Conservative", "Base", "Aggressive", "note"])
for c in range(1, 7):
    A.cell(3, c).font = BOLD; A.cell(3, c).fill = HDR
rows = [
    ("list_price", "List price per meal incl. 9% VAT", 4.95, 4.95, 4.95, "Medium portion; S 4.25 / L 5.75 average out ~4.95"),
    ("discount", "Average discount (intro offers, bundles)", 0.08, 0.05, 0.03, "First-order discounts diluted over orders"),
    ("vat", "VAT rate food (NL low rate)", 0.09, 0.09, 0.09, "Verified: NL low VAT rate 9%"),
    ("meals_box", "Meals per box", 12, 12, 12, "Minimum order"),
    ("boxes_ret", "Boxes per retained customer per month", 1.6, 1.9, 2.2, "1.9 boxes = ~23 meals = ~0.75 meal/day"),
    ("first_churn", "Share of trial customers who never reorder", 0.50, 0.40, 0.30, "Meal-kit history: large trial drop-off"),
    ("churn", "Monthly churn of retained customers", 0.15, 0.11, 0.08, "Vendor benchmark 8-15%/month for meal subs"),
    ("cac", "Paid CAC per new customer", 60, 45, 35, "Assumption; validate in MVP"),
    ("organic", "Share of new customers organic/referral", 0.15, 0.25, 0.35, ""),
    ("mkt_mvp", "Marketing / month, months 4-9 (MVP)", 3000, 4000, 5000, ""),
    ("mkt_launch", "Marketing / month, months 10-18", 15000, 30000, 45000, ""),
    ("mkt_scale", "Marketing / month, months 19-36", 30000, 70000, 150000, ""),
    ("fix_val", "Fixed opex / month, months 1-3 (validation)", 5000, 5000, 5000, "Tools, samples, lab, founder stipend"),
    ("fix_mvp", "Fixed opex / month, months 4-9", 15000, 14000, 14000, "Kitchen rent, 1.5 FTE, founder"),
    ("fix_launch", "Fixed opex / month, months 10-18", 45000, 45000, 55000, "Team of ~5 + overhead"),
    ("fix_scale", "Fixed opex / month, months 19-36", 65000, 85000, 130000, "Team of 8-14 + overhead"),
    ("capex_dev", "One-off: product dev, lab analyses, brand (month 1)", 30000, 25000, 25000, ""),
    ("capex_mvp", "One-off: MVP kitchen equipment & packaging (month 4)", 30000, 30000, 30000, "Blast freezer, sealer, freezers"),
    ("capex_launch", "One-off: co-man onboarding, tooling, MOQ (month 10)", 70000, 60000, 60000, ""),
    ("wc", "Net working capital, months of COGS", 0.6, 0.5, 0.5, "Frozen inventory less supplier credit; DTC paid upfront"),
    ("refunds", "Refunds/credits as % of net revenue", 0.02, 0.015, 0.01, ""),
    ("payfee", "Payment fees as % of gross revenue", 0.018, 0.018, 0.018, "iDEAL/cards blended"),
    ("varoh", "Scale-linked overhead (ops, QA, CS mgmt) % of net revenue, from month 10", 0.08, 0.07, 0.06, "Prevents flat fixed costs at high volume"),
    ("costmult", "Cost multiplier on unit-cost table", 1.10, 1.00, 0.95, "Conservative = 10% cost overrun"),
]
KEY = {}
for i, r in enumerate(rows):
    rr = 4 + i
    for j, v in enumerate(r):
        A.cell(rr, 1 + j, v)
    for c in (3, 4, 5):
        A.cell(rr, c).font = BLUE
    KEY[r[0]] = rr
A.column_dimensions["B"].width = 55; A.column_dimensions["F"].width = 55
def ref(key, scen):
    return f"Assumptions!${SC[scen]}${KEY[key]}"

# ------------------------------------------------------------------ Unit economics by scale
U = wb.create_sheet("UnitEconomics")
U["A1"] = "Unit economics per meal at different scales (Base costs). Blue = input estimates. 'Customers per day' = customers served per day, eating 1.5 of our meals/day on days they eat them."
U["A1"].font = BOLD
scales = [100, 500, 1000, 5000, 10000, 50000]
U.cell(3, 1, "Line").font = BOLD
for j, s in enumerate(scales):
    U.cell(3, 2 + j, s).font = BOLD; U.cell(3, 2 + j).fill = HDR
inputs = [
    ("customers", "Customers served per day", scales),
    ("mpc", "Our meals per customer-day", [1.5]*6),
    ("ingr", "Ingredients per meal", [1.45, 1.30, 1.20, 1.05, 1.00, 0.92]),
    ("proc", "Processing & labour per meal (own kitchen -> co-man -> own plant)", [1.60, 0.90, 0.70, 0.50, 0.42, 0.35]),
    ("pack", "Primary packaging (tray, film, sleeve) per meal", [0.35, 0.28, 0.25, 0.20, 0.18, 0.16]),
    ("stor", "Frozen storage per meal", [0.10, 0.08, 0.06, 0.05, 0.05, 0.04]),
    ("qc_fixed", "QC, lab & shelf-life testing per month (fixed)", [1500, 2500, 3500, 6000, 9000, 20000]),
    ("waste", "Waste/write-off as % of production cost", [0.05, 0.04, 0.03, 0.025, 0.02, 0.02]),
    ("fulfil_box", "Fulfilment per 12-meal box: pick/pack + insulated box + coolant + carrier", [22.0, 17.0, 15.5, 13.0, 12.0, 10.5]),
    ("cs", "Customer service per meal", [0.20, 0.12, 0.10, 0.07, 0.06, 0.05]),
    ("overhead", "Fixed overhead per month (team, office, software, insurance)", [8000, 35000, 60000, 180000, 300000, 1000000]),
]
UR = {}
r = 4
for k, label, vals in inputs:
    U.cell(r, 1, label)
    for j, v in enumerate(vals):
        U.cell(r, 2 + j, v).font = BLUE
    UR[k] = r; r += 1
r += 1
def col(j): return L(2 + j)
formulas = [
    ("meals_day", "Meals per day", "={c}{customers}*{c}{mpc}"),
    ("meals_month", "Meals per month", "={c}{meals_day}*30.4"),
    ("qc", "QC per meal", "={c}{qc_fixed}/{c}{meals_month}"),
    ("prodcost", "Production cost before waste", "={c}{ingr}+{c}{proc}+{c}{pack}+{c}{stor}+{c}{qc}"),
    ("cogs", "COGS per meal (incl. waste)", "={c}{prodcost}*(1+{c}{waste})"),
    ("fulfil", "Fulfilment per meal", "={c}{fulfil_box}/Assumptions!$D$%d" % KEY["meals_box"]),
    ("gross", "Gross price per meal (list, incl VAT)", "=Assumptions!$D$%d*(1-Assumptions!$D$%d)" % (KEY["list_price"], KEY["discount"])),
    ("net", "Net revenue per meal (ex VAT)", "={c}{gross}/(1+Assumptions!$D$%d)" % KEY["vat"]),
    ("pay", "Payment fees per meal", "={c}{gross}*Assumptions!$D$%d" % KEY["payfee"]),
    ("ref", "Refunds per meal", "={c}{net}*Assumptions!$D$%d" % KEY["refunds"]),
    ("gm", "GROSS MARGIN per meal", "={c}{net}-{c}{cogs}"),
    ("gmpct", "Gross margin %", "={c}{gm}/{c}{net}"),
    ("contrib", "CONTRIBUTION per meal (after fulfilment, fees, refunds, CS)", "={c}{gm}-{c}{fulfil}-{c}{pay}-{c}{ref}-{c}{cs}"),
    ("contribpct", "Contribution margin %", "={c}{contrib}/{c}{net}"),
    ("lifemeals", "Lifetime meals per acquired customer (Base)",
        "=Assumptions!$D$%d*(1+(1-Assumptions!$D$%d)*Assumptions!$D$%d/Assumptions!$D$%d)" % (KEY["meals_box"], KEY["first_churn"], KEY["boxes_ret"], KEY["churn"])),
    ("mkt", "Marketing per meal (blended CAC / lifetime meals)", "=Assumptions!$D$%d*(1-Assumptions!$D$%d)/{c}{lifemeals}" % (KEY["cac"], KEY["organic"])),
    ("contrib2", "CONTRIBUTION after marketing per meal", "={c}{contrib}-{c}{mkt}"),
    ("fixpm", "Fixed overhead per meal", "={c}{overhead}/{c}{meals_month}"),
    ("ebitda", "EBITDA per meal", "={c}{contrib2}-{c}{fixpm}"),
    ("ebitdapct", "EBITDA margin %", "={c}{ebitda}/{c}{net}"),
    ("revmonth", "Net revenue per month", "={c}{net}*{c}{meals_month}"),
    ("ebitdamonth", "EBITDA per month", "={c}{ebitda}*{c}{meals_month}"),
    ("dayprice2", "Customer cost/day if 2 of our meals (+EUR 2.00 own breakfast & snacks)", "=2*Assumptions!$D$%d+2" % KEY["list_price"]),
    ("dayprice1", "Customer cost/day if 1 of our meals (+EUR 4.25 own groceries)", "=Assumptions!$D$%d+4.25" % KEY["list_price"]),
]
for k, label, f in formulas:
    UR[k] = r
    U.cell(r, 1, label)
    if label.isupper() or label.startswith(("GROSS", "CONTRIB", "EBITDA")):
        U.cell(r, 1).font = BOLD
    r += 1
for k, label, f in formulas:
    for j in range(6):
        c = col(j)
        U.cell(UR[k], 2 + j, f.format(c=c, **UR))
U.column_dimensions["A"].width = 80
for j in range(6): U.column_dimensions[col(j)].width = 13

# thresholds row used by forecast lookups: meals/month boundaries (first tier from 0)
r += 1
U.cell(r, 1, "Lookup threshold: meals/month at which this cost tier applies"); UR["thr"] = r
U.cell(r, 2, 0)
for j in range(1, 6):
    U.cell(r, 2 + j, f"={col(j)}{UR['meals_month']}")
rng = lambda k: f"UnitEconomics!$B${UR[k]}:$G${UR[k]}"

# ------------------------------------------------------------------ Forecasts
cols = ["Month", "Marketing", "New customers", "Retained customers", "Active customers", "Boxes", "Meals",
        "Meals/day", "Net revenue", "COGS/meal", "COGS", "Gross profit", "Fulfilment", "Fees+refunds+CS",
        "Contribution", "Fixed opex", "EBITDA", "One-off investment", "Working capital", "Change in WC",
        "Cash flow", "Cumulative cash", "EBITDA>0 month flag", "Gross margin %"]
for s in SCEN:
    F = wb.create_sheet("Forecast_" + s)
    F["A1"] = f"36-month forecast - {s} scenario (all formulas; driven by Assumptions & UnitEconomics)"
    F["A1"].font = BOLD
    for j, h in enumerate(cols):
        F.cell(3, 1 + j, h).font = BOLD; F.cell(3, 1 + j).fill = HDR
        F.column_dimensions[L(1 + j)].width = 14
    R = lambda k: ref(k, s)
    for m in range(1, 37):
        rr = 3 + m
        prev = rr - 1
        F.cell(rr, 1, m)
        F.cell(rr, 2, f"=IF(A{rr}<=3,0,IF(A{rr}<=9,{R('mkt_mvp')},IF(A{rr}<=18,{R('mkt_launch')},{R('mkt_scale')})))")
        F.cell(rr, 3, f"=IF(B{rr}=0,0,B{rr}/{R('cac')}/(1-{R('organic')}))")
        if m == 1:
            F.cell(rr, 4, 0)
        else:
            F.cell(rr, 4, f"=D{prev}*(1-{R('churn')})+C{prev}*(1-{R('first_churn')})")
        F.cell(rr, 5, f"=C{rr}+D{rr}")
        F.cell(rr, 6, f"=C{rr}+D{rr}*{R('boxes_ret')}")
        F.cell(rr, 7, f"=F{rr}*{R('meals_box')}")
        F.cell(rr, 8, f"=G{rr}/30.4")
        F.cell(rr, 9, f"=G{rr}*{R('list_price')}*(1-{R('discount')})/(1+{R('vat')})")
        F.cell(rr, 10, f"=LOOKUP(G{rr},{rng('thr')},{rng('cogs')})*{R('costmult')}")
        F.cell(rr, 11, f"=G{rr}*J{rr}")
        F.cell(rr, 12, f"=I{rr}-K{rr}")
        F.cell(rr, 13, f"=F{rr}*LOOKUP(G{rr},{rng('thr')},{rng('fulfil_box')})*{R('costmult')}")
        F.cell(rr, 14, f"=I{rr}*(1+{R('vat')})*{R('payfee')}+I{rr}*{R('refunds')}+G{rr}*LOOKUP(G{rr},{rng('thr')},{rng('cs')})")
        F.cell(rr, 15, f"=L{rr}-M{rr}-N{rr}")
        F.cell(rr, 16, f"=IF(A{rr}<=3,{R('fix_val')},IF(A{rr}<=9,{R('fix_mvp')},IF(A{rr}<=18,{R('fix_launch')},{R('fix_scale')})))+IF(A{rr}>=10,I{rr}*{R('varoh')},0)")
        F.cell(rr, 17, f"=O{rr}-B{rr}-P{rr}")
        F.cell(rr, 18, f"=IF(A{rr}=1,{R('capex_dev')},0)+IF(A{rr}=4,{R('capex_mvp')},0)+IF(A{rr}=10,{R('capex_launch')},0)")
        F.cell(rr, 19, f"=K{rr}*{R('wc')}")
        F.cell(rr, 20, f"=S{rr}" if m == 1 else f"=S{rr}-S{prev}")
        F.cell(rr, 21, f"=Q{rr}-R{rr}-T{rr}")
        F.cell(rr, 22, f"=U{rr}" if m == 1 else f"=V{prev}+U{rr}")
        F.cell(rr, 23, f"=IF(AND(Q{rr}>0,A{rr}>=10),A{rr},999)")
        F.cell(rr, 24, f"=IF(I{rr}=0,0,L{rr}/I{rr})")
    # yearly totals
    F.cell(42, 1, "Totals").font = BOLD
    for y in range(3):
        a, b = 4 + 12 * y, 15 + 12 * y
        F.cell(43 + y, 1, f"Year {y+1}")
        for cidx in (2, 3, 7, 9, 11, 12, 13, 15, 16, 17, 18, 21):
            F.cell(43 + y, cidx, f"=SUM({L(cidx)}{a}:{L(cidx)}{b})")

# ------------------------------------------------------------------ Summary
S = wb.create_sheet("Summary", 0)
S["A1"] = "Summary of 36-month scenarios (values computed by formulas in the Forecast sheets)"; S["A1"].font = BOLD
S.append([])
S.append(["Metric"] + SCEN)
for c in range(1, 5):
    S.cell(3, c).font = BOLD; S.cell(3, c).fill = HDR
metrics = [
    ("Year 1 net revenue", "I43"), ("Year 2 net revenue", "I44"), ("Year 3 net revenue", "I45"),
    ("Year 1 EBITDA", "Q43"), ("Year 2 EBITDA", "Q44"), ("Year 3 EBITDA", "Q45"),
    ("Month 36 net revenue", "I39"), ("Month 36 EBITDA", "Q39"), ("Month 36 active customers", "E39"),
    ("Month 36 meals per day", "H39"), ("Month 36 gross margin %", "X39"),
    ("Cumulative marketing spend (36m)", None), ("Peak funding need (lowest cumulative cash)", None),
    ("First month with positive EBITDA (999 = not within 36m)", None), ("Cumulative cash at month 36", "V39"),
]
for i, (name, cell) in enumerate(metrics):
    rr = 4 + i
    S.cell(rr, 1, name)
    for j, s in enumerate(SCEN):
        sh = f"Forecast_{s}"
        if cell:
            f = f"='{sh}'!{cell}"
        elif name.startswith("Cumulative marketing"):
            f = f"=SUM('{sh}'!B4:B39)"
        elif name.startswith("Peak"):
            f = f"=MIN('{sh}'!V4:V39)"
        else:
            f = f"=MIN('{sh}'!W4:W39)"
        S.cell(rr, 2 + j, f)
S.column_dimensions["A"].width = 58
for c in "BCD": S.column_dimensions[c].width = 16

# ------------------------------------------------------------------ Milestones
M = wb.create_sheet("Milestones")
M["A1"] = "What it takes to reach revenue milestones (Base assumptions)"; M["A1"].font = BOLD
hdr = ["Milestone", "Net revenue / month", "Meals / month", "Meals / day", "Active customers (retained-equivalent)",
       "New customers needed / month just to replace churn", "Monthly marketing to replace churn", "Customers/day @1.5 meals"]
for j, h in enumerate(hdr):
    M.cell(3, 1 + j, h).font = BOLD; M.cell(3, 1 + j).fill = HDR; M.column_dimensions[L(1 + j)].width = 22
ms = [("EUR 100k / month", 100000), ("EUR 500k / month", 500000), ("EUR 1M / month", 1000000),
      ("EUR 10M / year", 10000000 / 12), ("EUR 50M / year", 50000000 / 12)]
D = lambda k: f"Assumptions!$D${KEY[k]}"
for i, (n, v) in enumerate(ms):
    rr = 4 + i
    M.cell(rr, 1, n); M.cell(rr, 2, v)
    M.cell(rr, 3, f"=B{rr}/({D('list_price')}*(1-{D('discount')})/(1+{D('vat')}))")
    M.cell(rr, 4, f"=C{rr}/30.4")
    M.cell(rr, 5, f"=C{rr}/({D('boxes_ret')}*{D('meals_box')})")
    M.cell(rr, 6, f"=E{rr}*{D('churn')}/(1-{D('first_churn')})")
    M.cell(rr, 7, f"=F{rr}*{D('cac')}*(1-{D('organic')})")
    M.cell(rr, 8, f"=D{rr}/1.5")

wb.save("financial_model.xlsx")
print("saved")
