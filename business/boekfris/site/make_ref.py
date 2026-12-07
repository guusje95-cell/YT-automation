"""Writes the Python reference values that test_site.mjs compares the JavaScript calculators against.
    python make_ref.py > ref.json && node test_site.mjs ref.json"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "product"))
from tax_reference import reserve
print(json.dumps({f"{w}_{y}_{u}_{s}": round(reserve(w, y, u, s)["totaal"], 2)
                  for w in (15000, 45000, 90000) for y in ("2026", "2027") for u in (True, False) for s in (True, False)}))
