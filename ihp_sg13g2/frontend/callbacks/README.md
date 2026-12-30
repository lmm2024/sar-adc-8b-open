# SG13G2 callbacks

This adapter provides a display-free Python callback for the first public
primitive set. It validates `sg13_lv_nmos` and `sg13_lv_pmos` against the IHP
SG13G2 CDF minimum and maximum values, including finger-width checks.

Run the portable verification with:

```text
python -B callback.py verify
```

The full upstream Tcl callback modules remain available under the external IHP
root for GUI/CNI integration. The PlainAnalog callback deliberately has no GUI
or KLayout dependency.