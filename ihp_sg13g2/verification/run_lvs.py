#!/usr/bin/env python3
"""Run the public IHP SG13G2 LVS deck through PlainAnalog pa-verify."""
from __future__ import annotations
import argparse, os, shutil, subprocess, sys
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--private-pdk", type=Path, default=None)
    ap.add_argument("--gds", type=Path, default=Path("verification/samples/sg13_lv_nmos/sg13_lv_nmos.gds"))
    ap.add_argument("--schematic", type=Path, default=Path("verification/samples/sg13_lv_nmos/sg13_lv_nmos.cdl"))
    ap.add_argument("--top", default="sg13_lv_nmos")
    ap.add_argument("--report", type=Path, default=None)
    ap.add_argument("--extracted", type=Path, default=None)
    args = ap.parse_args()
    pdk = args.private_pdk or (Path(os.environ["PLAIN_ANALOG_PRIVATE_PDK_HOME"]) / "ihp_sg13g2")
    deck = pdk / "libs.tech" / "klayout" / "tech" / "lvs" / "sg13g2.lvs"
    exe = shutil.which("pa-verify") or shutil.which("pa-verify.exe")
    if not exe:
        raise SystemExit("pa-verify is not on PATH")
    cmd = [exe, "lvs", "--pdk", str(pdk), "--gds", str(args.gds), "--schematic", str(args.schematic), "--top", args.top, "--deck", str(deck), "--json"]
    if args.report:
        cmd += ["--report", str(args.report)]
    if args.extracted:
        cmd += ["--extracted", str(args.extracted)]
    result = subprocess.run(cmd, text=True)
    return result.returncode

if __name__ == "__main__":
    sys.exit(main())
