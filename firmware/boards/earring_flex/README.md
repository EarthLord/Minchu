# Board support: earring flex

Firmware rules that come from the hardware design. Source and full detail:
[hardware/DESIGN-NOTES.md](../../../hardware/DESIGN-NOTES.md)
(item numbers in brackets). The pin plan there is *proposed* until the schematic is final.

## Power

- The BG27 runs straight from the AEM10330's 1.79 V rail; keep the DC-DC unused unless the
  2.5 V fallback is fitted ([ADR-0004](../../../docs/decisions/ADR-0004-single-1v79-rail.md); item 5).
- Drive AEM10330 **EN_SLEEP** from a GPIO (proposed PD00). It is pulled up, so SLEEP is on by
  default, and nothing is harvested in SLEEP: pull it low whenever light is available and before
  LED or radio bursts (item 3).
- AEM10330 status pins ST_LOAD / ST_STO_RDY go to GPIOs (proposed PC05 for ST_STO_RDY; PC04 is now
  SCLK, so ST_LOAD needs another pin); ST_STO_OVDIS to a
  spare port A/B pin. ST_STO is not connected: it swings to VSTO (item 3).
- Supercap voltage is read on the IADC through a high-value divider (proposed PD01); a second
  divider from the solar cell detects strong light (item 3).
- **Enable BLE only while the cell is harvesting strongly** (e.g. a phone torch), never from
  storage alone ([ADR-0002](../../../docs/decisions/ADR-0002-storage-cph3225a-supercaps.md)).
- Keep BLE TX at ≤ 0 dBm (item 5).

## Clocks (item 5)

- 38.4 MHz HFXO is fitted. There is **no LFXO**.
- Use the LFRCO in precision mode (recalibrated from the HFXO) while BLE is active; plain LFRCO or
  ULFRCO otherwise.

## Low-energy pin rules (item 5)

- LETIMER/PRS outputs and EM2 wake inputs only work on ports A and B (PA00–PA06, PB00–PB02).
- PRS GPIO inputs only from EXTI 0–7.

## Accelerometer: ADXL366 (item 4)

- **Soft-reset on every boot** (write 0x52 to SOFT_RESET). A slowly decaying rail may not meet its
  power-on-reset condition.
- 4-wire SPI, mode 0, 1–8 MHz, on port C (proposed PC01–PC04, as on the eval board).
- INT1 → PC00 (EM4WU6, EXTI 0); INT2 → PB01 (EM4WU3, EXTI 1). Push-pull, no pull resistors. Only
  INT2 can feed PRS/LETIMER in EM2, so map the LED-driving interrupt to INT2.

## LEDs (item 6)

- GPIO sinks the cathode (LED on = pin low). Proposed pins: PA00, PA04, PA06, PB00, PB02
  (+ PA03 if SWV is dropped).

## Debug (item 5)

- SWCLK PA01, SWDIO PA02, optional SWV PA03, RESETn. The debugger does not power the board: the rail
  must be up (charged by light or supplied at the rail test pad).
