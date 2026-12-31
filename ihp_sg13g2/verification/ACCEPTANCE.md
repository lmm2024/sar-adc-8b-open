# IHP SG13G2 acceptance record

This record separates the PlainAnalog contract from the official upstream
implementation. A result is accepted only when the command exits with code 0.

## Pack contract

- `pdk.py check ihp_sg13g2 --tools --hashes --json`
- RNL 0.4 symbol check
- Laylark full build and replay of `backend/laylark/main.json`
- 34 device rows, 34 symbols and 103 logical pins
- callback verification for all device families

## Full upstream source

`scripts/verify_upstream.py` checks the fixed commit
`84374023ee8b4b126bebbba67fcbada0a9c0ff0b`, every inventory subtree, file
count, byte count, official PyCell entry points and the ngspice model tree.
The full source is mounted at `PLAIN_ANALOG_PRIVATE_PDK_HOME/ihp_sg13g2`.

## Executed local checks

- RNL 0.4 check passed with `C:\Users\asus\.plain-analog\bin\rnl.exe`.
- Laylark build and replay passed.
- Callback verification passed with 34 cells and 2 intentionally rejected
  out-of-range cases.
- ngspice TT, SS and FF smoke tests passed with exit code 0.
- IHP DRC passed 560 rules with zero violations.
- IHP LVS passed with 7 extracted and 7 schematic devices, 22 matched pins and
  zero mismatches.
- PlainAnalog RC PEX passed for the official LV NMOS fixture with 19 extracted
  nets and 6.1795 fF reported coupling/area capacitance.

## Coverage boundary

The catalog is deliberately truthful. `native_exact` contains reviewed native
LV CMOS cells. `native_generic` contains layer-correct reusable templates.
HV MOS, BJT, IO, bondpad, ESD, antenna and other complex official devices are
available through the verified upstream IHP PyCell and verification tree. They
are not claimed to be independently reimplemented Laylark PCells.
