# SG13G2 model overlay

This directory contains the complete public ngspice model library set copied from IHP SG13G2 commit `84374023ee8b4b126bebbba67fcbada0a9c0ff0b`. `device_families.json` and the root `devices.csv` are generated from every unique `.subckt` header. The nested `libs.tech/ngspice/models` path is the canonical source layout. The six LV MOS files are also mirrored at this directory root for compatibility with older smoke scripts.
