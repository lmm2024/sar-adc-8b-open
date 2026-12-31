# Origin and redistribution record

- Upstream: https://github.com/IHP-GmbH/IHP-Open-PDK
- Fixed commit: `84374023ee8b4b126bebbba67fcbada0a9c0ff0b`
- License: Apache-2.0
- Historical local Docker image digest: `sha256:5d6adf1f437cd0f2f8f8614488ec3c247ba8c768f4663a25d5e997b30ccb13b0`

The Git pack contains the PlainAnalog interface, model overlay and reviewed native fixture. The complete public IHP tree is kept out of the public pack and mounted through `PLAIN_ANALOG_PRIVATE_PDK_HOME`. `scripts/fetch_upstream.py` obtains the exact pinned public source and `scripts/verify_upstream.py` checks the complete inventory before it is used for official PyCells, DRC, LVS or PEX. No historical Docker image, private server data or proprietary process data is redistributed.
