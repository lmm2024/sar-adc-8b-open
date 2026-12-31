# IHP SG13G2 PlainAnalog pack

This pack follows the PlainAnalog PDK workflow for the public IHP SG13G2 Open PDK at commit `84374023ee8b4b126bebbba67fcbada0a9c0ff0b`.

## What is delivered

- all public IHP ngspice model libraries and the SG13G2 standard-cell SPICE view
- 34 extracted public subcircuit interfaces with terminal order preserved in `devices.csv`
- RNL 0.4 symbols and catalog for all 34 interfaces
- family-aware Python callbacks with strict geometry checks
- reviewed native Laylark cells for LV CMOS, M1-M2 via, PTAP, and layer-correct passive/diode templates
- official IHP DRC, LVS and PEX entry points
- deterministic resolution of the complete public IHP source tree, including official KLayout PyCells, IO, SRAM, standard-cell, Magic, Netgen, OpenEMS and QA data

The native Laylark catalog is intentionally explicit. Only cells listed under `native_exact` are represented as exact reviewed native generators. Generic templates are listed under `native_generic`. HV MOS, BJT, IO, bondpad, ESD, antenna, and the remaining complex devices resolve to the pinned official IHP implementation through the external PDK root. They are not relabeled as native Laylark cells.

## Obtain and verify the complete upstream tree

Keep the large public source tree outside Git under the PlainAnalog private-PDK root:

```powershell
$env:PLAIN_ANALOG_PRIVATE_PDK_HOME = 'E:\path\to\plain-analog-private\pdks'
python -B scripts/fetch_upstream.py "$env:PLAIN_ANALOG_PRIVATE_PDK_HOME\ihp_sg13g2"
python -B scripts/verify_upstream.py "$env:PLAIN_ANALOG_PRIVATE_PDK_HOME\ihp_sg13g2" --json
```

`verify_upstream.py` checks the pinned commit, every inventory subtree, file count, byte count, the official PyCell entry points and the model directory. This is the acceptance gate for the full public IHP source tree. It does not silently accept a partial checkout.

## Local checks

Use the RNL and Laylark binaries from the same PlainAnalog prefix. An older RNL 0.5.x on `PATH` cannot parse RNL 0.4.

```powershell
$env:RNL_CLI = "$env:PLAIN_ANALOG_HOME\bin\rnl.exe"
python -B ..\pdk.py check ihp_sg13g2 --tools --hashes --json
python -B frontend/callbacks/callback.py verify
python -B scripts/verify_upstream.py "$env:PLAIN_ANALOG_PRIVATE_PDK_HOME\ihp_sg13g2" --json
python -B tests/ngspice_smoke.py --pack . --ngspice <ngspice.exe> --osdi-dir <osdi-dir> --corner tt
python -B tests/ngspice_smoke.py --pack . --ngspice <ngspice.exe> --osdi-dir <osdi-dir> --corner ss
python -B tests/ngspice_smoke.py --pack . --ngspice <ngspice.exe> --osdi-dir <osdi-dir> --corner ff
python -B verification/run_drc.py --private-pdk "$env:PLAIN_ANALOG_PRIVATE_PDK_HOME\ihp_sg13g2"
python -B verification/run_lvs.py --private-pdk "$env:PLAIN_ANALOG_PRIVATE_PDK_HOME\ihp_sg13g2"
```

The native sample is a clean DRC and Laylark full-replay fixture. Official device-family PCells and the full official verification decks are supplied by the verified pinned upstream tree.
