# ADR-0002: Storage: Seiko CPH3225A chip supercapacitors in parallel

- **Status:** Accepted (v1). The cap count may change.
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, eval-rigid (configurable cap count), power budget

## Context

The earring must run for at least 2 hours with no light (see [requirements.md](../requirements.md)),
and the storage must be an SMD part that JLCPCB can assemble.

## Options considered

| Option | Notes |
|---|---|
| **Seiko CPH3225A-2K supercap, N in parallel** (chosen) | 11 mF, 3.3 V max, ESR 160 Ω, 3.2 × 2.5 × 0.9 mm, reflowable (≤ 2 passes), −20 to +60 °C. All caps in parallel on the harvester's STO pin: no series stack, so no balancing needed. |
| TDK CeraCharge-class solid-state cells, 4 × ~100 µAh, 2S2P (earlier design) | ~1.5 V per cell, so two had to be stacked in series to reach the harvester and regulator input range. No balancer was fitted, because a resistor balancer would leak µA, which left a cell-mismatch risk. High ESR, so a bulk buffer cap was still needed for BLE peaks. |

## Decision

Use CPH3225A supercaps in parallel, starting with three. The AEM10330 single-cell supercapacitor
preset charges them to 2.95 V (ADR-0003).

> TODO(author): record the main reason for moving from solid-state cells to supercaps.

## Consequences

- Each cap stores ≈ 42 mJ usable between 2.95 V and 1.00 V. Cap count is set by the average load,
  mostly by glitter duty: see [power-budget.md](../power-budget.md). Footprints for the expected
  maximum (e.g. 6) are laid out; the count fitted can vary.
- 160 Ω ESR per cap can't supply BLE radio peaks at low VSTO, so a low-leakage bulk MLCC
  (≥ 100 µF effective) sits on STO *(proposed)*. It also filters ripple, which Seiko warns degrades
  the cap.
- Charging to 2.95 V instead of the 3.3 V maximum slows ageing.
- The eval board should make the cap count easy to change and measure.

## Evidence

- Datasheet: see [references.md](../references.md).
- Design details: [DESIGN-NOTES item 2](../../hardware/earring-flex/DESIGN-NOTES.md).
- To measure: leakage, refill time, real runtime.
