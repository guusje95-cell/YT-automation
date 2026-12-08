"""Weekly check: are the tax parameters in product/params.json still what the Belastingdienst publishes?

    python params_check.py     # exit 1 (CI fails -> GitHub emails the owner) if a published figure changed

It fetches the official pages and checks every figure we use appears there, formatted the Dutch way.
When it fails: update params.json, rebuild workbook + site, upload the new file to Gumroad and send buyers
the free update (sales/support_macros.md -> Bug report flow).
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

P = json.loads((Path(__file__).parents[1] / "product" / "params.json").read_text())["years"]
PAGES = {
    "2027": ("https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-tarieven-en-heffingskortingen",
             ["schijf1_grens", "schijf1_tarief", "schijf2_grens", "schijf2_tarief", "schijf3_tarief", "ahk_max", "ahk_start", "ahk_pct",
              "ak_b1", "ak_p1", "ak_b2", "ak_base2", "ak_p2", "ak_b3", "ak_base3", "ak_p3", "ak_max", "ak_p4"]),
    "2026": ("https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen",
             ["ahk_max", "ahk_start", "ahk_pct", "ak_b1", "ak_p1", "ak_b2", "ak_base2", "ak_p2", "ak_b3", "ak_base3", "ak_p3", "ak_max", "ak_p4"]),
    "kia": ("https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/veranderingen-inkomstenbelasting-2026/investeringsaftrek-2026/kleinschaligheidsinvesteringsaftrek-2026",
            ["kia_b1", "kia_fixed", "kia_b2", "kia_max", "kia_afbouw"]),
    "tas": ("https://www.belastingdienst.nl/wps/wcm/connect/nl/aftrek-en-kortingen/content/afbouw-tarief-aftrekposten-bij-hoog-inkomen",
            ["tariefsaanpassing_pct"]),
    "drempel": ("https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/veranderingen-inkomstenbelasting-2026/drempel-beperkt-aftrekbare-kosten-2026",
                ["drempel_beperkt", "beperkt_pct"]),
    "za": ("https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/veranderingen-inkomstenbelasting-2026/ondernemersaftrek-2026/zelfstandigenaftrek-2026",
           ["zelfstandigenaftrek"]),
    "mkb": ("https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/inkomstenbelasting/veranderingen-inkomstenbelasting-2026/mkb-winstvrijstelling-2026",
            ["mkb_vrijstelling"]),
    "rente": ("https://www.rijksoverheid.nl/themas/economie/bescherming-van-consumenten/vraag-en-antwoord/schulden/hoogte-wettelijke-rente",
              ["rente_consument", "rente_handel"]),
}


def nl(key, v):
    if key == "kia_afbouw":
        return f"{v * 100:.2f}".replace(".", ",") + "%"
    if key.startswith("rente"):
        return (f"{v * 100:.1f}".rstrip("0").rstrip(".")).replace(".", ",") + "%"
    if key.endswith(("tarief", "pct", "vrijstelling")) or key.startswith("ak_p"):
        s = f"{v * 100:.3f}".rstrip("0").rstrip(".")
        if key.startswith("schijf"):
            s = f"{v * 100:.2f}"
        return s.replace(".", ",") + "%"
    return f"{int(v):,}".replace(",", ".")


def main():
    missing = []
    for year, (url, keys) in PAGES.items():
        pyear = year if year in P else "2026"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (params-check)"})
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
        text = re.sub(r"<[^>]+>|&nbsp;|\s+", " ", html).replace("\xa0", " ")
        for k in keys:
            needle = nl(k, P[pyear][k])
            variants = {needle, needle.replace("%", " %"), needle.rstrip("%"), needle.replace(",", ".")}  # the site itself sometimes uses a dot
            if not any(x in text for x in variants):
                missing.append(f"{year} {k}={needle} not found on {url}")
    print("\n".join(missing) or "OK: all checked parameters still published")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
