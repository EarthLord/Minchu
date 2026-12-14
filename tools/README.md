# Tools

Software that runs on a PC or phone, not on the earring.

| Tool | Purpose |
|---|---|
| `fab.py` | Builds a board's fab outputs: schematic PDF, BOMs, Gerbers and drill files, position files, STEP. `tools/fab.py eval-rigid` writes `hardware/eval-rigid/fab/wip/`; `--release v0.1` writes `fab/v0.1/` from a clean, tagged commit. Needs KiCad 10's `kicad-cli`. |
| `jlc_rotations.csv` | Rotation corrections `fab.py` applies to JLC's placement file |

Planned:

| Tool | Purpose |
|---|---|
| `power-logger/` | Reads the eval board's INA228s through a USB–I²C adapter (Qwiic cable) and logs them to CSV. Writes the conversion settings in [hardware/eval-rigid/README.md](../hardware/eval-rigid/README.md#ina228-map) |
| `analysis/` | Shared plotting and analysis scripts used by validation reports |
| `web-config/` | Web Bluetooth page for setting glitter patterns from a phone |

