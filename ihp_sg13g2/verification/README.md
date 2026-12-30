# Verification entry points

The authoritative IHP decks stay in the fixed upstream tree and are selected by the two display-free runners in this directory. Set `PLAIN_ANALOG_PRIVATE_PDK_HOME` to the directory containing `ihp_sg13g2`, or pass `--private-pdk` explicitly.

```powershell
python verification/run_drc.py --private-pdk C:\path\to\ihp_sg13g2
python verification/run_lvs.py --private-pdk C:\path\to\ihp_sg13g2
```

The DRC case uses the native Laylark fixture and the public 560-rule IHP deck. The LVS case is the public IHP LV NMOS extraction fixture and its matching CDL. Both are reproducible with `pa-verify` and do not require a GUI.
