"""Display-free parameter validation for the public SG13G2 primitive interface."""
import argparse
import json

CELLS = {
    "sg13_lv_nmos": {"model": "sg13_lv_nmos", "w": 0.15, "l": 0.13, "nf": 1, "max_w": 10.0, "max_l": 10.0, "max_nf": 100},
    "sg13_lv_pmos": {"model": "sg13_lv_pmos", "w": 0.15, "l": 0.13, "nf": 1, "max_w": 10.0, "max_l": 10.0, "max_nf": 100},
}

def solve(cell, changes=()):
    if cell not in CELLS:
        raise ValueError("unknown SG13G2 callback cell: " + str(cell))
    values = dict(CELLS[cell])
    for key, raw in changes:
        if key not in ("w", "l", "nf"):
            raise ValueError("unsupported parameter: " + str(key))
        values[key] = int(raw) if key == "nf" else float(raw)
    if not (0.15 <= values["w"] <= values["max_w"]):
        raise ValueError("w outside SG13G2 LV range")
    if not (0.13 <= values["l"] <= values["max_l"]):
        raise ValueError("l outside SG13G2 LV range")
    if not (1 <= values["nf"] <= values["max_nf"]):
        raise ValueError("nf outside SG13G2 LV range")
    if values["w"] / values["nf"] < 0.15:
        raise ValueError("finger width below SG13G2 LV minimum")
    return {"status": "ok", "result": {"cell": cell, "values": values, "warnings": []}}

def verify():
    checks = [solve(c, (("w", 0.6), ("l", 0.13), ("nf", 1))) for c in CELLS]
    try:
        solve("sg13_lv_nmos", (("l", 0.1),))
    except ValueError:
        rejected = 1
    else:
        rejected = 0
    if rejected != 1:
        raise RuntimeError("boundary rejection test failed")
    return {"status": "ok", "result": {"cells": len(checks), "rejected_cases": rejected}}

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("solve")
    p.add_argument("--cell", required=True)
    p.add_argument("--w", type=float)
    p.add_argument("--l", type=float)
    p.add_argument("--nf", type=int)
    p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    sub.add_parser("verify")
    args = parser.parse_args()
    try:
        if args.command == "verify":
            out = verify()
        else:
            changes = [(k, v) for k, v in (("w", args.w), ("l", args.l), ("nf", args.nf)) if v is not None]
            for item in args.set:
                if "=" not in item:
                    raise ValueError("expected --set KEY=VALUE")
                key, raw = item.split("=", 1)
                changes.append((key, raw))
            out = solve(args.cell, changes)
    except (ValueError, RuntimeError) as exc:
        out = {"status": "error", "error": str(exc)}
    print(json.dumps(out, sort_keys=True))
    return 0 if out["status"] == "ok" else 1

if __name__ == "__main__":
    raise SystemExit(main())
