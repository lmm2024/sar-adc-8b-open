#!/usr/bin/env python3
"""Run the local IHP SG13G2 LV MOS ngspice smoke test."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--ngspice", type=Path, default=Path(os.environ.get("NGSPICE_EXE", "ngspice")))
    ap.add_argument("--osdi-dir", type=Path, default=(Path(os.environ["NGSPICE_OSDI_DIR"]) if os.environ.get("NGSPICE_OSDI_DIR") else None))
    ap.add_argument("--upstream-root", type=Path, default=(Path(os.environ["IHP_SG13G2_ROOT"]) if os.environ.get("IHP_SG13G2_ROOT") else None))
    ap.add_argument("--corner", choices=("tt", "ss", "ff"), default="tt")
    args = ap.parse_args()
    pack = args.pack.resolve()
    upstream_root = args.upstream_root.resolve() if args.upstream_root is not None else None
    model_src = (upstream_root / "libs.tech" / "ngspice" / "models") if upstream_root else (pack / "frontend" / "models" / "libs.tech" / "ngspice" / "models" if (pack / "frontend" / "models" / "libs.tech" / "ngspice" / "models").is_dir() else pack / "frontend" / "models")
    osdi_dir = args.osdi_dir.resolve() if args.osdi_dir is not None else None
    if osdi_dir is None or not (osdi_dir / "psp103.osdi").is_file() or not (osdi_dir / "psp103_nqs.osdi").is_file():
        raise SystemExit("NGSPICE_OSDI_DIR must contain psp103.osdi and psp103_nqs.osdi")
    if not args.ngspice.is_file():
        raise SystemExit(f"ngspice executable not found: {args.ngspice}")
    with tempfile.TemporaryDirectory(prefix="ihp_sg13g2_smoke_") as td:
        run = Path(td)
        for name in (
            "cornerMOSlv.lib",
            "sg13g2_moslv_mod.lib",
            "sg13g2_moslv_parm.lib",
            "sg13g2_moslv_mismatch.lib",
            "sg13g2_moslv_mod_mismatch.lib",
            "sg13g2_moslv_stat.lib",
        ):
            shutil.copy2(model_src / name, run / name)
        shutil.copy2(osdi_dir / "psp103.osdi", run / "psp103.osdi")
        shutil.copy2(osdi_dir / "psp103_nqs.osdi", run / "psp103_nqs.osdi")
        netlist = run / "smoke.cir"
        netlist.write_text(f""".title IHP SG13G2 ngspice smoke {args.corner}\n.lib cornerMOSlv.lib mos_{args.corner}\nVDD vdd 0 1.2\nVIN in 0 PULSE(0 1.2 0 10p 10p 0.5n 1n)\nXN out in 0 0 sg13_lv_nmos w=0.64u l=0.13u\nXP out in vdd vdd sg13_lv_pmos w=1.28u l=0.13u\nCload out 0 10f\n.tran 1p 2n\n.control\npre_osdi psp103.osdi\npre_osdi psp103_nqs.osdi\nrun\nmeas tran out_max MAX v(out)\nmeas tran out_min MIN v(out)\nwrite ihp_sg13g2_smoke.raw v(in) v(out)\nquit\n.endc\n.end\n""", encoding="ascii")
        proc = subprocess.run([str(args.ngspice), "-b", str(netlist)], cwd=run, text=True, capture_output=True)
        output = proc.stdout + proc.stderr
        bad = [line for line in output.splitlines() if any(x in line.lower() for x in ("error", "fatal", "unknown model", "warning:"))]
        result = {"schema": "ihp-sg13g2-ngspice-smoke/1", "corner": args.corner, "exit_code": proc.returncode, "ok": proc.returncode == 0 and not bad, "measurements": [line.strip() for line in output.splitlines() if line.strip().startswith(("out_max", "out_min"))], "diagnostics": bad}
        print(json.dumps(result, indent=2))
        return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())



