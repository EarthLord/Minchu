# ADR-0006: Accelerometer: Analog Devices ADXL366

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, firmware `adxl366` driver

## Context

The glitter reacts to head movement. The accelerometer must detect motion on its own and wake the
MCU, at a current far below the system's sleep budget, in a tiny package.

## Options considered

| Option | Notes |
|---|---|
| **ADXL366** (chosen) | 12-terminal LGA 2.2 × 2.3 × 0.87 mm. Motion wake-up mode ≈ 191 nA. Supply 1.1–3.6 V. Two interrupt pins. |
| ADXL363 (earlier design) | LGA-16 3 × 3 mm. Wake-up mode ≈ 270 nA. |
| ST LIS2DW12 | Earlier first choice; dropped there only because no KiCad symbol was installed. |
| ST LIS2DE12 / LIS2DH / LIS2HH12 | Rejected earlier: ≥ 2 µA. |

## Decision

Use the ADXL366 over 4-wire SPI, both interrupts wired to wake-capable pins. Compared with the
ADXL363 it is smaller and draws less in wake-up mode.

## Consequences

- Runs from the 1.79 V rail (VS and VDDIO).
- **Firmware must soft-reset it on every boot**: a slowly decaying rail may not satisfy its
  power-on-reset requirement.
- Must sit on a stiffened, non-flexing part of the flex, or bending will cause false triggers.
- Pins and decoupling: [DESIGN-NOTES item 4](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md).
- To measure: wake-up thresholds that catch head movement without false triggers.
