"""Recalculate the IB-aangifte invulhulp 2026 in LibreOffice and compare with an independent Python computation.

    python test_ib.py
Checks: no formula errors; demo results match the reference; several edge cases (starter, loss, high income,
no hours criterion, carried-forward zelfstandigenaftrek) match the reference.
"""
import sys
import tempfile
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).parent))
from build_ib_helper import DEMO, build  # noqa: E402
from tax_reference import PARAMS, ahk, arbeidskorting, box1, kia  # noqa: E402
from test_workbook import ERRS, recalc  # noqa: E402

P = PARAMS["2026"]
fails = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def reference(d):
    km = d["km"] * P["km_tarief"]
    repr_ = max(max(0, d["repr"] - P["drempel_beperkt"]), d["repr"] * P["beperkt_pct"])
    winst = d["omzet"] - d["inkoop"] - d["afschr"] - (d["kosten"] + km + repr_) + d["finb"] - d["finl"] + d["bijt"]
    k = kia(d["inv"], "2026")
    wk = winst - k
    uren_ok = d["uren"] >= P["urencriterium"]
    starter = uren_ok and d["starter"] == "Ja"
    za_vol = P["zelfstandigenaftrek"] if uren_ok else 0
    za = za_vol if starter else min(za_vol, max(0, wk))
    sa = P["startersaftrek"] if starter else 0
    verr = min(d["nza"], max(0, wk - za - sa)) if uren_ok else 0
    oa = za + sa + verr
    na = wk - oa
    mkb = na * P["mkb_vrijstelling"]
    bel = na - mkb
    b1 = box1(bel, P)
    tas = P["tariefsaanpassing_pct"] * min(oa + max(0, mkb), max(0, bel + oa + max(0, mkb) - P["schijf2_grens"]))
    ib = max(0, b1 + tas - ahk(bel, P) - (arbeidskorting(bel, P) if bel > 0 else 0))
    zvw = min(max(0, bel), P["zvw_max"]) * P["zvw_pct"]
    bal = d.get("bal")
    vv = None
    if bal:
        ov = lambda i: sum(bal[x][i] for x in ("va", "vr", "vo", "lm")) - bal["ls"][i] - bal["ks"][i]
        vv = ov(1) - ov(0) + d["onttr"] - d["stort"]
    return {"winst": winst, "kia": k, "oa": oa, "nza_nieuw": za_vol - za, "mkb": mkb, "belastbaar": bel,
            "tas": tas, "ib": ib, "zvw": zvw, "vv": vv}


def values(path):
    wb = load_workbook(recalc(path), data_only=True)
    errs = [f"{ws.title}!{c.coordinate}" for ws in wb.worksheets for row in ws.iter_rows() for c in row
            if isinstance(c.value, str) and c.value.startswith(ERRS)]
    a = wb["Aangifte"]
    lab = {a[f"A{r}"].value: a[f"B{r}"].value for r in range(1, 120) if a[f"A{r}"].value}
    return wb, lab, errs


KEYS = {"winst": "Winst uit onderneming (fiscale winst)", "kia": "Kleinschaligheidsinvesteringsaftrek (KIA)",
        "oa": "Ondernemersaftrek totaal", "nza_nieuw": "Niet-gerealiseerde zelfstandigenaftrek 2026 (bewaar dit)",
        "mkb": "Mkb-winstvrijstelling (12,7%)", "belastbaar": "Belastbare winst uit onderneming",
        "tas": "Tariefsaanpassing aftrekposten", "ib": "Inkomstenbelasting na kortingen", "zvw": "Zvw-bijdrage"}


def compare(tag, lab, ref):
    for k, l in KEYS.items():
        check(abs((lab[l] or 0) - ref[k]) < 0.01, f"{tag}: {k} {lab[l]:.2f} == ref {ref[k]:.2f}")


def run_case(tag, overrides):
    d = dict(DEMO, **overrides)
    out = build(demo=True)
    wb = load_workbook(out)
    ws = wb["Invoer"]
    for r in range(1, 80):
        lab = ws[f"A{r}"].value
        for key, v in overrides.items():
            if lab and lab == LABELS.get(key):
                ws[f"B{r}"] = v
    tmp = Path(tempfile.mkdtemp()) / f"case-{tag}.xlsx"
    wb.save(tmp)
    _, lab, errs = values(tmp)
    check(not errs, f"{tag}: no formula errors {errs[:3]}")
    compare(tag, lab, reference(d))


from build_ib_helper import INPUTS_OA, INPUTS_WV  # noqa: E402
LABELS = {k: l for k, l, _ in INPUTS_WV + INPUTS_OA}


def main():
    for demo in (False, True):
        out = build(demo=demo)
        wb, lab, errs = values(out)
        check(not errs, f"{out.name}: no formula errors {errs[:5]}")
        if demo:
            ref = reference(DEMO)
            compare("demo", lab, ref)
            check(abs(lab["Winst volgens vermogensvergelijking"] - ref["vv"]) < 0.01, f"demo vermogensvergelijking {lab['Winst volgens vermogensvergelijking']:.2f}")
            check(abs(lab["Verschil met winst-en-verliesrekening"]) < 1, "demo balance reconciles with P&L")
            check(lab["Urencriterium gehaald?"] == "Ja", "demo hours criterion met")
    run_case("starter", {"starter": "Ja"})
    run_case("loss-no-starter", {"omzet": 9000, "inv": 0})
    run_case("loss-starter", {"omzet": 9000, "starter": "Ja"})
    run_case("high-income", {"omzet": 160000, "inv": 0})
    run_case("no-hours", {"uren": 900})
    run_case("carry-forward", {"nza": 700})
    run_case("repr-drempel", {"repr": 9000})
    run_case("kia-afbouw", {"inv": 150000})
    print(f"\n{len(fails)} failures" if fails else "\nALL PASS")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
