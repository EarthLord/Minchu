# Changelog

Board revisions and firmware releases in one timeline. Newest first.

## Unreleased

- 2026-12-12: Eval board sensing and misc sheets drawn. Per rail (SRC, STO): an always-on
  10 MΩ + 10 MΩ divider and a 100 kΩ + 100 kΩ divider switched on the rail side by a P-MOSFET
  driven from SNS_EN, with a solder jumper choosing which feeds the ADC node. Misc: four mounting
  holes (not connected) and three fiducials; logos are added at layout. Q_NMOS_GSD added to the
  symbol library.

- 2026-12-12: Eval board mcu sheet drawn: EFR32BG27 on 1V79 with AN0002.2 decoupling, 0 Ω DVDD
  link (DC-DC off) or 2.2 µH buck option, 38.4 MHz HFXO, datasheet RF match plus a π-pad for the
  chip antenna, Mini Simplicity debug header, and a GPIO map table. An optional 32.768 kHz crystal
  shares PD00/PD01 with EN_SLEEP and SNS_STO through solder jumpers. SNS_SRC also feeds ACMP0 for
  strong-light wake in EM2. ST_LOAD now stops at a test point; PC04 is a spare GPIO on a test point.

- 2026-12-12: Eval board accel and leds sheets drawn. ADXL366 on 1V79 over SPI, with a 1 MΩ CS
  pull-up, test points on both interrupts and the SPI lines, and the power-on-reset limits behind
  the firmware soft reset. Three QBLP655R LEDs, each with a 330 Ω trimmer, a bypass jumper (fitted
  by default) and a GPIO-side test point; the current options per rail are tabled on the sheet.

- 2026-12-12: Eval board power_monitor sheet drawn: Qwiic connector, INA228s on source (R8 1 Ω,
  0x40) and storage (R9 10 Ω, 0x41). Each reads bus voltage through its own OPA376 (SOT-23-5)
  unity buffer with a 10 MΩ input resistor, so the INA228's ~1 MΩ VBUS input loads neither SRC
  nor the bank; the VBUS-to-GND jumpers are gone. INA228 settings (4120 µs shunt, 540 µs bus,
  256 averages) and measurement limits recorded on the sheet and in the eval-board README. I²C
  pull-ups are 10 kΩ, always fitted.

- 2026-12-11: Eval board harvester sheet drawn. HIGH straps float on the AEM10330's internal
  pull-ups; EN_SLEEP pulled up (SLEEP on by default) with JP1 to disable it; CS_IN tied to SRC for
  cold start; STO bulk MLCC reduced to 47 µF; ST_STO_OVDIS also goes to the BG27, ST_STO stays on
  a test point.

- 2026-12-11: Eval board: the Qwiic cable that powers and reads the INA228s replaces the
  bench-supply header as the wired alternative to the solar cell (break-before-make SPDT source
  switch, ferrite bead, bulk capacitor, series resistor). Test conditions are set by light level.
  Schematic hierarchy drawn: an illustrated bench set-up on the top sheet, the circuit blocks on
  the sheet below it.

- 2026-12-11: Design notes moved to `hardware/DESIGN-NOTES.md`, shared by both boards. Eval board
  plan: 11 switchable supercaps with a drain resistor, INA228s on source and storage read by a PC,
  external supply input, 330 Ω LED trimmers. KiCad project for the eval board started.

- 2026-12-10: Decision records updated with the author's reasons and the options compared in
  earlier research (ADR-0001 to ADR-0007). Datasheet links added. Firmware planned on Zephyr.

- 2026-12-10: Repository restructured and renamed from Firefly to Minchu. The design brief was
  split into `docs/` (overview, requirements, power budget, ADR-0001 to ADR-0007) and
  `hardware/earring-flex/DESIGN-NOTES.md`.
