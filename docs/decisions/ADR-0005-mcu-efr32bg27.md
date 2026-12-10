# ADR-0005: BLE SoC: Silicon Labs EFR32BG27C140F768IM32-B

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, eval-rigid, all firmware (RTOS, toolchain)

## Context

A BLE microcontroller drives the LEDs, reads the accelerometer and talks to the phone. Most of the
time it only needs to play a glitter pattern, so the key question is whether it can **drive LED
patterns autonomously in deep sleep**, from a 32 kHz clock with the CPU off, triggered by the
accelerometer interrupt. It must also run from the harvester's 1.79 V rail and fit an earring.

The SoC survey behind this decision was done when storage was a ~1.5 V cell, so "runs from a
~1.5 V cell" was one criterion then. With the AEM10330's 1.79 V rail (ADR-0004), what matters now
is whether the part runs at 1.79 V.

## Options considered

| Option | Autonomous LED patterns in deep sleep | Other notes |
|---|---|---|
| **EFR32BG27C140F768IM32-B** (chosen) | **Yes:** PRS (12 async channels) + LETIMER from the 32 kHz clock in EM2 | QFN32 4 × 4 mm, 0.4 mm pitch. 768 kB flash, 64 kB RAM. Runs from 1.71 V with its DC-DC unused. At 1.8 V: EM2 ≈ 2.2 µA, EM4 ≈ 0.14 µA. Mainline Zephyr support. |
| EFR32BG27 WLCSP boost variant (C320F768GJ39) | Yes (same die) | 2.3 × 2.6 mm WLCSP with a boost DC-DC from 0.8 V. First pick in the survey for a 1.5 V cell. Dropped: WLCSP needs via-in-pad, which the flex doesn't offer, and its 0.8–1.7 V boost input doesn't fit the 1.79 V rail. |
| EFR32BG22 / BG22E (QFN32) | Yes (PRS + LETIMER) | 32 kB RAM: workable but tight for a Zephyr BLE peripheral. BG22E's fast cold start helps battery-less designs, little benefit with storage. |
| EFR32BG29 | Yes | 256 kB RAM. Studied in WLCSP45 with a 1.2–1.7 V boost input. Fallback if 64 kB RAM proves too small. |
| EFR32BG2B | Yes | Integrated LED boost and 4-channel LED sink (would allow blue/white LEDs). Buck-only (≥ ~1.8 V), QFN40/48, not yet released at the time of the survey. |
| Nordic nRF52805 | Partly: PPI, but no 32 kHz PWM; patterns need RTC → PPI → GPIOTE toggles | 2.48 × 2.46 mm WLCSP designed for two-layer boards, so no via-in-pad needed. 192 kB flash, 24 kB RAM, which is tight for Zephyr BLE. |
| Nordic nRF54LV10A | Limited: the nRF54L sleep-domain PWM (GRTC) is one pin, 8-bit, fixed 128 Hz | 1.2–1.7 V supply and GPIO: can run straight from a low-voltage cell, but **not from the 1.79 V rail**, and a 1.7 V GPIO can't light the red LEDs (VF 1.8 V typ). CSP29 (1.9 × 2.3 mm) or QFN48. 192 kB RAM. |
| Nordic nRF54L15 / L10 / L05 | Limited (as above); the main PWM needs the 16 MHz clock | DPPI event routing. |
| ST STM32WBA | Possible via LPBAM (queued DMA sequences in Stop mode) | Heavier to set up; higher sleep current. |
| onsemi RSL15 | Unverified (always-on PWM in Smart Sense mode) | nA-class sleep, 1.2–3.6 V supply. No Zephyr support. QFN40. |
| TI CC26x2 | Yes (programmable sensor controller) | Separate processor in low power mode; no small package. |
| Infineon CYW20829 / PSoC 63 | Logic only (Smart I/O) | 4.5–7 µA deep sleep, ≥ 1.7 V, large packages. |
| Microchip PIC32CX-BZ2 / BZ3 | Yes (Event System, "SleepWalking") | ~0.5–0.7 mA while peripherals run in standby. |

## Decision

Use the EFR32BG27C140F768IM32-B, powered directly from the 1.79 V rail with no LFXO. Reasons:

1. **Autonomous LED patterns in EM2.** The PRS (Peripheral Reflex System) and LETIMER generate GPIO
   output patterns from the 32 kHz clock while the CPU sleeps. The accelerometer interrupt can
   start them through PRS (GPIO EXTI 0–7). The CPU only wakes to change the pattern.
2. **Zephyr support.** Mainline Zephyr has BG27 boards, BLE (Zephyr host on Silicon Labs' link
   layer) and EM2 power management. Silicon Labs' own Simplicity SDK is the fallback.
3. **Small package that works on flex.** QFN32 4 × 4 mm, with no via-in-pad needed.
4. Runs directly from the 1.79 V rail with its DC-DC unused (ADR-0004).

## Consequences

- Firmware is planned on Zephyr. The BLE link layer is a binary blob from Silicon Labs; the host is
  Zephyr's. Zephyr has no generic PRS API, so PRS is configured through the Silicon Labs HAL.
- Check early that Zephyr's LETIMER PWM driver lets the chip reach EM2 while it runs, not just EM1.
- 64 kB RAM is enough for a simple configuration peripheral under Zephyr but leaves little spare;
  the BG29 is the fallback.
- Only ports A and B work in EM2 for LETIMER/PRS outputs and wake inputs, which constrains the pin
  plan (LEDs and accelerometer interrupts on ports A/B).
- 38.4 MHz HFXO crystal is still needed for the radio; PD00/PD01 are free for GPIO.
- Antenna (PCB trace or chip) is still TBD; poor efficiency is accepted.
- Full decoupling, clocks, debug and pin plan: [DESIGN-NOTES item 5](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet, reference manual and AN0002.2: see [references.md](../references.md).
- SoC survey: comparison of PPI/PRS-style event routing and sleep-domain PWM across Silicon Labs,
  Nordic, ST, onsemi, TI, Infineon and Microchip BLE SoCs.
