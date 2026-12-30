# SG13G2 Laylark technology

This adapter contains a first native SG13G2 Laylark implementation in
`backend/laylark/native/ihp_sg13g2.lyk`. The implementation uses the public IHP
GDS layer map and provides LV NMOS, LV PMOS and an M1-M2 via primitive. The
fixture in `backend/laylark/app/main.lyk` builds with Laylark 0.2 at full check
level and records one terminal-count assertion.

The implementation is intentionally small. It is suitable for adapter review
and local construction tests. The full upstream KLayout PyCell catalog, DRC,
LVS and extraction decks remain available through `PLAIN_ANALOG_PRIVATE_PDK_HOME`
and are described in `upstream.json`. Physical signoff still requires the
upstream decks and additional device coverage.