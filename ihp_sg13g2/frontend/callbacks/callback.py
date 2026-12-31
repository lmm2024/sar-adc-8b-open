"""Display-free parameter validation for every public SG13G2 subcircuit interface."""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEVICES = ROOT / "devices.csv"
CELLS = {}
with DEVICES.open(newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        CELLS[row["cell"]] = row

FAMILY_DEFAULTS = {
    "mos_lv": {"w": 0.6, "l": 0.13, "nf": 1, "min_w": 0.15, "min_l": 0.13, "max_w": 10.0, "max_l": 10.0, "max_nf": 100},
    "mos_hv": {"w": 0.6, "l": 0.45, "nf": 1, "min_w": 0.30, "min_l": 0.45, "max_w": 20.0, "max_l": 20.0, "max_nf": 100},
    "resistor": {"r": 1000.0, "l": 1.0, "w": 1.0, "min_l": 0.5, "min_w": 0.5},
    "capacitor": {"c": 1e-12, "area": 1.0, "min_area": 0.01},
    "diode": {"area": 1.0, "perimeter": 4.0, "min_area": 0.01},
    "bjt": {"area": 1.0, "m": 1, "min_area": 0.01},
    "io": {"area": 1.0, "m": 1, "min_area": 0.01},
    "utility": {},
}

def _number(raw):
    try:
        return float(raw)
    except (TypeError, ValueError):
        raise ValueError("parameter must be numeric: " + str(raw))

def solve(cell, changes=()):
    if cell not in CELLS:
        raise ValueError("unknown SG13G2 device: " + str(cell))
    row = CELLS[cell]
    family = row["family"]
    values = dict(FAMILY_DEFAULTS.get(family, {}))
    values["model"] = row["model"]
    for key, raw in changes:
        if key == "nf" or key == "m":
            value = int(float(raw))
        else:
            value = _number(raw)
        if key not in values and key not in ("w", "l", "nf", "r", "c", "area", "perimeter", "m"):
            raise ValueError("unsupported parameter for " + family + ": " + str(key))
        values[key] = value
    if family.startswith("mos_"):
        if not (values["min_w"] <= values["w"] <= values["max_w"]): raise ValueError("w outside SG13G2 " + family + " range")
        if not (values["min_l"] <= values["l"] <= values["max_l"]): raise ValueError("l outside SG13G2 " + family + " range")
        if not (1 <= values["nf"] <= values["max_nf"]): raise ValueError("nf outside SG13G2 " + family + " range")
        if values["w"] / values["nf"] < values["min_w"]: raise ValueError("finger width below SG13G2 minimum")
    elif family in ("resistor",):
        if values["l"] < values["min_l"] or values["w"] < values["min_w"]: raise ValueError("resistor geometry below SG13G2 minimum")
        if values.get("r", 1) <= 0: raise ValueError("resistance must be positive")
    elif family in ("capacitor", "diode", "bjt", "io"):
        if values.get("area", 1) < values["min_area"]: raise ValueError(family + " area below SG13G2 minimum")
    return {"status": "ok", "result": {"cell": cell, "family": family, "values": values, "terminals": row["terminal_order"].split(), "warnings": []}}

def verify():
    checks = [solve(cell) for cell in CELLS]
    rejected = 0
    for cell, row in CELLS.items():
        if row["family"] == "mos_lv":
            try: solve(cell, (("l", 0.1),))
            except ValueError: rejected += 1
    return {"status": "ok", "result": {"cells": len(checks), "families": sorted({r["family"] for r in CELLS.values()}), "rejected_cases": rejected}}

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("solve"); p.add_argument("--cell", required=True); p.add_argument("--w", type=float); p.add_argument("--l", type=float); p.add_argument("--nf", type=int); p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    sub.add_parser("verify")
    args = parser.parse_args()
    try:
        if args.command == "verify": out = verify()
        else:
            changes = [(k,v) for k,v in (("w",args.w),("l",args.l),("nf",args.nf)) if v is not None]
            for item in args.set:
                if "=" not in item: raise ValueError("expected --set KEY=VALUE")
                changes.append(tuple(item.split("=",1)))
            out = solve(args.cell, changes)
    except (ValueError, RuntimeError) as exc: out = {"status":"error","error":str(exc)}
    print(json.dumps(out, sort_keys=True)); return 0 if out["status"] == "ok" else 1
if __name__ == "__main__": raise SystemExit(main())
