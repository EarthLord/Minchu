# ADR-0007: LEDs: QT Brightek QBLP655R-R03-S2897, red, reverse-mount

- **Status:** Accepted (v1). Quantity TBD.
- **Recorded:** 2026-12-10
- **Affects:** earring-flex (cutouts, footprint), firmware `glitter` module

## Context

The LEDs are the whole visible product. They have to light from the 1.79 V rail (ADR-0004) at
1–3 mA, driven straight from GPIOs with no headroom for a current-limit resistor, and look good
from the front.

## Options considered

| Option | Notes |
|---|---|
| **QT Brightek QBLP655R-R03-S2897** (chosen) | Reverse-mount 1205 (3.2 × 1.2 × 1.1 mm), AlInGaP red, 618 nm, 140°. Rated at 3 mA: 41 min / 80 typ mcd, VF 1.8 V typ / 2.2 V max. Mounted on the inner side of the flex, shining out through a cutout. |
| Kingbright APT1608LSECK/J3-PRV | Top-mount 0603. Same low-current, high-brightness chip technology: ≈ 40 mcd typ at 2 mA, VF 1.8 V typ / 2.1 V max. Smaller, but its solder joints and body face the world. |
| SunLED XZCM2CRK53WA-1VF | Top-mount 0603, similar to the Kingbright part at low current; second source. |
| One 1010 common-anode RGB LED | Needed a ≥ 2.8 V rail for blue/green. |

## Decision

Use red QBLP655R reverse-mount LEDs, each driven from a BG27 port A/B GPIO with a 0 Ω series
resistor (GPIO → 0 Ω → cathode, anode on the rail).

The reverse-mount package is chosen for looks, even though it is bigger than the 0603 options:
- The LED sits behind the flex, so the world-facing side shows no solder or LED body.
- It shines through a laser-cut square opening in the flex, which makes it look like a set gem.
- It uses the same low-current, high-brightness chip technology as the 0603 parts compared.

## Consequences

- **Red only** on this rail. Blue, green and white need ≈ 2.7–3 V.
- Current is set by the LED's VF and the GPIO's output resistance: ≈ 1 mA typical, a few mA for a
  low-VF bin. Expect roughly 25 mcd at ~1 mA (estimate, to measure). The 0 Ω position allows a
  current-limit resistor later.
- Bigger and taller than an 0603: on thin flex the lens stands ~0.7 mm proud unless a stiffener
  ring is added.
- The datasheet recommends a Ø2.40 mm cutout; the design uses a smaller 1.7 × 1.6 mm rounded square.
  Confirm the lens size against the vendor's STEP model before ordering.
- LED duty cycle drives the energy budget: ~1 mA at 1 % duty adds 10 µA per LED
  ([power-budget.md](../power-budget.md)).
- Footprint rules: [DESIGN-NOTES item 6](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md).
- To measure: perceived brightness vs. current and duty cycle, compared against an 0603 sample.
