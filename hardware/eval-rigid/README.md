# Eval board (rigid)

The earring circuit laid out on a rigid PCB for bench work: easy to probe, reconfigure and measure.

## Goals

- **Configuration options** via jumpers / solder bridges / 0 Ω links: AEM10330 straps (preset vs.
  custom thresholds, 1.79 V vs. 2.5 V rail), BG27 DC-DC on or off.
- **Variable storage:** footprints for a range of supercap counts, so cap count can be tested.
- **Extra power source:** USB power for programming and debugging, isolated from the harvester path
  when not in use.
- **Measurement:** INA228 current/charge monitors on each rail of interest (solar input, storage,
  system rail, LEDs), with test points.
- Standard SWD header for programming.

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
