# Changelog

Board revisions and firmware releases in one timeline. Newest first.

## Unreleased

- 2026-12-31: Web app: button to turn the phone's torch on and off, with its status. Shown on phones whose
  browser can use Bluetooth.

- 2026-12-30: Schematic review against the azonenberg schematic checklist. PWR_FLAG symbols added
  (GND, QWIIC_3V3, SRC, STO, and the mcu, RFVDD, PAVDD, accel and boost 1V79 nets after their
  jumpers and ferrites) to clear ERC "power input not driven" errors; `PWR_FLAG` added to the shared
  library. C9 (CSRC) changed to a 10 V 22 µF 0603 (GRM188R61A226ME15D, C84419) for DC-bias margin.

- 2026-12-30: BLE advertising defined in `docs/ble-protocol.md`: service UUID, name with a two-digit ID,
  318.75 ms interval, on whenever the light is strong, with no glitter then. Not tested on hardware.
  The web app's scan now lists only devices advertising that UUID. Test plan T001 added for detecting
  strong light from the solar cell's voltage.

- 2026-12-30: Web app started in `web/` (was planned as `tools/web-config/`), published to GitHub Pages
  by `.github/workflows/pages.yml`: it says whether the browser can use Bluetooth, and scans for devices.
  `docs/ble-protocol.md` added as the place for the protocol.

- 2026-12-29: BG27 pin map reworked for the placement: LED0 PA04 → PA05, LED1 PA06 → PA04,
  LED2 PB00 → PA03, EN_SLEEP PA05 → PA06, SNS_EN PA03 → PB00 (SNS_SRC stays on PA00, with its
  divider moved under J2). The LEDs fan straight up from the top row in D1–D3 order; PB00–PB02,
  fenced in by the SWD and RESETn tracks, carry slow signals that change layer at the pin.
  mcu sheet labels and GPIO table, DESIGN-NOTES and firmware README updated.

- 2026-12-29: BG27 pin map: ACC_INT1 PA05 → PC00 (EM4WU6); accel SPI shifted up one pin (CS PC01,
  CIPO PC02, COPI PC03, SCLK PC04); EN_SLEEP PC04 → PA05. INT2 stays on PB01 and is the one that
  can feed PRS/LETIMER in EM2. mcu sheet labels and GPIO table, accel sheet note, DESIGN-NOTES and
  firmware READMEs updated. PCB needs F8 and the MCU–accel tracks rerouted.

- 2026-12-28: Sensing: U7 load switch TPS22917DBVR (SOT-23-6) → TPS22916BYFPR (DSBGA-4, C2150095):
  same leakage and ON threshold, fast turn-on (140–250 µs), output discharge. New `TPS22916`
  symbol and `Texas_DSBGA-4_0.78x0.78mm_Layout2x2_P0.4mm` footprint in the shared library.
  JP8 now uses the `SolderJumper_3_Bridged12` symbol, so the schematic shows the copper bridge, and
  the bridged pads (A–C) now carry the switched divider: STO is read through U7 by default, the
  10M + 10M tap by cutting A–C and bridging B–C. Sheet notes, DESIGN-NOTES and READMEs updated.

- 2026-12-24: Sensing: SRC always-on divider R19/R20 changed from 10M to 1M5 (C4172, extended);
  C24 stays 100n, so τ = 75 ms. Lower impedance for humidity tolerance; 75 ms filters the
  AEM10330's VOC sampling steps so ACMP0 doesn't trip on them. The SRC switched divider is removed
  (U6, R15, R16, JP7): the R19/R20 tap goes straight to SNS_SRC (PA00). STO keeps both dividers
  and JP8. R14 (SNS_EN pull-down) and R24 (accel CS pull-up) also 1M → 1M5, so no 1M part is left.
  Sheet notes, DESIGN-NOTES and READMEs updated.

- 2026-12-24: SW2 (LOAD voltage): LOAD_CFG0 and LOAD_CFG1 swapped on the switch to ease routing
  (pin 2 is now LOAD_CFG0, pin 5 LOAD_CFG1). The slider positions trade places: 1.79 V (default) is
  now 2-3 + 5-6, and 2.50 V is 1-2 + 4-5. The strap levels per voltage are unchanged. Harvester
  sheet note and README configuration table updated.

- 2026-12-21: Accel SPI data lines renamed MOSI → COPI and MISO → CIPO (bus ACC_SPI{SCLK COPI
  CIPO CS}, labels, TP13/TP14 values, PCB net names, firmware pin map, design notes).

- 2026-12-21: All SPDT slide switches (SW1, SW3, new SW5) changed from Shou Han MSK12C02 to
  Würth 450404015514 (WS-SLSU: 300 mA 5 V, non-shorting/break-before-make, was 50 mA). New
  footprint `SW_SPDT_Wurth_WS-SLSU_450404015514` on Würth's land pattern, same pin positions as
  the MSK one. PCB: Update PCB from Schematic with footprint update.

- 2026-12-21: Optional LED boost on the eval board. New `boost` sheet: U10 TPS612994YBHR (100 mA
  input limit, 2.0 V set by R25 294k), L4 1 µH Murata DFE18SAN1R0MG0L (1608), C48/C49 22 µF, TP21 on VBOOST, and
  JP16 (2-pin header) as its 1V79 input, current-measurement point and on/off. On the leds sheet
  SW5 (MSK12C02) picks the LED anode rail VLED: 1V79 through JP11 (default) or VBOOST. New
  library symbol `TPS61299_YBH` and footprint `Texas_DSBGA-6_0.88x1.268mm_Layout2x3_P0.4mm`.
  PCB: run Update PCB from Schematic.

- 2026-12-21: BG27 DC-DC not used on the eval board either: JP9/JP10 (DC-DC select), L4 and C38
  removed; DVDD wired to VREGVDD, VREGSW no-connect. 1V79 now enters the mcu, accel and leds
  sheets as `1V79_IN` through new 2.54 mm 2-pin jumpers JP9, JP10, JP11 on those sheets (shunts
  fitted), for per-block current measurement or running without the LEDs. PCB: run Update PCB from Schematic.

- 2026-12-20: IOVDD decoupling trimmed to C31 1u: the 100n C32 is removed from the MCU sheet
  (PCB to follow via Update PCB from Schematic).

- 2026-12-20: Y2 (32.768 kHz) always on PD00/PD01: solder jumpers JP11, JP12 and test point TP11
  removed. With the LFXO off, PD00/PD01 are slow debug outputs probed at new tabs (above pad 1,
  below pad 2, 6 mil necks) on Y2's footprint (`Crystal_SMD_2012-2Pin_2.0x1.2mm_ProbeTabs`). ST_STO_OVDIS no longer reaches the
  BG27 (TP7 only); its sheet pins and hierarchical labels are removed.

- 2026-12-19: QFN EP vias shrunk to Ø 0.15 drill / 0.35 pad (QFN-32 BG27 and QFN-40 AEM10330,
  library and PCB). QFN-32 paste squares grown back to 1.025 mm (≈ 57 % EP coverage, was 48 %);
  its four edge vias move to ±0.6875 to stay centred in the gaps. QFN-40 paste unchanged (≈ 62 %).

- 2026-12-19: Cleared the "no pin in symbol" warnings on Update PCB:
  - J1: `Conn_01x04_MountingPin` symbol; the two MP tabs go to GND.
  - Y1: `Crystal_GND24` symbol with KiCad's stock `Crystal_SMD_WE_IQXC-26-4Pin_1.6x1.2mm`
    footprint; pins 2 (cover) and 4 (thermistor) to GND. The renumbered 1612 Xtal13 footprint
    is removed. Crystal pins 1 and 3 swap nets (HFXTAL_I on 1), which is harmless.
  - SW1, SW3: MSK12C02 frame legs unnumbered in the footprint.

- 2026-12-18: Accel SPI pins reordered on the BG27 for crossing-free routing: PC00 CS, PC01 MISO,
  PC02 MOSI, PC03 SCLK (was SCLK, MOSI, MISO, CS). MCU sheet labels and GPIO map, PCB pad nets,
  eval firmware pin map and design notes updated. INT1/INT2 stay on PA05/PB01.

- 2026-12-18: Y1 (38.4 MHz HFXO) changed from TZ3398B (2.0 × 1.6 mm, CL 10 pF) to NDK
  NX1612SD-38.4MHZ-EXS00A-CS12755 (LCSC C3294588; 1.6 × 1.2 mm, ESR ≤ 50 Ω, CL 8 pF, built-in
  thermistor unused). New `Crystal_SMD_1612-4Pin_1.6x1.2mm_Xtal13` footprint; swapped on the PCB
  in place. Firmware must set HFXO CTUNE for 8 pF.

- 2026-12-18: EP vias (Ø 0.3 drill, 0.5 pad, same pin as the EP) added to the QFN footprints, in
  the gaps between the paste squares: QFN-32 (BG27) 5 in a cross, with the 4 paste squares cut to
  0.95 mm to clear them; QFN-40 (AEM10330) 4 where the paste squares meet, paste unchanged.

- 2026-12-17: RFVDD and PAVDD decoupling trimmed to bead + 1u + 120p each: the 100n caps C40 and
  C43 (AN0002.2 reference) are removed from the MCU sheet and PCB to free space by the RF match.
  In 0201 the 100n adds little over the 1u. Rationale in DESIGN-NOTES.

- 2026-12-17: BG27 RF match inductors moved to 0201: L3 2n0 → LQP03HQ2N0B02D (C237446),
  L2 3n2 → LQP03HQ3N2B02D (C237442). New `L_0201_0603Metric` footprint copied into the
  library; both footprints swapped on the PCB in place.

- 2026-12-17: BG27 antenna: no extra matching. The π-pad (R23, C30, C33) is removed from the eval
  schematic and PCB; C34 of the datasheet match now feeds AE1 directly. The earring drops its
  planned π-pad too: a little mismatch is fine with the phone held close.

- 2026-12-17: Eval board BOM: INA228 monitors U3/U4 ordered as INA228AQDGSRQ1 (LCSC C5214669,
  low stock; the INA228AIDGSR had none). Test points and 3-pad solder jumpers excluded from the
  BOM.

- 2026-12-17: Eval board: VBUS buffer op-amps U1/U2 now OPA376AIDCKR, SC-70-5 (LCSC C2057475),
  replacing the SOT-23-5 DBVR. The `OPA376` symbol's pins are renumbered for the DCK pinout
  (+IN 1, V− 2, −IN 3, OUT 4, V+ 5); footprints swapped in place on the PCB with nets kept.

- 2026-12-17: Eval board: Qwiic connector J1 is now the vertical JST SH BM04B-SRSS-TB (LCSC
  C51940129). 3D models added for the TC33X trimmer and MSK12C02 switch. Board minimum clearance
  0.153 mm, so the 0201, MSOP-10 and LGA-12 pad gaps pass DRC.

- 2026-12-16: AEM10330 MPPT timing changed to T_MPP = L L (5.19 ms wait every 280 ms, both pins
  to GND) from L H, so it tracks a moving phone torch within 0.28 s. Room-light behaviour depends
  on whether CSRC is isolated during the wait: checked on the eval bench, with L H as fallback.

- 2026-12-16: Eval PCB: all 145 parts placed (unrouted), flowing source → power monitors →
  AEM10330 → BG27 → antenna, with the supercap bank and SW4 below and the LEDs bottom-right.
  AE1 and SW4 added. Re-placed from scratch: the update after re-annotation had kept old
  positions by reference. KiCad DRC: no courtyard or copper conflicts between parts; schematic
  parity clean.

- 2026-12-15: Docs: eval README configuration table filled in (every switch, jumper and trimmer
  with its default); firmware board README now has the BG27 pin map, clocks and power defaults;
  `docs/references.md` lists the INA228, TPS22917, OPA376, antenna and the eval board's switches,
  trimmer and connector.

- 2026-12-15: Eval board: every part now has a footprint. AE1 uses a 2-pin `Antenna_Shield` symbol
  (copied from KiCad) with the shield pin on GND, and its footprint pads are numbered 1 = feed,
  2 = GND per the datasheet. SW4 is a KingTek DSHP10TSGER (1.27 mm DIP, LCSC C3293148).

- 2026-12-15: Eval board: part references in sheet notes, tables, Function fields, DESIGN-NOTES and
  the READMEs updated to the new annotation (e.g. shunts R6/R7, custom-mode jumpers JP2–JP5,
  supercaps C13–C23). Older changelog entries keep the references of their day.

- 2026-12-15: Eval board: passive values written in RKM code (`100n`, `4u7`, `2k2`, `10R`,
  `1M58`) with no units; notes that name a part's value follow. Rule added to `hardware/CLAUDE.md`.

- 2026-12-15: Eval board: footprints assigned to every part except AE1 and SW4, copied from KiCad's
  library into `minchu.pretty`; SW2 (K3-2235S-L1) footprint drawn from the LCSC land pattern. Footprint fields tidied: CPH3225A name without the
  trailing space, ADXL366 Value on F.Fab, 3D model paths relative to the project.

- 2026-12-14: Eval board: the AEM10330 custom-mode divider R1–R4 is fitted, connected by open
  solder jumpers JP12–JP15 (all closed plus SW2 for custom mode). Values moved to E96 parts JLC
  stocks: 1.58 M / 5.9 M / 17.8 M / 11.5 M, giving VOVCH 3.20 V, VCHRDY 1.26 V, VOVDIS 1.05 V.

- 2026-12-14: Eval board: both BG27 supply options are fitted and chosen with solder jumpers.
  JP10 (bridged by default) replaces the R15 0 Ω link for DC-DC off at 1.79 V; JP11 (open) puts
  L2 on DVDD for the 2.5 V DC-DC option. L2 and C30 are no longer DNP.

- 2026-12-14: Eval PCB: passives and crystals of the harvester, mcu and accel sheets placed around
  their ICs (not routed); ADXL366 and solar-cell footprints replace their silkscreen outlines.
  Copper-pour keep-out under the AEM10330 inductor L1. Footprints for the passives and crystals
  added to `minchu.pretty`; Y1 uses a renumbered 2016 4-pin crystal footprint.

- 2026-12-14: Eval board: every cap of 1 µF or less on the mcu and accel sheets is now 0201, the
  size planned for the earring, except DECOUPLE (0402 X7R). Every part has a new `Function` field
  holding what it does in the circuit; `Description` now says what the part is.

- 2026-12-13: Eval PCB started: 115 × 80 mm, 4 layers (In1.Cu and In2.Cu as GND planes), 2.5 mm
  corner radius with M3 holes on the corner centres. ICs, Qwiic and Mini Simplicity connectors
  placed and linked to the schematic; parts still without footprints (SC1, U6, C6–C16, D1–D3)
  are silkscreen outlines. Provisional antenna copper keep-out at the right edge.

- 2026-12-13: Footprint library `hardware/lib/minchu.pretty` started with the KiCad footprints that
  match the datasheets: QFN-40 (AEM10330), QFN-32 (EFR32BG27), MSOP-10 (INA228), SOT-23-5
  (OPA376), SOT-23-6 (TPS22917). Added to the eval project's footprint library table.

- 2026-12-12: Eval board BOM: PN and JLC_PN filled for every fitted part. Caps and inductors are
  the earring sizes (0402, with 0603 only for 22 µF and 47 µF); resistors 0603. LED trimmers are
  now 500 Ω (JLC stocks no 330 Ω trimmer). Op-amps ordered as OPA376AIDBVR (same part as DBVT,
  larger reel, in stock). No JLC stock: AEM10330, ADXL366, CPH3225A-2K, QBLP655R-R03-S2897,
  KXOB121K04F (global sourcing or consigned).

- 2026-12-12: Eval board: the switched sensing dividers use a TPS22917 load switch (10 nA off)
  instead of two MOSFETs, and the 100 nF reservoir sits on the high-value tap only, so the
  switched divider reads without waiting. BG27 pins: ST_STO_OVDIS and the spare test-point GPIO
  move to PD00/PD01 (shared with the optional LFXO), EN_SLEEP to PC04, SNS_STO to PB02.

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
