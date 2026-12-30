# IHP SG13G2 PEX adapter

`stack.json` is a nominal BEOL RC stack for the SG13G2 routing layers. The
values are transcribed from the IHP-authored technology LEF used by the public
OpenROAD IHP platform. The exact source file is tracked beside the stack and
its SHA-256 is recorded in the JSON. This gives PlainAnalog tools a reproducible
RC input while the upstream Magic, KLayout LVS and OpenRCX decks remain
available in the full overlay.

The stack covers Metal1 through Metal5, TopMetal1 and TopMetal2, all seven via
levels, sheet resistance, area capacitance and fringe coupling. Device-specific
junction and poly extraction remains delegated to the upstream IHP decks.
