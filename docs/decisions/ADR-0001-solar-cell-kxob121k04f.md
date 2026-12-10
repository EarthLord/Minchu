# ADR-0001: Solar cell: ANYSOLAR KXOB121K04F

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex (outline, fold, cell flap), harvester settings (ADR-0003)

## Context

The earring has no battery to replace. All of its energy comes from a small SMD solar cell, which
must charge the storage fast under a phone torch and give the harvester a usable input voltage.
The cell is also the largest visible part of the earring, so its looks matter as much as its
electrical performance.

## Options considered

| Option | Notes |
|---|---|
| **KXOB121K04F** (chosen) | 23 × 25 × 1.8 mm, 2.0 g. Four monocrystalline cells in series. At 1 sun: VOC 2.76 V, Vmpp 2.23 V, Pmpp 105.3 mW. Vmpp/VOC ≈ 81 %. Pads underneath. |
| KXOB101K08F (earlier design) | Smaller cell from the same family, picked to fit a ≤ 16 mm outline. Its torch-light output was never confirmed. |

## Decision

Use the KXOB121K04F for v1, accepting that it makes a large earring. A smaller cell can follow in
a later version. Reasons:

1. **Shape.** It's nearly square, so it can be mounted rotated by 45° with its diagonals vertical
   and horizontal, a diamond outline chosen for looks.
2. **Efficiency.** Monocrystalline cells, about 25 % efficient at cell level.
3. **Easy cold start.** Four cells in series keep the open-circuit voltage above 1 V even in weak
   light, so the harvester crosses its cold-start threshold more easily.
4. **Good match to the harvester.** Vmpp (2.23 V) sits inside the storage window (1.0–2.95 V) and
   close to the 1.79 V load rail, so the buck-boost works at small conversion ratios, where it is
   most efficient.
5. **Clean front.** SMD pads are underneath the cell, so no solder shows from the front.
6. **Colour.** The black face blends with black flex coverlay and contrasts with gold (ENIG)
   copper artwork.

## Consequences

- Rotated 45°, the cell's diagonal (≈ 34 mm) sets the earring's height and width.
- The cell covers its whole 23 × 25 mm footprint and has pads on the back, so nothing can sit
  under it on the same side. It goes on the outward-facing flap of the folded flex.
- VOC (2.76 V) is above the 1.8 V I/O rail: the cell must never connect directly to a GPIO or
  IADC pin.
- Vmpp/VOC ≈ 81 % sets the harvester's MPPT ratio to 80 % (ADR-0003).
- Assembly needs MSL 3 handling and low-temperature paste. Details are in
  [DESIGN-NOTES item 1](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md). The datasheet's 105.3 mW at 1 sun over the
  whole 23 × 25 mm package works out to ≈ 18 %, lower than the cell-level figure because the
  package includes inactive area.
- To measure: harvested power and refill time under a phone torch ([power-budget.md](../power-budget.md)).
