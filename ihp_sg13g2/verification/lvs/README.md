# IHP SG13G2 LVS adapter

`verification/run_lvs.py` runs the public IHP KLayout/Netgen LVS deck without a
GUI. The tracked public `sg13_lv_nmos` fixture matches its CDL with seven
MOS devices, 22 pins and zero mismatches.

```powershell
python verification/run_lvs.py --private-pdk C:\path\to\ihp_sg13g2
```
