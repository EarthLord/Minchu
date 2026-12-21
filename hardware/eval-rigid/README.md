# Eval board (rigid)

The earring circuit laid out on a rigid PCB for bench work: easy to probe, reconfigure and measure.

The eval board is built and tested **before** the earring. It carries every option the earring
design might need; testing decides which of them the earring keeps.

Circuit details for both boards: [../DESIGN-NOTES.md](../DESIGN-NOTES.md) (item numbers below
refer to it).

## Goals

- **Configuration by switch** where possible, otherwise jumpers, solder bridges or 0 Ω links.
  Slide switches set the AEM10330 straps that testing varies; DIP switches set the supercap count.
  Power paths and high-impedance nodes stay as fitted parts, except the source switch below, which
  is flipped often on the bench.
- **Variable storage:** 11 supercap footprints, 1 wired directly and 10 switched in or out by DIP
  switches, plus a jumper-enabled 10 Ω drain resistor to empty the bank between tests.
- **Measurement:** two INA228 monitors, on the **source** (solar cell or Qwiic 3.3 V → SRC) and
  on **storage** (supercap bank → STO). No shunt on the 1.79 V system rail, where the drop would eat
  into the BG27's ~40 mV margin. Test points on every AEM10330 output.
- **Wired power:** the Qwiic cable's 3.3 V (the same cable that powers and reads the INA228s) can
  feed SRC instead of the solar cell, selected by a break-before-make SPDT slide switch. This is how
  the board is powered for programming. The Qwiic branch has a ferrite bead and bulk capacitor,
  then a series resistor so the stiff supply behaves more like a cell to the MPPT (item 3).
- **Test conditions are set by light,** not by a supply voltage: lamp or torch brightness and
  distance, recorded in each validation report. There is no bench-supply input.
- **SWD header** for programming and debug. VTARGET is the I/O-level reference only.
- **Single-sided assembly:** 4-layer board, components on one side, four corner mounting holes.

## Options to carry

| Option | What testing decides | Notes |
|---|---|---|
| AEM10330 custom-mode resistors R9–R12 (fitted, behind open jumpers JP2–JP5), and STO_CFG[1] on an SPDT slide switch | Preset 2.95 V (STO_CFG = L H L H) vs. custom thresholds (L H H H, e.g. 3.2 V) | item 3. STO_CFG[1] is the only bit that differs. |
| AEM10330 LOAD_CFG[1:0] on a DPDT slide switch | 1.79 V (H L) vs. 2.5 V (L H) rail | item 3, ADR-0004. Both bits change. Straps are re-read every 1.3 s. |
| 1V79 supply jumpers JP9 (mcu), JP10 (accel), JP11 (leds), JP16 (boost), 2.54 mm, shunts fitted | (test utility) Per-block current; LEDs disconnected | Remove a shunt and put an ammeter across the pins. |
| LED boost U10 (TPS612994, 2.0 V, 100 mA input limit), picked for the LED anodes by SPDT SW5 | 1V79 direct vs. a 2.0 V LED rail: brightness, VF-bin spread, energy lost in the boost | item 6. Boost sheet; R25 sets 2.0 V (237k for 2.2 V). |
| 32.768 kHz crystal (Y2) always on PD00/PD01 | LFXO vs. LFRCO timing and EM2 current | item 5. With the LFXO off, PD00/PD01 are slow debug outputs probed at Y2's tabs. |
| 11 supercaps: 1 direct + 10 on DIP switches | Cap count for 2 h runtime and refill time | item 2 |
| 10 Ω drain resistor across the bank, jumper-enabled | (test utility) | item 2. 1206 or larger, pulse-rated. |
| Bulk MLCC on the STO pin, 47 µF | Whether it's needed, and whether 47 µF keeps STO clear of VOVDIS in the dark | item 2 |
| JP1: EN_SLEEP to GND | (test utility) Sleep off for programming and bench tests | item 3 |
| Source switch: solar cell or Qwiic 3.3 V (SPDT, break-before-make; ferrite, bulk cap, series resistor) | (test utility) | item 3 |
| High-value and GPIO-switched sensing dividers on VSTO and SRC, picked by solder jumpers JP7/JP8 (default high-value) | Whether high-value dividers are reliable enough | item 3 |
| 3 LEDs with test points on the GPIO side | Glitter waveforms and timing | item 6 |
| 500 Ω trimmer in series with each LED, jumper across it | Whether a current-limit resistor is needed | item 6 |
| ADXL366 / ADXL367 on one footprint | Whether the step counter is useful | ADR-0006 |
| Test points on all AEM10330 outputs (status pins, SRC, STO, LOAD) | Rail and status behaviour during each test | item 3 |

## Measurement set-up

- The INA228s are powered by the **USB–I²C adapter** over a Qwiic cable, not by the board's rails.
  A PC reads them through the adapter ([tools/power-logger](../../tools/README.md)), so the
  readings don't depend on the BG27 firmware and the monitors add nothing to the currents measured.
- With the source switch on the solar cell, the monitors share only GND with the circuit under
  test. On Qwiic, the same 3.3 V (net QWIIC_3V3) also feeds SRC through the source switch, and the
  source INA228 measures that current like any other source current.
- The Qwiic connector (JST-SH 4-pin: GND, 3.3 V, SDA, SCL) carries the adapter's supply and the
  I²C bus. The adapter is an Adafruit MCP2221A breakout, which has 5.1 kΩ pull-ups. The board adds
  10 kΩ pull-ups to QWIIC_3V3, fitted without a jumper: about 3.4 kΩ in parallel, still fine for
  I²C.
- Each INA228 reads bus voltage through its own CMOS op-amp (OPA376AIDCKR, SC-70-5, powered from
  QWIIC_3V3) wired as a unity buffer, with 10 MΩ and 100 pF at its input. The INA228's own VBUS
  input is about 1 MΩ while it converts: on SRC that takes µA, as much as a dim cell gives, and on
  storage it would add ~3 µA through the shunt, as large as the sleep current being measured. The
  buffer's error is under 0.13 mV (10 pA bias in 10 MΩ plus 25 µV offset), below one 195 µV VBUS
  step.
- Keep the Qwiic cable plugged in for long self-discharge runs. Unplugged, the op-amp is off and
  each of its inputs can draw up to ~0.3 µA through its 10 MΩ, and the INA228 IN± pins stay on
  SRC and STO with leakage the datasheet doesn't specify.
- Load power is not measured directly: it is roughly source power minus power into storage, less
  the AEM10330's conversion losses.

## INA228 map

| Rail | Ref | I²C address | Shunt position | Shunt | Full scale (±163.84 mV) | Bus voltage |
|---|---|---|---|---|---|---|
| Source | U3 | 0x40 (A1 = A0 = GND) | Source switch (SRC_SEL) → SRC pin | R6, 1 Ω | ±164 mA | SRC, through U1 |
| Storage | U4 | 0x41 (A1 = GND, A0 = VS) | Supercap bank → STO pin (bulk MLCC on the pin side) | R7, 10 Ω | ±16.4 mA | STO, through U2 |

Positive current is power into SRC on the source channel, and the bank discharging into STO on the
storage channel.

Settings for both, written by the power logger:

- ADC_CONFIG: continuous shunt and bus, temperature off (MODE = 0xB), VSHCT = 4120 µs,
  VBUSCT = 540 µs, AVG = 256. CONFIG: ADCRANGE = 0 (±163.84 mV).
- ENERGY and CHARGE add one product per 4.66 ms conversion cycle, without averaging, and only in
  continuous mode. The long shunt conversion covers about 88 % of each cycle, so LED and radio
  pulses are sampled at random rather than missed. The bus voltage moves slowly (supercaps, MPPT
  ratio), so a short VBUS conversion loses little.
- AVG = 256 makes CURRENT, VBUS and POWER means over 1.19 s (256 cycles) instead of 4 ms
  snapshots, so the 1 s log agrees with the accumulators. It doesn't change ENERGY and CHARGE.
- Short conversions with more averaging aren't quieter. For the same output period the
  datasheet's noise-free ENOB is equal or lower (4120 µs × 1: 16.0 bits; 1052 µs × 4: 15.8;
  280 µs × 16: 15.8; 50 µs × 64: 15.0), and the ±1 µV shunt offset is specified only for
  conversions longer than 280 µs. They would only help to see pulse shapes, which a 1 s log over
  I²C can't capture anyway.
- ADCRANGE = 1 doesn't help at the low end: its finer LSB is lost in noise (5.7 µV noise-free at
  4120 µs, against 5.0 µV on range 0), and it cuts the maximum to a quarter.

### Measurement limits

At 25 °C with the settings above.

| Channel | Quantity | LSB | Offset, typ / max | Noise-free resolution, one conversion | Noise-free resolution, AVG = 256 (1.19 s) | Smallest reading, one conversion / 1.19 s mean | Largest reading |
|---|---|---|---|---|---|---|---|
| Source (U3, R6 1 Ω) | Current | 0.31 µA | 0.3 / 1 µA | 5.0 µA | 0.39 µA | 5 µA / 1 µA | 163.8 mA (164 mV drop) |
| Storage (U4, R7 10 Ω) | Current | 31 nA | 30 / 100 nA | 0.50 µA | 39 nA | 0.5 µA / 0.1 µA | 16.4 mA (164 mV drop) |
| Both (through U1, U2) | Bus voltage | 195 µV | 1 / 2.6 mV | ~11 mV | ~0.5 mV | ~11 mV / 2.6 mV | ~3.3 V (the op-amps' QWIIC_3V3 rail) |

- Noise-free resolution is the datasheet's noise-free ENOB (Table 8-2, from peak-to-peak noise)
  applied to the ±163.84 mV span: 327.68 mV / 2^ENOB, divided by the shunt for current. Shunt at
  4120 µs: 16.0 bits for one conversion, 19.7 bits averaged over 256. These are typical measured
  values, not limits.
- The datasheet gives ENOB only for the shunt input. The bus figures assume the same ADC noise
  scaled by the LSB ratio (195.3125 µV / 312.5 nV = 625) at 540 µs: 14.2 bits for one
  conversion, 18.7 bits averaged. Check them on the bench with the bank at a steady voltage.
- Bus offset includes the op-amp's ≤ 0.13 mV. Gain error adds up to ±0.05 % on both (±1.5 mV at 3 V), plus
  the shunt's tolerance on current. The INA228 IN− bias (≤ 2.5 nA) also flows through R7, which
  is negligible here.
- Smallest reading is the larger of maximum offset and noise. Averaged, offset sets the floor;
  reading it at near-zero current (source channel in the dark) and subtracting brings the source
  floor to about 0.4 µA.
- Full sun saturates the storage channel; torch charging fits.

## Configuration table

Every switch, jumper and trimmer, its default as built and what it changes. Mirror the defaults
on the silkscreen. Slide-switch positions name the pins the slider connects.

| Ref | Sheet | Kind | Default | Other setting | Notes |
|---|---|---|---|---|---|
| SW1 | source | SPDT slide, break-before-make | 2-3: solar cell | 1-2: Qwiic 3.3 V → SRC | Qwiic powers the board for programming; the debugger doesn't. |
| SW2 | harvester | DPDT slide | 1-2 + 4-5: LOAD_CFG = H L, 1.79 V | 2-3 + 5-6: L H, 2.50 V | Re-read every 1.3 s. The BG27 DC-DC stays unused at 2.5 V too. |
| SW3 | harvester | SPDT slide | 2-3: STO_CFG = L H L H, 2.95 V preset | 1-2: L H H H, custom | Custom also needs JP2–JP5 closed. |
| SW4 | storage | 10-way DIP | Per test (C13 is always in) | Switch k adds C(13+k) | Change with the bank drained, or all caps at the same voltage. |
| JP1 | harvester | 2-pin header | Open: EN_SLEEP pulled up, SLEEP on | Fitted: EN_SLEEP low, SLEEP off | Fit for programming and bench tests. |
| JP2–JP5 | harvester | 2-pad solder, open | Open: custom pins float, divider draws nothing | All closed: custom thresholds (R9–R12) | Close all four together, with SW3 at 1-2. |
| JP6 | storage | 2-pin header | Open | Fitted: R13 (10R) drains the bank | Close every SW4 switch first; ≈ 10 s. |
| JP7 | sensing | 3-pad solder, A–C bridged | A–C: high-value divider on SNS_SRC (also ACMP0 wake) | B–C: switched divider (SNS_EN) | Cut the A–C trace before bridging B–C. |
| JP8 | sensing | 3-pad solder, A–C bridged | A–C: high-value divider on SNS_STO | B–C: switched divider (SNS_EN) | As JP7. |
| JP9–JP11 | mcu, accel, leds | 2-pin header | Fitted: 1V79 to mcu (JP9), accel (JP10), leds (JP11) | Open: that block unpowered, or ammeter across the pins | Needs 3 shunts at assembly. The mcu block needs JP9 to run. JP11 carries the LED current only with SW5 at 1-2. |
| JP16 | boost | 2-pin header | Fitted: boost U10 powered and enabled (EN tied to its input) | Open: boost off, or ammeter across the pins for its input current | Needs a shunt at assembly. Pull it for EM2 baselines with SW5 at 1-2. |
| SW5 | leds | SPDT slide, break-before-make | 1-2: LED anodes (VLED) on 1V79 through JP11, as on the earring | 2-3: VLED on VBOOST (2.0 V) | Break-before-make keeps VBOOST off the 1V79 rail while switching. |
| JP13–JP15 | leds | 2-pin header | Fitted: 0R series, as on the earring | Open: RV1–RV3 in series | |
| RV1–RV3 | leds | 500R trimmer | Bypassed by JP13–JP15 | 0–500 Ω in series with D1–D3 | For a current limit if the rail goes to 2.5 V (≈ 220 Ω). |

## Revisions

| Rev | Date | Changes | Tag |
|---|---|---|---|
| (none yet) | | | |
