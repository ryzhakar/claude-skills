"""Derive the figures of the lineup examples in orchestration-economics from the table that lineup_table.py printed. Usage: lineup_figures.py TABLE.txt"""
import re
import sys
from pathlib import Path
V = {}
for line in Path(sys.argv[1]).read_text().splitlines():
    m = re.match(r"Claude (\w+) [\d.]+ \((\w+).*?tb41 ([\d.]+) speed ([\d.]+) ii\$ ([\d.]+) iitok (\d+)", line)
    if m: V[m[1].lower(), m[2].lower()] = dict(cap=float(m[3]), speed=float(m[4]), usd=float(m[5]), tok=int(m[6]))
for (model, effort), v in V.items():
    v["min"] = v["tok"] / v["speed"] / 60
    print(f"{model:7}{effort:7} cap {v['cap']:.3f} tokens {v['tok']:>7,} usd {v['usd']:>5.2f} min {v['min']:>4.1f} usd/right {v['usd']/v['cap']:>6.2f} yield/100k {v['cap']/v['tok']*1e5:.2f}")
def unit(v, check, rework): return (v["usd"] + check + (1 - v["cap"]) * rework) / v["cap"]
for model in ("haiku", "sonnet", "opus", "fable"):
    l, h, x = (V[model, e] for e in ("low", "high", "max"))
    print(model, "high-low", round(h["cap"]-l["cap"], 3), "usd x", round(h["usd"]/l["usd"], 2), "min x", round(h["min"]/l["min"], 2), "| max-high", round(x["cap"]-h["cap"], 3), "usd x", round(x["usd"]/h["usd"], 2), "min x", round(x["min"]/h["min"], 2))
for check, rework in ((0, 0), (6, 5)):
    print("check", check, "rework", rework, {f"{m} {e}": round(unit(V[m, e], check, rework), 2) for m in ("sonnet", "opus") for e in ("low", "high", "max")})
