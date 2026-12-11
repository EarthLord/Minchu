# ADR-0002: Storage: Seiko CPH3225A chip supercapacitors in parallel

- **Status:** Accepted (v1). The cap count may change.
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, eval-rigid (configurable cap count), power budget

## Context

The earring must run for at least 2 hours with no light (see [requirements.md](../requirements.md)),
and the storage must be an SMD part that can be bought from catalogue distributors and assembled
by JLCPCB. Charging should feel quick: hold a phone torch over the earring before wearing it.

## Options considered

| Option | Notes |
|---|---|
| **Seiko CPH3225A-2K supercap, N in parallel** (chosen) | 11 mF, 3.3 V max, ESR 160 Ω, 3.2 × 2.5 × 0.9 mm, reflowable (≤ 2 passes), −20 to +60 °C. All caps in parallel on the harvester's STO pin: no series stack, so no balancing needed. Charges in seconds. |
| TDK CeraCharge-class solid-state cells, 4 × ~100 µAh, 2S2P (earlier design) | ~1.5 V per cell, so two had to be stacked in series to reach the harvester and regulator input range. No balancer was fitted, because a resistor balancer would leak µA, which left a cell-mismatch risk. High ESR, so a bulk buffer cap was still needed for BLE peaks. Charges in hours. |
| Seiko MS421R rechargeable lithium coin cell | Reflowable, 1.5 mAh, stocked at DigiKey. Not available through JLCPCB except as a consigned part, and Seiko restricts sales outside the Americas. Charges in hours. |
| Nichicon SLB03090 lithium-titanate (LTO) cell | Considered alongside the MS421R; same drawback of long charge time. |

## Decision

Use CPH3225A supercaps in parallel, starting with three. The AEM10330 single-cell supercapacitor
preset charges them to 2.95 V (ADR-0003).

The main reason is **charge time**. A supercap refills in seconds to minutes instead of the hours a
battery needs, so charging the earring with a phone torch just before wearing it is practical. The cost is shorter runtime per charge.

Another reason for choosing the supercap is the shipping restriction of Lithium containing products like batteries by Digikey, Mouser etc.

## Consequences

- Each cap stores ≈ 42 mJ usable between 2.95 V and 1.00 V. Cap count is set by the average load,
  mostly by glitter duty: see [power-budget.md](../power-budget.md). Footprints for the expected
  maximum (e.g. 6) are laid out; the count fitted can vary.
- **BLE is never run from storage alone.** It is only enabled while the solar cell is delivering
  strong power, such as a phone torch over the earring. The storage budget therefore covers the
  glitter and sleep current only.
- Radio bursts still pass through storage: the AEM10330 refills its 1.79 V output from STO in
  short pulses, even while harvesting. With 160 Ω ESR per cap, those pulses could pull the STO pin
  below the 1.0 V cut-off when the caps are low. A low-leakage bulk MLCC at the STO pin supplies the
  bursts instead, and also filters ripple, which Seiko warns degrades the cap. Because BLE never
  runs from storage, the dark LEDs-only load sets its size: 47 µF (≥ 40 µF effective).
- Charging to 2.95 V instead of the 3.3 V maximum slows ageing.
- The eval board should make the cap count easy to change and measure.

## Evidence

- Datasheet: see [references.md](../references.md).
- Design details: [DESIGN-NOTES item 2](../../hardware/DESIGN-NOTES.md).
- To measure: leakage, refill time, real runtime.
