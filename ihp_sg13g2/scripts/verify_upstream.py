#!/usr/bin/env python3
"""Verify the complete pinned IHP SG13G2 source tree mounted for this pack.

The PlainAnalog repository keeps the adapter contract in Git and resolves the
large public IHP source tree out of tree.  This check makes that boundary
explicit.  It validates every inventory subtree, its file count and byte count,
and the PCell, model and verification entry points required by the pack.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


REQUIRED = (
    "libs.tech/ngspice",
    "libs.tech/klayout/python/sg13g2_pycell_lib",
    "libs.tech/klayout/tech",
    "libs.tech/magic",
    "libs.tech/netgen",
    "libs.tech/gdsfactory",
    "libs.tech/openems",
    "libs.ref/sg13g2_stdcell",
    "libs.ref/sg13g2_io",
    "libs.ref/sg13g2_sram",
    "libs.ref/sg13g2_pr",
    "libs.qa",
)


def _inventory_path() -> Path:
    return Path(__file__).resolve().parents[1] / "UPSTREAM_INVENTORY.json"


def _resolve_root(arg: Path | None) -> Path:
    if arg is not None:
        return arg.expanduser().resolve()
    env = os.environ.get("PLAIN_ANALOG_PRIVATE_PDK_HOME")
    if env:
        return (Path(env) / "ihp_sg13g2").resolve()
    raise SystemExit("pass the IHP root or set PLAIN_ANALOG_PRIVATE_PDK_HOME")


def verify(root: Path) -> dict:
    inventory = json.loads(_inventory_path().read_text(encoding="utf-8"))
    errors: list[str] = []
    checked: list[dict] = []

    if inventory.get("commit") != "84374023ee8b4b126bebbba67fcbada0a9c0ff0b":
        errors.append("UPSTREAM_INVENTORY.json does not pin the expected IHP commit")
    if not root.is_dir():
        errors.append(f"IHP root does not exist: {root}")
        return {"schema": "plain-analog-upstream-verify/1", "ok": False, "root": str(root), "errors": errors}

    for entry in inventory.get("tree", []):
        rel = entry["path"]
        path = root / Path(rel)
        files = list(path.rglob("*")) if path.is_dir() else []
        files = [p for p in files if p.is_file()]
        count = len(files)
        total = sum(p.stat().st_size for p in files)
        item = {"path": rel, "exists": path.is_dir(), "files": count, "bytes": total}
        checked.append(item)
        if not path.is_dir():
            errors.append(f"missing inventory subtree: {rel}")
        elif count != entry["files"] or total != entry["bytes"]:
            errors.append(
                f"inventory mismatch for {rel}: expected {entry['files']} files/{entry['bytes']} bytes, "
                f"got {count} files/{total} bytes"
            )

    for rel in REQUIRED:
        if not (root / Path(rel)).exists():
            errors.append(f"missing required upstream entry: {rel}")

    pcell = root / "libs.tech/klayout/python/sg13g2_pycell_lib/ihp"
    for name in ("nmos_code.py", "pmos_code.py", "nmosHV_code.py", "pmosHV_code.py", "npn13G2_code.py", "cmim_code.py", "bondpad_code.py"):
        if not (pcell / name).is_file():
            errors.append(f"missing official PCell source: {name}")
    model_dir = root / "libs.tech/ngspice/models"
    if not any(model_dir.glob("*.lib")):
        errors.append("no IHP ngspice model libraries found")
    return {
        "schema": "plain-analog-upstream-verify/1",
        "ok": not errors,
        "root": str(root),
        "commit": inventory.get("commit"),
        "checked": checked,
        "errors": errors,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", type=Path)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    result = verify(_resolve_root(args.root))
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
