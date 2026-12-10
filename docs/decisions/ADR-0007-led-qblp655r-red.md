# ADR-0007: LEDs: QT Brightek QBLP655R-R03-S2897, red, reverse-mount

- **Status:** Accepted (v1). Quantity TBD.
- **Recorded:** 2026-12-10
- **Affects:** earring-flex (cutouts, footprint), firmware `glitter` module

## Context

The LEDs are the whole visible product. They have to light from the 1.79 V rail (ADR-0004), be
driven straight from GPIOs, and show through the board.

## Options considered

| Option | Notes |
|---|---|
| **QBLP655R-R03-S2897** (chosen) | Reverse-mount 1205 (3.2 × 1.2 × 1.1 mm), AlInGaP red, 618 nm, 140°. At 3 mA: VF 1.8 V typ / 2.2 V max. Mounted on the inner side of the flex, shining out through a cutout. |
| One 1010 common-anode RGB LED (earlier design) | Needed a ≥ 2.8 V rail for blue/green. |
| Three 0402 LEDs, Kingbright APHHS1005 red/green/blue cluster (earlier design) | Same rail need; replaced the 1010 RGB, for which no footprint was installed. |

## Decision

Use red QBLP655R reverse-mount LEDs, each driven from a BG27 port A/B GPIO with a 0 Ω series
resistor (GPIO → 0 Ω → cathode, anode on the rail).

## Consequences

- **Red only** on this rail. Blue, green and white need ≈ 2.7–3 V.
- Current is set by the LED's VF and the GPIO's output resistance: ≈ 1 mA typical, a few mA for a
  low-VF bin. The 0 Ω position allows a current-limit resistor later.
- Each LED needs a board cutout with clearances and a coverlay opening; confirm the lens size
  against the vendor's STEP model before ordering.
- LED duty cycle drives the energy budget: ~1 mA at 1 % duty adds 10 µA per LED
  ([power-budget.md](../power-budget.md)).
- Footprint rules: [DESIGN-NOTES item 6](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md).
- To measure: perceived brightness vs. current and duty cycle.
