# STarious microfirmwares for the SidecarTridge Multi-device

The catalogue of STarious' microfirmware apps for the
[SidecarTridge Multi-device](https://sidecartridge.com), which the
[SidecarTridge store](https://md-store.sidecartridge.com) and the Booster read:

    https://raw.githubusercontent.com/volkerm25/sidecartridge-apps/main/apps.json

and, for the store's Testing channel, the same apps and those still being
tested:

    https://raw.githubusercontent.com/volkerm25/sidecartridge-apps/main/apps-test.json

| App | Source |
|---|---|
| C64 Emulator | <https://github.com/volkerm25/sidecart_c64_emu> |
| Atari 800XL Emulator | <https://github.com/volkerm25/sidecart_800xl_emu> |
| Amstrad CPC Emulator | <https://github.com/volkerm25/sidecart_cpc_emu> |
| Apple II Emulator | <https://github.com/volkerm25/sidecart_apple2_emu> |

`apps.json` and `apps-test.json` are generated: each app's release
workflow publishes its own `apps.json` with the release, and
`tools/merge_apps.py` joins them: for `apps.json` each app's latest
release, for `apps-test.json` its newest release, pre-releases included. A
version published as a pre-release on GitHub is thus in the Testing channel
only; clearing its pre-release mark makes it the latest release and puts it
into `apps.json` at the next run. The workflow `Update apps.json` runs it daily and commits the result
when it changed; after a release, run it by hand (Actions > Update apps.json
> Run workflow) to list the new version at once. To add an app, add its
release URL to `SOURCES` in `tools/merge_apps.py`, or to `TEST_SOURCES` for
the Testing channel only; moving it from one to the other makes it
stable.
