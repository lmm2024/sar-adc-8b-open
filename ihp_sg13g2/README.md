# IHP SG13G2 PlainAnalog pack

This pack follows the PlainAnalog PDK workflow for the public IHP SG13G2 Open PDK at commit `84374023ee8b4b126bebbba67fcbada0a9c0ff0b`.

## Included in the installable pack

- all 32 public IHP ngspice model libraries and the 84-cell standard-cell SPICE view
- 34 extracted public subcircuit interfaces in `devices.csv`
- RNL 0.4 symbol declarations and catalog for all 34 interfaces
- family-aware parameter callbacks for MOS, resistor, capacitor, diode, BJT and IO interfaces
- native Laylark cells for LV/HV MOS, PolyRes, MIM, diode, M1-M2 via and PTAP
- official IHP DRC, LVS and PEX entry points
- a full upstream inventory covering KLayout, Magic, Netgen, GDSFactory, OpenEMS, IO, SRAM, standard-cell and primitive trees

## Reproducing the full upstream tree

The complete public IHP source is intentionally resolved from its pinned upstream commit. Run:

```text
python -B scripts/fetch_upstream.py .plain-analog/ihp_sg13g2
```

The generated directory is the source for `PLAIN_ANALOG_PRIVATE_PDK_HOME` and contains the official decks, PCells, GDS, LEF, CDL, Liberty and extraction data. `UPSTREAM_INVENTORY.json` records the exact tree scope and local counts used for this conversion.

## Local checks

```text
python -B pdk.py check ihp_sg13g2 --tools --hashes --json
python -B frontend/callbacks/callback.py verify
python -B tests/ngspice_smoke.py --pack . --ngspice <ngspice.exe> --osdi-dir <osdi-dir> --corner tt
python -B tests/ngspice_smoke.py --pack . --ngspice <ngspice.exe> --osdi-dir <osdi-dir> --corner ss
python -B tests/ngspice_smoke.py --pack . --ngspice <ngspice.exe> --osdi-dir <osdi-dir> --corner ff
python -B verification/run_drc.py --private-pdk <ihp-root>
python -B verification/run_lvs.py --private-pdk <ihp-root>
```

The native sample is a clean DRC and Laylark full-replay fixture. The official LVS fixture is the upstream LV NMOS sample. Device-specific official LVS and extraction runs use the fetched pinned upstream tree.
