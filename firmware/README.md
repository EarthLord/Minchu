# Firmware

Firmware for the EFR32BG27 ([ADR-0005](../docs/decisions/ADR-0005-mcu-efr32bg27.md)).

## Toolchain

- **Zephyr RTOS** (mainline), with Silicon Labs' `hal_silabs` module
  ([ADR-0005](../docs/decisions/ADR-0005-mcu-efr32bg27.md)). Versions to be pinned here once the
  first app builds.
- The BLE link layer is a Silicon Labs binary blob (`west blobs fetch hal_silabs`); Zephyr provides
  the BLE host.
- PRS has no Zephyr API: configure it through the Silicon Labs HAL directly.
- Fallback: Silicon Labs' own Simplicity SDK. Neither SDK is copied into this repo; generated and
  build files are git-ignored.

## Layout

| Folder | Contents |
|---|---|
| [boards/](boards/) | Pin maps and board-specific setup, one folder per PCB |
| [lib/](lib/) | Drivers and services shared by every app |
| [apps/](apps/) | Buildable applications: the earring app and test apps |
| `tests/` | (planned) Host-side unit tests, e.g. for the glitter pattern engine |

## Conventions

- Each module starts with a header comment: what it does, why it's done this way, and the ADR or
  test it depends on.
- Tuned constants name their source, e.g. `// 2 ms on-time: see validation/T004`.
- Releases are tagged `fw-vX.Y`; test reports record which tag they ran.
