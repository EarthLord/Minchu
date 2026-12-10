# Shared library

One source of truth for every board in `hardware/`.

| Path | Contents |
|---|---|
| `minchu.kicad_sym` | Schematic symbols |
| `minchu.pretty/` | Footprints (e.g. the reverse-mount LED with its cutout) |
| `3dmodels/` | Component STEP models used by the PCB 3D view |
| `blocks/` | KiCad design blocks: harvester, MCU + antenna, accelerometer, LED |

Add a part here once and use it on both boards. Note each part's source and datasheet revision in
the symbol's fields.

Nothing here yet.
