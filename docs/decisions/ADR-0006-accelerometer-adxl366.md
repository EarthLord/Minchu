# ADR-0006: Accelerometer: Analog Devices ADXL366

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, firmware `adxl366` driver

## Context

The glitter reacts to head movement. The accelerometer must detect motion on its own and wake the
MCU, at a current far below the system's sleep budget, in a tiny package that can be assembled on
flex.

## Options considered

| Option | Notes |
|---|---|
| **ADI ADXL366** (chosen) | 12-terminal LGA 2.2 × 2.3 × 0.87 mm. Motion wake-up ≈ 191 nA; on-chip step counter adds ≈ 120 nA. 1.1–3.6 V supply. Two interrupt pins, 512-sample FIFO. |
| ADI ADXL367 | Same package and pin-compatible. Wake-up ≈ 180 nA, standby ≈ 40 nA. No step counter (steps would have to be counted on the MCU). |
| ST LIS2DUX12 | LGA-12 2.0 × 2.0 × 0.74 mm. Ultra-low-power mode ≈ 3 µA, about 15× the ADXL parts. Pedometer, plus a machine-learning core and finite-state machine that could tell a nod from a head-shake or dancing and trigger different patterns without waking the MCU. |
| Bosch BMA530 | Smallest (1.2 × 0.8 × 0.55 mm), with a step counter, but ≈ 4.75 µA even in suspend. WLCSP, harder to assemble reliably on flex. |

## Decision

Use the ADXL366 over 4-wire SPI, with both interrupts wired to wake-capable pins. It draws
**nanoamps** in wake-up mode where the alternatives draw microamps, and still offers both motion
detection and step detection on-chip.

## Consequences

- **Step detection is unproven at the ear.** Step counters are usually tuned for wrist or hip
  placement. Evaluate it on the earring before relying on it for patterns.
- If step detection isn't useful, the pin-compatible ADXL367 can be fitted on the same footprint
  for ≈ 10 nA less.
- Runs from the 1.79 V rail (VS and VDDIO).
- **Firmware must soft-reset it on every boot**: a slowly decaying rail may not satisfy its
  power-on-reset requirement.
- There is no interrupt hold-off register. To limit glitter triggers to, say, one per 2 s, use loop
  mode with autosleep (TIME_INACT) and route the AWAKE state to an interrupt pin as a level signal.
- Must sit on a stiffened, non-flexing part of the flex, or bending will cause false triggers.
- Pins and decoupling: [DESIGN-NOTES item 4](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md).
- To measure: wake-up thresholds that catch head movement without false triggers; step counting
  at the ear.
