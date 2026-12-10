# Firmware

Firmware for the EFR32BG27 ([ADR-0005](../docs/decisions/ADR-0005-mcu-efr32bg27.md)).

## Toolchain

- Silicon Labs **Simplicity SDK**: version to be pinned here once the first app builds.
- The SDK is never copied into this repo (it has its own licences). Projects reference it through
  their `.slcp` files; generated files (`autogen/`, build output) are git-ignored.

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
