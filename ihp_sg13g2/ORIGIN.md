# Origin and redistribution record

- Upstream: https://github.com/IHP-GmbH/IHP-Open-PDK
- Fixed commit: `84374023ee8b4b126bebbba67fcbada0a9c0ff0b`
- License: Apache-2.0
- Historical local Docker image digest: `sha256:5d6adf1f437cd0f2f8f8614488ec3c247ba8c768f4663a25d5e997b30ccb13b0`

The adapter tracks only the PlainAnalog interface and a small reviewed native
fixture. The full public IHP tree is mounted through
`PLAIN_ANALOG_PRIVATE_PDK_HOME` and can be overlaid with `pdk.py pack --upstream-dir`.
No historical Docker image or private server data is redistributed.