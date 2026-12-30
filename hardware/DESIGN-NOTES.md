# Circuit design notes (v1)

> **Shared by both boards.** These notes describe the circuit common to the
> [eval board](eval-rigid/README.md) and the [earring](earring-flex/README.md). Lines marked
> **Eval board:** or **Earring:** apply to that board only.
>
> **Temporary home.** These notes come from the original design brief. The eval board is drawn
> first: as each of its schematic sheets is drawn, move the matching notes into a text box on that
> sheet. Delete each note here once it has moved. When this file is empty, delete it.
>
> **Eval board first.** The eval board is built and tested before the earring. Every "for later"
> option below (DNP footprints, strap resistor pairs, spare supercap footprints, series resistor
> positions) goes on the eval board. The earring board then carries only what eval testing shows
> is needed, to save space.
>
> Why each part was chosen, and what was rejected: [docs/decisions/](../docs/decisions/).
> Datasheet file names below refer to [docs/references.md](../docs/references.md).
> Items marked *(proposed)* are not final.

| Item | Decision record |
|---|---|
| 1. Solar cell | [ADR-0001](../docs/decisions/ADR-0001-solar-cell-kxob121k04f.md) |
| 2. Storage | [ADR-0002](../docs/decisions/ADR-0002-storage-cph3225a-supercaps.md) |
| 3. Harvester PMIC | [ADR-0003](../docs/decisions/ADR-0003-harvester-aem10330.md), [ADR-0004](../docs/decisions/ADR-0004-single-1v79-rail.md) |
| 4. Accelerometer | [ADR-0006](../docs/decisions/ADR-0006-accelerometer-adxl366.md) |
| 5. BLE SoC | [ADR-0005](../docs/decisions/ADR-0005-mcu-efr32bg27.md), [ADR-0004](../docs/decisions/ADR-0004-single-1v79-rail.md) |
| 6. LEDs | [ADR-0007](../docs/decisions/ADR-0007-led-qblp655r-red.md) |

Firmware-relevant rules from these notes are collected in
[firmware/boards/earring_flex/README.md](../firmware/boards/earring_flex/README.md).

1. **Solar cell: ANYSOLAR KXOB121K04F** (`KXOB121K04F-DATASHEET.pdf`)
   - Accepted for v1 even though it makes a large earring: 23 × 25 × 1.8 (±0.3) mm, 2.0 g.
     A smaller cell can follow in a later version.
   - Electrical (1 sun, 25 °C): VOC 2.76 V, ISC 50.2 mA, Vmpp 2.23 V, Impp 47.2 mA, Pmpp 105.3 mW.
     Vmpp/VOC ≈ 81 %, so the harvester MPPT ratio is set to 80 % (item 3).
   - VOC (2.76 V) is above the 1.8 V I/O rail, so the cell must never connect directly to a GPIO or IADC pin.
   - Pads are on the back of the cell. It covers its whole 23 × 25 mm footprint, so no parts can sit
     under it on the same side.
   - **Earring:** put it on the outward-facing flap of the folded flex, rotated 45° (ADR-0001).
   - Assembly: MSL 3 (bake per J-STD-033C if the bag is open). The vendor recommends **low-temperature
     Sn42/Bi58 paste with a 220 °C peak**, or hand soldering (5 s, < 400 °C).

2. **Storage: Seiko CPH3225A-2K chip supercapacitor**, N in parallel (`rev05-CPHCPM.pdf`)
   - 11 mF, 3.3 V max use voltage, ESR 160 Ω (AC, discharged), 3.2 × 2.5 × 0.9 mm, operating
     −20 to +60 °C, reflowable (no more than 2 reflow passes).
   - Parallel only, all cells on the AEM10330 STO pin. No series stacking (BAL pin to GND).
   - Energy per cap, the 2-hour cap count and the refill estimate are in
     [docs/power-budget.md](../docs/power-budget.md).
   - **Eval board:** 11 caps: 1 wired directly to STO and 10 through DIP switches. Set the cap count
     with the bank discharged, or with all caps at the same voltage: switching a discharged cap into
     a charged bank shares charge and loses energy mid-test (the 160 Ω ESR keeps the inrush safe).
   - **Eval board:** a jumper connects a 10 Ω resistor across the bank to drain it between tests.
     - Close every DIP switch while draining; caps that are switched out keep their charge.
     - Worst case (11 caps at 2.95 V) is ≈ 0.53 J. With the caps' combined ESR (≈ 15 Ω) in series,
       the resistor sees ≈ 0.15 W at first; the bulk MLCC adds a brief higher spike. Use a 1206 or
       larger, pulse-rated resistor.
     - Expect ≈ 10 s to drain (time constant ≈ 3 s), longer if the caps' DC resistance is above
       their 160 Ω AC ESR.
     - Leave the jumper open in normal use.
   - **Earring:** only the cap count that testing shows is needed.
   - BLE only runs while the cell is harvesting strongly, never from storage alone (ADR-0002). Radio
     bursts still pass through STO, because the AEM10330 refills LOAD from STO in short pulses. With
     160 Ω ESR per cap, those pulses could pull the STO pin below the 1.0 V cut-off when the caps are
     low. Add a low-leakage bulk MLCC at the STO pin, next to the AEM10330, to carry the bursts. It
     also filters switching ripple: Seiko warns that ripple charging degrades the cap.
     - Size: **47 µF (≥ 40 µF effective over 1–2.95 V)**. With BLE only under strong light, the
       sizing case is the dark, LEDs-only load (5 mA at 1 % duty): each LOAD top-up the AEM draws
       from STO is about 4 µC, and 40 µF keeps that droop under 100 mV, clear of VOVDIS.
     - The datasheet's ≥ 100 µF on STO applies only if the storage can be disconnected; one
       supercap is always wired directly.
   - **Eval board:** put the STO current-sense shunt (INA228) between the supercap bank and the STO
     pin, with the bulk MLCC on the pin side. The MLCC then serves the bursts and the shunt sees the
     bank's averaged current. The INA228 reads the bus voltage through a unity buffer, so its
     ~1 MΩ VBUS input adds no current to that reading.

3. **Energy harvesting PMIC: e-peas AEM10330** (`DS-AEM10330.pdf`, QFN-40 5 × 5 mm, MSL 1)
   - SRC = solar cell. STO = supercap bank (item 2). LOAD = the single system rail for BG27, ADXL366
     and LEDs.
   - **Eval board, SRC input:** a break-before-make SPDT slide switch selects the solar cell or the
     Qwiic cable's 3.3 V (the USB–I²C adapter that also powers the INA228s; there is no bench-supply
     header). The Qwiic branch has a ferrite bead and bulk capacitor at its entry, so the harvester's
     pulsed input current stays off the INA228 supply and I²C levels, then a series resistor so the
     stiff supply behaves more like a cell to the MPPT: about 14 Ω gives the cell's full-sun Impp
     ((3.3 V − 80 % MPPT point) / 47 mA); check the adapter's 3.3 V budget. Break-before-make
     because 3.3 V is above the cell's 2.76 V VOC and would drive current back into the cell. An
     INA228 measures source current and voltage between this selection and the SRC pin.
   - **Eval board, straps:** LOAD_CFG[1:0] on a DPDT slide switch (both bits change between 1.79 V
     and 2.5 V) and STO_CFG[1] on an SPDT slide switch (the only bit that differs between the
     2.95 V preset and custom mode). The other straps are fixed. The custom-mode resistors (below)
     stay off the switches; they connect through solder jumpers.
   - **Strap levels:** the configuration pins read HIGH when floating (internal pull-ups), so HIGH
     straps are left open, LOW straps go to GND, and each switch's HIGH throw is left open. The
     AEM10330 re-reads them every 1.3 s (EN_SLEEP every 167 µs, EN_STO_CH continuously), so switch
     changes apply while it runs.
   - **LOAD_CFG[1:0] = H L → VLOAD,TYP = 1.79 V** (MIN 1.64 / MID 1.75 / MAX 1.82 V). The output
     supplies 30 mA in low-power mode.
   - **STO_CFG[3:0] = L H L H → single-cell supercapacitor preset: VOVCH 2.95 V, VCHRDY 1.20 V,
     VOVDIS 1.00 V.** This keeps the cap well under its 3.3 V rating, and lower charge voltage also
     slows ageing.
   - **Custom-mode resistors R9–R12** (VSTO → R9 → STO_OVDIS → R10 → STO_RDY → R11 → STO_OVCH → R12 →
     GND), datasheet section 6.2. Values follow its equations: RT = R12 + R11 + R10 + R9,
     1 MΩ ≤ RT ≤ 100 MΩ, VOVDIS ≥ 1 V, VOVCH = RT / R12, VCHRDY = RT / (R12 + R11),
     VOVDIS = RT / (R12 + R11 + R10).
     - **Eval board:** fitted, with E96 1 % values stocked at JLC, and connected by open 2-pad
       solder jumpers:

       | Part | Value | Between |
       |---|---|---|
       | JP2 | open | STO → R9 (stops the divider current when open) |
       | R9 | 1.58 MΩ | → STO_OVDIS tap |
       | JP3 | open | STO_OVDIS pin ↔ tap |
       | R10 | 5.9 MΩ | → STO_RDY tap |
       | JP4 | open | STO_RDY pin ↔ tap |
       | R11 | 17.8 MΩ | → STO_OVCH tap |
       | JP5 | open | STO_OVCH pin ↔ tap |
       | R12 | 11.5 MΩ | → GND |

       | Threshold | Value | Target |
       |---|---|---|
       | VOVCH | 3.20 V | 3.2 V, under the cap's 3.3 V rating |
       | VCHRDY | 1.26 V | 1.25 V |
       | VOVDIS | 1.05 V | 1.05 V (≥ 1 V) |
       | RT | 36.8 MΩ | 87 nA at 3.2 V |

       ≈ 20 % more energy per cap than the 2.95 V preset.
     - **Custom mode:** close JP2–JP5 and set SW3 to 1-2 (STO_CFG = L H H H). **Presets:** all
       four open, so the three pins float as the datasheet requires and the divider draws nothing.
     - The taps reach up to VSTO / VOVDIS ≈ 3.1 V at full charge, above the 2.75 V absolute
       maximum listed for these pins. That is inherent to the datasheet's own circuit (the current
       is under 100 nA through ≥ 1 MΩ); confirm with e-peas if it matters.
     - **Earring:** strap it for whichever mode testing chooses.
     - Keep these high-impedance nodes short and away from LIN/LOUT.
   - Other configuration :
     - R_MPP = H L L (80 %).
     - **T_MPP = L L (5.19 ms wait / 280 ms period)**, both pins to GND:

       | T_MPP | Wait + measure / period | Time not harvesting | Follows a light change in |
       |---|---|---|---|
       | **L L (chosen)** | 5.19 ms / 280 ms | 1.9 % | ≤ 0.28 s |
       | L H (datasheet example) | 70.8 ms / 4.5 s | 1.6 % | ≤ 4.5 s |
       | H L | 280 ms / 17.9 s | 1.6 % | ≤ 18 s |

       - Charging is mostly from a hand-held phone torch for 10–20 s, so tracking speed matters
         more than the 0.3 % extra measuring time.
       - **Open question:** whether the AEM10330 isolates CSRC (BUFSRC) from SRC during the wait.
         If it does, only the cell's own capacitance is charged and LL settles fully even in room
         light. If not, the short wait under-reads VOC in dim light and the operating point
         drifts down (room light at ~80 µA would then harvest almost nothing; LH is the fallback).
       - **Eval bench check:** cell under ordinary room light, LL. SRC staying near 1.6–1.8 V
         means CSRC is isolated; SRC drifting toward ~0.1 V over a few seconds means it isn't.
         Also time a torch charge of the bank from 1.0 V to 2.95 V.
     - EN_HP = L (low-power mode).
     - EN_STO_FT = GND: VOC is far below 5 V, so feed-through is never used.
     - EN_STO_CH floating (internal pull-up: storage charging on).
     - BAL = GND; ZMPP floating (ratio MPPT).
     - CS_IN tied to SRC: it is the cold-start input (275 mV, 6 µW while STO < VCHRDY), so the
       harvester can start from the cell with storage empty. The datasheet's cold-start section and
       typical circuits connect it to SRC; leaving it floating would likely prevent cold start.
     - STO_PRIO: H, floating (storage first). A cold board stays dark until STO reaches VCHRDY.
     - EN_SLEEP: pulled up to LOAD through 10 MΩ, so SLEEP is enabled by default; it cannot float.
       In SLEEP the DC-DC stops and nothing is harvested, so the BG27 pulls EN_SLEEP low while
       light is available and before LED or radio bursts (the DC-DC takes up to 1 ms to wake). The
       pull-up's 0.18 µA flows only while EN_SLEEP is held low. **Eval board:** JP1 to GND
       disables sleep for programming and bench tests.
   - External parts:
     - LDCDC 10 µH (≥ 1 A peak, ≥ 10 MHz SRF, low DCR).
     - CSRC 22 µF (≥ 13 µF after derating): C9 is a 10 V part (Murata GRM188R61A226ME15D, as in
       e-peas's reference BOM), since SRC reaches 3.3 V on the Qwiic supply and a 6.3 V 0603 part
       can derate below 13 µF there.
     - CINT 10 µF (≥ 5 µF).
     - CLOAD 47 µF (≥ 13 µF).
     - Layout: short LIN/LOUT with no ground pour under the inductor, and caps tight to the pins.
   - **Status pins:** ST_LOAD, ST_STO_RDY and ST_STO_OVDIS swing to VLOAD. ST_STO_RDY and
     ST_STO_OVDIS go straight to GPIOs. ST_STO swings to VSTO (up to 2.95 V), above the BG27's I/O
     rail, so it stays on a test point; ST_STO_RDY and ST_STO_OVDIS cover the same thresholds.
     **Eval board:** test points on every AEM10330 output (status pins, SRC, STO, LOAD). ST_LOAD
     goes only to its test point, since the BG27 runs only while LOAD is on. ST_STO_OVDIS adds
     little either: once the AEM10330 cuts LOAD the BG27 is off anyway, so it is on its test point
     (TP7) only and its pin went to the LFXO crystal.
   - **Sensing for the BLE / charge-level feature**:
     - Supercap level: VSTO → high-value divider (≥ 10 MΩ total, ratio so 2.95 V reads < 1.7 V) →
       IADC pin, with ~100 nF at the ADC node. Leakage ≈ 0.15 µA.
     - Strong-light detection: SRC → high-value divider (≥ 10 MΩ total, ratio so 2.9 V reads < 1.7 V)
       → IADC pin. It is fed by the cell, so it draws nothing from storage in the dark.
       **Eval board:** SRC reaches 3.3 V open-circuit on the Qwiic supply, so size its SRC divider
       so 3.3 V reads < 1.7 V.
     - **Open question:** multi-megaohm dividers can drift with humidity and sweat, which is one
       reason the AEM10330's pin straps were preferred over resistor strings. Alternatives: a
       low-value divider switched on by a GPIO only while measuring, or the AEM10330 status pins.
       **Eval board:** fit both the high-value and the GPIO-switched dividers on STO and compare.
     - **Eval board, as drawn:**
       - SRC: one always-on divider, 1.5 MΩ + 1.5 MΩ with 100 nF at the tap, straight to PA00
         (IADC0 and ACMP0). 1.1 µA at 3.3 V, all from the cell.
       - STO: an always-on 10 MΩ + 10 MΩ divider with 100 nF (0.15 µA from storage) and a
         100 kΩ + 100 kΩ divider switched on the rail side by U7, a TPS22916B load switch (YFP
         DSBGA-4 0.78 × 0.78 mm; off 10 nA typ, on 0.5 µA, ON high from 1 V, 60 mΩ, fast turn-on
         140–250 µs, 150 Ω output discharge) driven by SNS_EN. JP8 picks which tap reaches PB02:
         A–C (switched) is bridged in copper by default; cut it and bridge B–C for the always-on
         tap. The 10M divider draws its 0.15 µA either way. The switch sits on the rail side because a low-side switch would
         leave the ADC pin at the rail voltage, above IOVDD, while off.
       - All dividers have a ratio of 0.5 (3.3 V reads 1.65 V). SNS_EN has a 1.5 MΩ pull-down in
         addition to the switch's smart pull-down, which lets go once ON has been driven high.
         IADC: internal 1.21 V reference with analog gain 0.5 (2.42 V full scale).
     - **100 nF on the always-on taps.** The IADC samples 0.9 pF (gain 0.5) at fADC/4, an
       average load of ≈ 4.4 MΩ at 250 kHz, comparable to the 0.75–5 MΩ source, so it needs the
       reservoir. Since the divider is always on, the cap is always charged and needs no wait.
       STO's 0.5 s time constant only slows tracking.
     - **Why SRC is 1.5 MΩ + 1.5 MΩ, not 10 MΩ + 10 MΩ** (2026-12-24). The cell feeds it, so the
       1.1 µA costs storage nothing in the dark and ≈ 1.4 % of harvest in room light (~80 µA); it is
       negligible under a torch. In exchange, leakage from humidity shifts it about seven times
       less, and τ = 75 ms tracks light in ~0.2 s. τ is kept well above 5 ms: the AEM10330 lets SRC
       rise to VOC for 5.19 ms every 280 ms. With τ = 5 ms that step (≈ 0.28 V at the tap in bright
       light) would reach ≈ 0.18 V, enough to trip ACMP0 several times a second near threshold.
       At 75 ms it is ≈ 20 mV. STO stays 10 MΩ + 10 MΩ: it drains storage all night.
     - **Why SRC has no switched divider.** At 1.5 MΩ the humidity concern is much smaller, PA00
       must stay on an always-on tap for the ACMP0 wake, and U3 (INA228 VBUS through the U1 buffer)
       already gives an unfiltered SRC reading.
     - **STO switched tap has no cap:** it is readable ≈ 0.3 ms after SNS_EN goes high, and its
       50 kΩ source reads ≈ 1 % low at that IADC load (calibrate, or slow the ADC clock).
     - **Why TPS22916B, not TPS22917** (2026-12-28): same 10 nA off / 0.5 µA on and 1 V ON
       threshold, in a 0.78 mm WCSP instead of SOT-23-6, with no CT or QOD pins to tie off. B is the
       fast, active-high version with output discharge (C is ≈ 10× slower to turn on, N has no
       discharge, L is active-low with 10× the off current). JLC C2150095.

4. **Accelerometer: ADI ADXL366** (`adxl366.pdf`, 12-terminal LGA 2.2 × 2.3 × 0.87 mm)
   - **VS and VDDIO both on the AEM10330 1.79 V rail** (part range 1.1–3.6 V). Resistance between VS and
     VDDIO must be ≤ 10 Ω.
   - Decoupling: 0.1 µF on VS, 0.1 µF on VDDIO, and **0.2 µF (use 0.22 µF) on VREG_OUT**. The last
     one is required. All 0201; VREG_OUT uses a 10 V X5R ±10 % part (≥ 0.198 µF before DC bias).
   - ADC_IN: unconnected or to GND.
   - **INT1 and INT2 both go to EM4WU-capable pins** on the BG27 QFN32, one on port B and one on
     port C (2026-12-29). The ADXL366 can route any of its interrupt sources to either pin, so only
     one of them needs the port A/B path to PRS/LETIMER in EM2:
     - **INT1 → PC00 (GPIO.EM4WU6, EXTI 0)**: wakes from EM4, and interrupts in EM2/EM3 as an
       EM4WU pin (RM: "All EM4 wake-up pins are also available as interrupts in EM0/1/2/3"), but
       can't feed PRS or LETIMER in EM2.
     - **INT2 → PB01 (GPIO.EM4WU3, EXTI 1)**: wakes from EM4 and can also feed PRS/LETIMER in EM2.
       Map the function that drives the LEDs directly (e.g. activity) to INT2.
     - This frees PA05 (EM4WU0) and lets the SPI move up one pin to PC01–PC04.
     - INT pins are push-pull with bus keepers, so no pull resistors are needed.
     - **Eval board:** test points on INT1, INT2 and the four SPI lines, and a 1.5 MΩ pull-up on CS
       so the part stays deselected while the BG27 pins float (reset, programming). Bus keepers
       cover only SCLK, INT1 and INT2. The pull-up draws 1.2 µA only while CS is low.
   - Interface: **SPI, 4-wire**, mode 0, 1–8 MHz, on port C pins.
     I²C is the fallback if pins run short.
   - Power-on reset: VS must fall below VRESET (50 mV) for ≥ 300 ms before power returns, and rise
     from 0 to 90 % within 4 ms. A slowly decaying LOAD rail may not guarantee this. Firmware must issue a soft reset (0x52 → SOFT_RESET) on
     every MCU boot.
   - Wake-up mode ≈ 191 nA; step counter +120 nA.
   - Mount on a stiffened, non-flexing section so board bending does not cause false triggers.

5. **BLE SoC: Silicon Labs EFR32BG27C140F768IM32-B** (`efr32bg27-datasheet.pdf`, `efr32xg27-rm.pdf`, `an0002.2-...pdf`)
   - QFN32 4 × 4 mm, 0.4 mm pitch. Buck variant, 8 dBm max TX, 768 kB flash / 64 kB RAM, 18 GPIO.
   - **Powered directly from the AEM10330 1.79 V rail, DC-DC not used:**
     - DVDD shorted to VREGVDD, VREGSW left floating, VREGVSS to GND.
     - AVDD, IOVDD, RFVDD and PAVDD on the same rail.
     - Datasheet minimum in this mode is **1.71 V** on DVDD, AVDD, IOVDD, RFVDD and PAVDD. The
       AEM10330 normally holds 1.75–1.82 V, but its VLOAD,MIN is 1.64 V, so the margin is only
       ~40 mV. Verify on the bench under radio peaks. The fallback is LOAD_CFG = L H (2.50 V) with
       the DC-DC still unused (that mode allows up to 3.8 V). The earring board gets only the
       option eval testing selects.
     - **Eval board:** DC-DC not used either, with no inductor or buck output cap. The BG27 draws
       little next to the LEDs, so the buck's saving at 2.5 V is estimated from the datasheet
       after bench tests instead of built.
       - DC-DC bypass mode (inductor fitted, DC-DC parked in bypass) was rejected: the datasheet
         asks for VREGVDD ≥ 1.8 V in bypass vs. 1.71 V with DVDD shorted, and the bypass switch
         adds 1.75–3 Ω.
     - **Eval board supply jumpers:** 1V79 enters the mcu, accel and leds sheets as `1V79_IN` and
       passes a 2.54 mm 2-pin header on that sheet (JP9, JP10, JP11; JP16 on the boost sheet; shunts fitted) before
       becoming the block's own `1V79`. Pull a shunt to measure
       that block's current with an ammeter across the pins, or to run without the LEDs.

       | Jumper | Block | Net on the block side |
       |---|---|---|
       | JP9 | mcu (BG27, its decoupling, J2 VTARGET) | `/mcu/1V79` |
       | JP10 | accel (ADXL366, R24 CS pull-up) | `/accel/1V79` |
       | JP11 | leds (D1–D3 anodes through SW5 at 1-2) | `/leds/1V79` |
       | JP16 | boost (U10 input and EN) | `/boost/1V79` |
   - Decoupling per AN0002.2:
     - VREGVDD/DVDD: 10 µF + 0.1 µF.
     - DECOUPLE: 1 µF (X7R/X8L, ≤ 2.75 µF incl. tolerance), + optional 0.1 µF.
     - AVDD: 1 µF + 10 nF.
     - IOVDD: 1 µF only. AN0002.2 also lists 0.1 µF; dropped, since in 0201 it has about the
       same ESL as the 1 µF (as for RFVDD/PAVDD below). Keep the 1 µF right at pin 30.
     - RFVDD and PAVDD: each ferrite + 1.0 µF + 120 pF. AN0002.2 also lists 100 nF on each;
       dropped to save space near the RF match.

       | Part | Job | Why it stays / goes |
       |---|---|---|
       | Ferrite (1k@100M) | Isolates the radio supply from 1V79 both ways | Stays |
       | 1 µF | Local store behind the bead for TX current steps; low-pass with the bead | Stays |
       | 100 nF | Mid band (MHz to ~100s of MHz) | Dropped: in 0201 it has about the same ESL as the 1 µF, so above ~10 MHz the two behave alike |
       | 120 pF | Self-resonant near 2.4 GHz: shorts RF at the pin | Stays, placed nearest the pin |

       - Not done (yet): one bead + 1 µF shared by RFVDD and PAVDD, with a 120 pF at each pin.
         Saves two more parts, but PA current steps would reach RFVDD (HFXO, synthesiser).
         Try it on the eval board before the earring.
     - Size: 0201 for every cap of 1 µF or less, on the eval board too, so it tests the earring's
       parts. The 1 µF parts are 10 V X5R, which lose less to DC bias at 1.79 V than 6.3 V ones.
       Exception: DECOUPLE stays 0402 X7R. The datasheet asks for ≥ 0.6 µF after tolerance and
       DC bias, and no 0201 part reaches that.
   - **Clocks:**
     - **38.4 MHz HFXO crystal fitted**: ±50 ppm over temperature and ageing, ESR ≤ 60 Ω.
       Part: NDK NX1612SD-38.4MHZ-EXS00A-CS12755, 1.6 × 1.2 mm.

       | Spec | NX1612SD | BG27 needs |
       |---|---|---|
       | ESR max | 50 Ω | ≤ 60 Ω |
       | Tolerance + temp. + 1st-year ageing | ±10 + ±12 + ±0.7 ppm | ±50 ppm |
       | CL | 8 pF (set CTUNE for 8 pF) | tested at 10 pF |
       | Temperature | −30 to +85 °C | — |

       - Pins: 1, 3 crystal; 2 thermistor + cover; 4 thermistor. `Crystal_GND24` symbol: pins 2
         and 4 on GND, which grounds the cover; the unused thermistor sits between GND and GND.
       - Rejected: ECS-384-8-48-CKY (1.2 × 1.0, ESR 100 Ω, not at JLC); TKD SX16Y038400BA1T004
         (1612, series sheet gives ESR 80 Ω max at 32–52 MHz).
       On-chip tuning caps, so no external load caps. HFXO pins are limited to 1.4 V.
     - **No LFXO** on the earring. Low-frequency timing comes from the LFRCO. Its precision mode
       (±500 ppm, recalibrated from the HFXO) is used when BLE is active; plain LFRCO or ULFRCO
       otherwise. PD00/PD01 are freed for GPIO.
     - **Eval board:** a 32.768 kHz crystal (Y2; CL 7 pF, ESR ≤ 100 kΩ; LFXO GAIN 1, no external
       caps since the tuning caps are on-chip) is always on PD00/PD01. This compares LFXO and
       LFRCO timing and current.

       | LFXO | PD00 / PD01 |
       |---|---|
       | On | Crystal; don't probe (~10 pF probe stops it) |
       | Off (default) | Push-pull GPIO outputs for slow debug signals, probed at Y2's tabs |

       - The footprint adds a 0.8 mm tab above pad 1 and below pad 2 (Cu + mask opening, no
         paste), each on a short 6 mil neck under the mask, so solder stays on the crystal pads.
       - At a few Hz the crystal is ≈ 1 pF between the pins. An edge on one pin couples a short
         spike into the other: keep both as outputs, and no edge interrupt on either.
       - Port D pins hold their state in EM2 but only toggle while awake.
       - Keep the tabs clean: flux residue leaks at the LFXO's high impedance.
   - Expected current at 1.8 V, DC-DC off:
     - EM2: ≈ 2.2 µA (full RAM, RTC on LFRCO).
     - EM4: ≈ 0.14 µA.
     - Radio: roughly 5–7 mA when active (estimate scaled from the 3 V buck figures). Keep TX at
       ≤ 0 dBm.
   - **Antenna: PCB trace or chip antenna, TBD.** Poor efficiency is acceptable because the phone is
     held next to the earring.
     - QFN32 matching network from the datasheet: L1 2.0 nH, C1 1.6 pF, L2 3.2 nH, C2 18 pF.
       Inductors in 0201: Murata LQP03HQ2N0B02D (2.0 nH) and LQP03HQ3N2B02D (3.2 nH), ±0.1 nH.
     - **No extra antenna matching on either board:** the datasheet network feeds the antenna
       directly, with no π-pad. A little mismatch costs some range, which doesn't matter with the
       phone held next to the earring.
     - **Eval board:** ANT2012LL13R2400A chip antenna, fed straight from the datasheet match.
     - Copper keepout on all layers under and around the antenna.
   - EM2 low-energy rules: LETIMER/PRS outputs and EM2 wake inputs only work on **ports A and B**
     (PA00–PA06, PB00–PB02 on QFN32). PRS GPIO inputs only from EXTI 0–7.
   - Debug: SWCLK PA01, SWDIO PA02, optional SWV PA03, RESETn, plus GND and VTARGET (= rail).
     Most debuggers only sense VTARGET as the I/O reference and don't power the board, so the rail
     must already be up for programming.
     - **Eval board:** Mini Simplicity header (1.27 mm 2 × 5) for the Simplicity Link Debugger:
       1 VTARGET, 2 GND, 3 RST, 7 SWDIO, 8 SWCLK; SWO, VCOM and PTI unused. Never switch on the
       debugger's 3.3 V target supply, which would back-feed 1V79. Power SRC from the Qwiic 3.3 V (source switch on Qwiic,
       item 3), so LOAD comes up through the AEM10330 as normal and nothing is back-fed.
     - **Earring:** charge from light, or use a rail test pad only if e-peas confirms that
       back-feeding LOAD is allowed.
   - Pin plan. **Eval board (final, GPIO map table on the mcu sheet):**
     - Allocation follows the placement (2026-12-29). SWCLK/SWDIO (PA01/PA02) and RESETn all run
       to J2 at the top right, which fences in PA00 and PB00–PB02. PA00 keeps SNS_SRC, whose
       divider (R19/R20, TP9, C24) now sits inside that area under J2; the SRC feed into R19 is
       the one track that has to cross SWD. PB00–PB02 carry slow signals that change layer at the
       pin (SNS_EN, INT2, SNS_STO). The top-row pins left of SWD fan out straight up: PA03–PA05
       to the LEDs in the same left-to-right order as D1–D3, PA06 west to R8 and the harvester.
     - PA00 SNS_SRC: IADC0 and ACMP0 (analog bus AEVEN0 → IADC0, AEVEN1 → ACMP0). ACMP0 compares it
       with its 1.25 V reference divider in EM2 (≈ 81 nA + 66 nA) and wakes the BG27 on strong
       light, so no periodic ADC sampling is needed.
     - PA01/PA02 SWCLK/SWDIO (SWV on PA03 dropped).
     - PA05, PA04, PA03 LED0, LED1, LED2: LETIMER0.OUT0/OUT1 and a PRS channel, all usable in EM2.
     - PA06 EN_SLEEP (output state held in EM2); PB00 SNS_EN.
     - PC00 ACC_INT1 (EXTI0, EM4WU6); PB01 ACC_INT2 (EXTI1, EM4WU3). EXTI0–3 map only to
       pins 0–3 and EXTI4–7 to pins 4–7; these use EXTI0 and EXTI1, so they don't clash.
     - PB02 SNS_STO: IADC0 (analog bus BEVEN0 → IADC0).
     - PC01–PC04 SPI on USART0 (EM0/EM1 only; port C keeps the A/B pins free).
       Order PC01 CS, PC02 CIPO, PC03 COPI, PC04 SCLK: the same order as before (shifted up one
       pin for INT1 on PC00), which matches the ADXL366 pads as placed. USART0 can route to any
       port C pin.
     - PC05 ST_STO_RDY (EM4WU7, optional EM4 wake).
     - PD00/PD01: LFXO crystal, or slow debug outputs probed at its tabs with the LFXO off (see Clocks).
     - **Earring:** same scheme; LEDs on PA00, PA04, PA06, PB00, PB02 (+ PA03 if SWV is dropped).

6. **LEDs: QT Brightek QBLP655R-R03-S2897**, eval board 3, earring quantity TBD (`QBLP655R-R03-S2897.pdf`)
   - Reverse-mount 1205 (3.2 × 1.2 × 1.1 mm), AlInGaP red, λD 618 nm typ, 140° viewing angle.
   - At 3 mA: VF 1.8 typ / 2.2 max (bin 1.6–2.2 V), IV 80 typ / 41 min mcd.
   - Absolute max: IF 30 mA, VR 5 V, operating −40 to +80 °C.
   - **Earring:** mounted on the inner side of the flex, shining out through a cutout.
     **Eval board:** same footprint, shining through a hole in the rigid board.
     Footprint *(from earlier review)*:
     - Rounded-square cutout 1.7 × 1.6 mm, R0.3, drawn on the outline layer (not a drill).
     - Pad inner edges ≥ 1.15 mm from LED centre (JLC flex: ≥ 0.3 mm copper-to-cutout).
     - Coverlay opening +0.1 mm around the cutout.
     - Confirm the lens base size against QT's STEP model before ordering.
     - On thin flex the lens stands ~0.7 mm proud unless a stiffener ring is added.
   - Current is set by the LED's VF curve and the GPIO's output resistance at 1.79 V: ≈ 1 mA
     typical, a few mA for a low-VF bin. If the rail is raised to 2.5 V, a current-limit resistor of
     R ≈ (2.5 − 1.8) V / 3 mA ≈ 220 Ω is needed.
   - **Eval board:** each LED has a 500 Ω trimmer in series, with a jumper across it to short it,
     and a test point on the GPIO side for checking glitter waveforms. 500 Ω covers the 2.5 V
     fallback. The jumpers are fitted by default (0 Ω, as on the earring).
   - **Earring:** a series resistor position only if eval testing shows it's needed.
   - **Eval board LED boost (option):** SW5 (SPDT, break-before-make) puts the LED anodes (`VLED`)
     on 1V79 through JP11 (1-2, default, as on the earring) or on `VBOOST` from the boost sheet (2-3).
     - U10 TPS612994YBHR (LCSC C22427463): 95 nA IQ, 100 mA (80–120 mA) average input current
       limit. The AEM10330 LOAD supplies ~60 mA typ, so a lower limit keeps a short or a trimmer at
       0 Ω from pulling 1V79 below the BG27's 1.71 V. The standard 1.2 A TPS61299 allows 500 mA
       average between 1.8 and 2.5 V out and is not used.
     - VOUT set by R25 on VSEL, read at start-up only: 294k = 2.0 V (fitted), 237k = 2.2 V; no
       2.1 V step. 2.0 V cuts the GPIO-side drop and still lets a GPIO high (1.79 V) turn the LED
       off; 2.2 V covers the whole VF bin. EN tied to the input: JP16 powers and enables it.
     - L4 1 µH Murata DFE18SAN1R0MG0L (C560043; 1.6 × 0.8 × 0.6 mm metal alloy, Isat 2.1 A,
       DCR 128 mΩ). Smaller 1 µH parts are multilayer ferrite with ≥ 300 mΩ or saturate below the
       ~350 mA peaks; the extra DCR over a 2016 part costs about 1 % at LED currents.
       The inductor ripple is a fixed ~350 mA per pulse at any limit; the limit sets the pulse
       rate. C48 22 µF on the input supplies the peaks so the AEM and an ammeter at JP16 see
       the average. C49 22 µF on VOUT (≥ 4 µF effective). Start-up runs at ~80 mA average for
       < 1 ms (C48 and the 1V79 caps cover it).
     - Footprint `Texas_DSBGA-6_0.88x1.268mm_Layout2x3_P0.4mm` (0.4 mm pitch, 0.2 mm NSMD pads).
     - **Earring candidate:** TPS612993 (50 mA, 38–62 mA limit, same package), not stocked at
       JLC; TPSM81299 module (inductor inside) once its low-limit versions reach production.
   - Driven straight from BG27 port A/B GPIOs, GPIO → (series resistor) → cathode, anode to the
     AEM10330 1.79 V rail.
   - Red only, because of the 1.8 V rail. Blue, green and white LEDs need ≈ 2.7–3 V and are not
     possible without changing the rail.
