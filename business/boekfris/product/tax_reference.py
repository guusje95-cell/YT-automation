"""Reference implementation of the Boekfris tax-reserve estimate.

Used to test the spreadsheet formulas and mirrored in site/assets/calc.js.
Simplifications (also stated in the product): only income from one sole
proprietorship, under AOW age, no partner allocation, no investeringsaftrek,
no fiscale oudedagsreserve. It is an estimate for setting money aside, not a
tax return.
"""
import json
from pathlib import Path

PARAMS = json.loads((Path(__file__).parent / "params.json").read_text())["years"]


def box1(income, p):
    b = max(0.0, income)
    return (min(b, p["schijf1_grens"]) * p["schijf1_tarief"]
            + max(0.0, min(b, p["schijf2_grens"]) - p["schijf1_grens"]) * p["schijf2_tarief"]
            + max(0.0, b - p["schijf2_grens"]) * p["schijf3_tarief"])


def ahk(income, p):
    return max(0.0, p["ahk_max"] - max(0.0, income - p["ahk_start"]) * p["ahk_pct"])


def arbeidskorting(a, p):
    a = max(0.0, a)
    if a <= p["ak_b1"]:
        return a * p["ak_p1"]
    if a <= p["ak_b2"]:
        return p["ak_base2"] + (a - p["ak_b1"]) * p["ak_p2"]
    if a <= p["ak_b3"]:
        return p["ak_base3"] + (a - p["ak_b2"]) * p["ak_p3"]
    return max(0.0, p["ak_max"] - (a - p["ak_b3"]) * p["ak_p4"])


def kia(investering, year="2027"):
    p = PARAMS[str(year)]
    i = investering
    if i < p["kia_min"]:
        return 0.0
    if i <= p["kia_b1"]:
        return i * p["kia_pct"]
    if i <= p["kia_b2"]:
        return float(p["kia_fixed"])
    if i <= p["kia_max"]:
        return max(0.0, p["kia_fixed"] - (i - p["kia_b2"]) * p["kia_afbouw"])
    return 0.0


def incassokosten(h):
    k = (0.15 * min(h, 2500) + 0.10 * max(0, min(h, 5000) - 2500) + 0.05 * max(0, min(h, 10000) - 5000)
         + 0.01 * max(0, min(h, 200000) - 10000) + 0.005 * max(0, h - 200000))
    return max(40.0, min(6775.0, k))


def reserve(winst, year="2027", urencriterium=True, starter=False, kia_bedrag=0.0):
    p = PARAMS[str(year)]
    winst = winst - kia_bedrag
    za = p["zelfstandigenaftrek"] if urencriterium else 0
    sa = p["startersaftrek"] if (urencriterium and starter) else 0
    na = max(0.0, winst - za - sa)
    mkb = na * p["mkb_vrijstelling"]
    belastbaar = na - mkb
    ib = box1(belastbaar, p)
    k_ahk = ahk(belastbaar, p)
    k_ak = arbeidskorting(belastbaar, p)
    ib_netto = max(0.0, ib - k_ahk - k_ak)
    zvw = min(belastbaar, p["zvw_max"]) * p["zvw_pct"]
    return {"ondernemersaftrek": za + sa, "mkb": mkb, "belastbaar": belastbaar,
            "ib_bruto": ib, "ahk": k_ahk, "ak": k_ak, "ib_netto": ib_netto,
            "zvw": zvw, "totaal": ib_netto + zvw}


if __name__ == "__main__":
    for w in (20000, 45000, 70000, 120000):
        r = reserve(w)
        print(w, {k: round(v) for k, v in r.items()})
