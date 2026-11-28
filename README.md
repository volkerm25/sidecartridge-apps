# STarious microfirmwares for the SidecarTridge Multi-device

The catalogue of STarious' microfirmware apps for the
[SidecarTridge Multi-device](https://sidecartridge.com), which the
[SidecarTridge store](https://md-store.sidecartridge.com) and the Booster read:

    https://raw.githubusercontent.com/volkerm25/sidecartridge-apps/main/apps.json

| App | Source |
|---|---|
| C64 Emulator | <https://github.com/volkerm25/sidecart_c64_emu> |
| Atari 800XL Emulator | <https://github.com/volkerm25/sidecart_800xl_emu> |

`apps.json` is generated: each app's release workflow publishes its own
`apps.json` with the release, and `tools/merge_apps.py` joins the latest
ones. The workflow `Update apps.json` runs it daily and commits the result
when it changed; after a release, run it by hand (Actions > Update apps.json
> Run workflow) to list the new version at once. To add an app, add its
release URL to `SOURCES` in `tools/merge_apps.py`.
