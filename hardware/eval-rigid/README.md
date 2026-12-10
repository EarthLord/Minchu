# Eval board (rigid)

The earring circuit laid out on a rigid PCB for bench work: easy to probe, reconfigure and measure.

The eval board is built and tested **before** the earring. It carries every option the earring
design might need; testing decides which of them the earring keeps.

## Goals

- **Configuration options** via jumpers / solder bridges / 0 Ω links: AEM10330 straps (preset vs.
  custom thresholds, 1.79 V vs. 2.5 V rail), BG27 DC-DC on or off.
- **Variable storage:** footprints for a range of supercap counts, so cap count can be tested.
- **Extra power source:** USB power for programming and debugging, isolated from the harvester path
  when not in use.
- **Measurement:** INA228 current/charge monitors on each rail of interest (solar input, storage,
  system rail, LEDs), with test points.
- Standard SWD header for programming.

## Options to carry (from the earring design notes)

| Option | What testing decides | Design notes |
|---|---|---|
| AEM10330 custom-mode resistors R1–R4 (DNP) and STO_CFG[1] strap pairs | Preset 2.95 V vs. custom thresholds (e.g. 3.2 V) | item 3 |
| AEM10330 LOAD_CFG straps | 1.79 V vs. 2.5 V rail | item 3, ADR-0004 |
| BG27 0 Ω DVDD–VREGVDD link / 2.2 µH buck inductor (one or the other) | DC-DC off vs. on | item 5, ADR-0004 |
| Supercap footprints up to the expected maximum (e.g. 6) | Cap count for 2 h runtime and refill time | item 2 |
| Bulk MLCC on STO | Whether it's needed, and its size | item 2 |
| 0 Ω in series with each LED | Whether a current-limit resistor is needed | item 6 |
| ADXL366 / ADXL367 on one footprint | Whether the step counter is useful | ADR-0006 |

Design notes: [../earring-flex/DESIGN-NOTES.md](../earring-flex/DESIGN-NOTES.md).

## Configuration table

To be filled in with the schematic: every jumper/bridge, its default and what it changes. Mirror
it on the silkscreen.

| Ref | Default | Function |
|---|---|---|

## INA228 map

| Rail | INA228 address | Shunt |
|---|---|---|

## Revisions

| Rev | Date | Changes | Tag |
|---|---|---|---|
| (none yet) | | | |
