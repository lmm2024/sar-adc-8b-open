# SG13G2 callbacks

`callback.py` is display-free and reads the generated `devices.csv`. It validates every public interface by family. LV and HV MOS enforce the public geometry ranges. Passive, diode, BJT and IO families validate positive geometry or multiplicity parameters and preserve the upstream model name.
