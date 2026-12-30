# Minchu: overview

## What it is

Minchu is an earring made of small circuit boards. Tiny LEDs driven at a low duty cycle create the
glitter. The energy is harvested from an SMD solar cell and stored in one or more SMD
supercapacitors. A tiny MCU with a BLE radio controls the LED patterns.

The BLE antenna doesn't need to be good, because the phone can be held right next to the earring to
set the glitter patterns. An accelerometer detects head movement so that the LEDs can glitter when
the wearer moves. The board is a flex PCB that folds up to make the earring.

When the solar cell is producing plenty of power, BLE is turned on to report the supercapacitor
charge level and to accept LED glitter settings (details TBD). A typical case is a phone torch held
right above the solar cell.

## System (v1)

```
 Solar cell ──SRC──► AEM10330 harvester ──STO──► CPH3225A supercaps (parallel) + bulk MLCC
 KXOB121K04F         (MPPT 80 %, buck-boost)
                           │
                           └──LOAD 1.79 V──┬──► EFR32BG27 (BLE SoC, DC-DC off)
                                           ├──► ADXL366 accelerometer (SPI, INT1/INT2 wake)
                                           └──► red LEDs (anode on rail, GPIO sinks cathode)
```

- **One rail.** Everything runs from the AEM10330's 1.79 V LOAD output.
  [ADR-0004](decisions/ADR-0004-single-1v79-rail.md) explains the choice and its cost:
  red LEDs only, and a thin margin above the BG27's 1.71 V minimum.
- **Storage** is a bank of 11 mF chip supercaps in parallel. The cap count is set by the 2-hour
  runtime target; see [power-budget.md](power-budget.md).
- **Light and charge sensing.** High-value dividers feed the BG27 IADC from the supercap voltage
  and from the solar cell. BLE is only enabled when there is strong light.

## Where to go next

| You want to... | Read |
|---|---|
| Know what the design must achieve | [requirements.md](requirements.md) |
| Understand why each part was chosen | [decisions/](decisions/) |
| See the energy maths | [power-budget.md](power-budget.md) |
| See the detailed circuit choices for both boards | [../hardware/DESIGN-NOTES.md](../hardware/DESIGN-NOTES.md) |
| See how the phone talks to the earring | [ble-protocol.md](ble-protocol.md) |
| Find datasheets | [references.md](references.md) |
