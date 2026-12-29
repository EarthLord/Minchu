# Board support: eval board

Pin map and setup for [hardware/eval-rigid](../../../hardware/eval-rigid/), taken from the mcu
sheet and checked against the netlist. Differences from the earring: 3 LEDs, DIP-switch and jumper
options, test points. The INA228 monitors are read by a PC through a USB–I²C adapter on a Qwiic
cable, not by the BG27. The same cable's 3.3 V can power the board through SRC for programming
(SW1 on Qwiic).

## Pin map (EFR32BG27C140F768IM32, QFN32)

| Pin | Signal | Peripheral, lowest EM | Use |
|---|---|---|---|
| PA00 | SNS_SRC | IADC0 + ACMP0, EM2 | SRC divider tap (÷2, always on). ACMP0 can wake from EM2 on strong light. |
| PA01 | SWCLK | Debug | Mini Simplicity (J2). |
| PA02 | SWDIO | Debug | Mini Simplicity (J2). |
| PA03 | SNS_EN | GPIO out, EM0 | High = TPS22916B (U7) on, powering the STO switched divider (JP8 A–C, the default). VOUT settles 140–250 µs after. |
| PA04 | LED0 | LETIMER0.OUT0, EM2 | D1 cathode: **low = LED on**. |
| PA05 | EN_SLEEP | GPIO out, held in EM2 | AEM10330 SLEEP control. Pulled up (SLEEP on); drive **low** while there is light and before LED or radio bursts. |
| PA06 | LED1 | LETIMER0.OUT1, EM2 | D2 cathode, low = on. |
| PB00 | LED2 | PRS async, EM2 | D3 cathode, low = on. |
| PB01 | ACC_INT2 | EXTI1, EM4WU3 | ADXL366 INT2, push-pull. The only accel interrupt that can feed PRS/LETIMER in EM2: map that function to INT2. |
| PB02 | SNS_STO | IADC0, EM2 | STO divider tap (÷2). |
| PC00 | ACC_INT1 | EXTI0, EM4WU6 | ADXL366 INT1, push-pull. Port C: interrupts in EM2/EM3 only through EM4WU6 (EM4WUEN), and no PRS. |
| PC01 | ACC_SPI.CS | USART0 CS, EM1 | ADXL366 SPI, mode 0, 1–8 MHz. Pulled up by R24, so the ADXL366 stays deselected while the pins float. |
| PC02 | ACC_SPI.CIPO | USART0 RX, EM1 | |
| PC03 | ACC_SPI.COPI | USART0 TX, EM1 | |
| PC04 | ACC_SPI.SCLK | USART0 CLK, EM1 | |
| PC05 | ST_STO_RDY | GPIO in, EM4WU7 | AEM10330: storage above VCHRDY. |
| PD00 | LFXO / debug | LFXTAL_O / GPIO out | Y2 always fitted. LFXO off: slow debug output, probed at Y2's pad-2 tab. Keep both PD pins as push-pull outputs (edges couple ~1 pF through Y2); no edge interrupts here. |
| PD01 | LFXO / debug | LFXTAL_I / GPIO out | As PD00; probed at Y2's pad-1 tab. |

## Clocks and power

| Item | Default | Option |
|---|---|---|
| HFXO | 38M4 crystal (Y1, NDK NX1612SD), ±50 ppm, CL 8 pF: set CTUNE for 8 pF, on-chip tuning caps | — |
| Low-frequency clock | LFRCO (precision mode when BLE runs) | LFXO: 32k768 (Y2), CL 7 pF, GAIN 1 |
| DC-DC | **Not used**: DVDD tied to VREGVDD on the board, VREGSW open, no inductor | None. Never enable the DC-DC on this board (SW2 at 2.5 V included) |
| Supply | 1V79 from the AEM10330 (1.64–1.82 V); BG27 minimum 1.71 V | 2.50 V via SW2 |

## Firmware notes

- **ADXL366:** issue a soft reset (0x52 → SOFT_RESET) on every MCU boot; a slowly decaying rail may
  not meet its power-on-reset conditions.
- **Sensing dividers** (SRC: always-on only; STO: JP8 picks which one reaches PB02, switched by default):
  | Divider | Ready | Note |
  |---|---|---|
  | Switched, STO only, 100k + 100k (JP8 A–C, default) | ≈ 0.3 ms after SNS_EN goes high | Reads ≈ 1 % low at the IADC's load: calibrate, or slow the ADC clock |
  | Always-on: SRC 1M5 + 1M5 (only option), STO 10M + 10M (JP8 B–C) | Always: C24/C25 hold the tap | SRC τ = 75 ms, STO τ = 0.5 s |
- **SRC tap and MPPT:** the AEM10330 opens the cell for 5.19 ms every 280 ms to sample VOC. At the
  SRC tap (τ 75 ms) each sample shows as a ≈ 20 mV bump. Read SRC as a short burst, or take the
  median of a few readings spread over > 280 ms. With the bank full, SRC rests at VOC (≈ 25 % higher).
- **IADC:** internal 1.21 V reference with analog gain 0.5, so 2.42 V full scale. The taps stay
  below AVDD (1V79).
- **Status pins:** ST_LOAD is on a test point only (the BG27 runs only while LOAD is on).
  ST_STO_OVDIS is on TP7 only (no GPIO).
