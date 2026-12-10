# ADR-0005: BLE SoC: Silicon Labs EFR32BG27C140F768IM32-B

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, eval-rigid, all firmware (SDK, toolchain)

## Context

A BLE microcontroller drives the LEDs, reads the accelerometer and talks to the phone. It must
sleep at very low current, run from the harvester's rail, and be small enough for an earring.

## Options considered

| Option | Notes |
|---|---|
| **EFR32BG27C140F768IM32-B** (chosen) | QFN32 4 × 4 mm, 0.4 mm pitch. 768 kB flash, 64 kB RAM, 18 GPIO, 8 dBm max TX. Runs from 1.71 V with its DC-DC unused (ADR-0004). At 1.8 V: EM2 ≈ 2.2 µA (full RAM, RTC on LFRCO), EM4 ≈ 0.14 µA. Can run without a 32 kHz crystal, using the LFRCO's precision mode. Silicon Labs Simplicity SDK. |
| Nordic nRF52832-QFAA (earlier design) | QFN-48 6 × 6 mm. Upstream Zephyr BLE support, widely stocked at JLCPCB. Needed a 32.768 kHz crystal. System ON idle ≈ 1.9 µA (not verified). |
| nRF52810 / nRF52811 | Rejected earlier: 24 kB RAM is tight for Zephyr BLE plus settings. |
| nRF52805 | Rejected earlier: WLCSP package only. |
| nRF54L15 | Rejected earlier: higher idle current (not verified). |

## Decision

Use the EFR32BG27C140F768IM32-B, powered directly from the 1.79 V rail with no LFXO.

> TODO(author): record the main reason for moving from the nRF52832 to the BG27.

## Consequences

- Firmware uses the Silicon Labs Simplicity SDK, not Zephyr.
- Only ports A and B work in EM2 for LETIMER/PRS outputs and wake inputs, which constrains the pin
  plan (LEDs and accelerometer interrupts on ports A/B).
- 38.4 MHz HFXO crystal is still needed for the radio; PD00/PD01 are free for GPIO.
- Antenna (PCB trace or chip) is still TBD; poor efficiency is accepted.
- Full decoupling, clocks, debug and pin plan: [DESIGN-NOTES item 5](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet, reference manual and AN0002.2: see [references.md](../references.md).
