#!/usr/bin/env python3
"""Run the public IHP SG13G2 DRC deck through PlainAnalog pa-verify."""
from __future__ import annotations
import argparse, os, shutil, subprocess, sys
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--private-pdk", type=Path, default=None)
    ap.add_argument("--gds", type=Path, default=Path("backend/samples/main.gds"))
    ap.add_argument("--top", default="devices")
    ap.add_argument("--report", type=Path, default=None)
    args = ap.parse_args()
    pdk = args.private_pdk or (Path(os.environ["PLAIN_ANALOG_PRIVATE_PDK_HOME"]) / "ihp_sg13g2")
    deck = pdk / "libs.tech" / "klayout" / "tech" / "drc" / "ihp-sg13g2.drc"
    exe = shutil.which("pa-verify") or shutil.which("pa-verify.exe")
    if not exe:
        raise SystemExit("pa-verify is not on PATH")
    cmd = [exe, "drc", "--pdk", str(pdk), "--gds", str(args.gds), "--top", args.top, "--deck", str(deck), "--json"]
    if args.report:
        cmd += ["--report", str(args.report)]
    result = subprocess.run(cmd, text=True)
    return result.returncode

if __name__ == "__main__":
    sys.exit(main())
