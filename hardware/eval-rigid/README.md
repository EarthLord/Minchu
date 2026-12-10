# Eval board (rigid)

The earring circuit laid out on a rigid PCB for bench work: easy to probe, reconfigure and measure.

The eval board is built and tested **before** the earring. It carries every option the earring
design might need; testing decides which of them the earring keeps.

Circuit details for both boards: [../DESIGN-NOTES.md](../DESIGN-NOTES.md) (item numbers below
refer to it).

## Goals

- **Configuration by DIP switch** where possible, otherwise jumpers, solder bridges or 0 Ω links.
  DIP switches suit the logic straps; power paths and high-impedance nodes stay as fitted parts.
- **Variable storage:** 11 supercap footprints, 1 wired directly and 10 switched in or out by DIP
  switches, plus a jumper-enabled 10 Ω drain resistor to empty the bank between tests.
- **Measurement:** two INA228 monitors, on the **source** (solar cell or external supply → SRC) and
  on **storage** (supercap bank → STO). No shunt on the 1.79 V system rail, where the drop would eat
  into the BG27's ~40 mV margin. Test points on every AEM10330 output.
- **External power:** a bench-supply header can feed SRC instead of the solar cell, for programming
  and repeatable tests.
- **SWD header** for programming and debug. VTARGET is the I/O-level reference only.
- **Single-sided assembly:** 4-layer board, components on one side, four corner mounting holes.

## Options to carry

| Option | What testing decides | Notes |
|---|---|---|
| AEM10330 custom-mode resistors R1–R4 (DNP) and STO_CFG[1] strap pairs | Preset 2.95 V vs. custom thresholds (e.g. 3.2 V) | item 3 |
| AEM10330 LOAD_CFG and STO_CFG on DIP switches | 1.79 V vs. 2.5 V rail; storage preset | item 3, ADR-0004. Check whether straps are read only at start-up. |
| BG27 0 Ω DVDD–VREGVDD link / 2.2 µH buck inductor (fit one, never both) | DC-DC off vs. on | item 5, ADR-0004. Not on a switch. |
| 11 supercaps: 1 direct + 10 on DIP switches | Cap count for 2 h runtime and refill time | item 2 |
| 10 Ω drain resistor across the bank, jumper-enabled | (test utility) | item 2. 1206 or larger, pulse-rated. |
| Bulk MLCC on the STO pin | Whether it's needed, and its size | item 2 |
| Source select: solar cell or external supply (series-resistor footprint) | (test utility) | item 3 |
| High-value and GPIO-switched sensing dividers on VSTO and SRC | Whether high-value dividers are reliable enough | item 3 |
| 3 LEDs with test points on the GPIO side | Glitter waveforms and timing | item 6 |
| 330 Ω trimmer in series with each LED, jumper across it | Whether a current-limit resistor is needed | item 6 |
| ADXL366 / ADXL367 on one footprint | Whether the step counter is useful | ADR-0006 |
| Test points on all AEM10330 outputs (status pins, SRC, STO, LOAD) | Rail and status behaviour during each test | item 3 |

## Measurement set-up

- The INA228s are powered by the **USB–I²C adapter**, not by the board's rails, and share only GND
  with the circuit under test. A PC reads them through the adapter
  ([tools/power-logger](../../tools/README.md)), so the readings don't depend on the BG27 firmware.
- The I²C header carries the adapter's supply, SDA, SCL and GND; the I²C pull-ups go to the
  adapter's supply.
- Load power is not measured directly: it is roughly source power minus power into storage, less
  the AEM10330's conversion losses.

## INA228 map

To be filled in with the schematic.

| Rail | Shunt position | INA228 address | Shunt | Range to cover |
|---|---|---|---|---|
| Source | Source select → SRC pin | | | µA (indoor) to ~50 mA (full sun, ISC 50.2 mA) |
| Storage | Supercap bank → STO pin (bulk MLCC on the pin side) | | | nA–µA leakage and sleep, to tens of mA charging under a torch |

The current range is wide on both rails. Choose each shunt against the INA228's two input ranges
(±163.84 mV / ±40.96 mV), and keep its drop small next to the cell's and the storage's voltages.

## Configuration table

To be filled in with the schematic: every DIP switch, jumper and bridge, its default and what it
changes. Mirror it on the silkscreen.

| Ref | Default | Function |
|---|---|---|

## Revisions

| Rev | Date | Changes | Tag |
|---|---|---|---|
| (none yet) | | | |
