# ADR-0001: Solar cell: ANYSOLAR KXOB121K04F

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex (outline, fold, cell flap), harvester settings (ADR-0003)

## Context

The earring has no battery to replace. All of its energy comes from a small SMD solar cell, which
must charge the storage fast under a phone torch and give the harvester a usable input voltage.

## Options considered

| Option | Notes |
|---|---|
| **KXOB121K04F** (chosen) | 23 × 25 × 1.8 mm, 2.0 g. At 1 sun: VOC 2.76 V, Vmpp 2.23 V, Pmpp 105.3 mW. Vmpp/VOC ≈ 81 %. |
| KXOB101K08F (earlier design) | Smaller cell from the same family, picked to fit a ≤ 16 mm outline. Its torch-light output was never confirmed. |

## Decision

Use the KXOB121K04F for v1. It was accepted even though it makes a large earring; a smaller cell
can follow in a later version.

> TODO(author): record the main reason this cell won over the smaller one.

## Consequences

- The cell covers its whole 23 × 25 mm footprint and has pads on the back, so nothing can sit under
  it on the same side. It goes on the outward-facing flap of the folded flex.
- VOC (2.76 V) is above the 1.8 V I/O rail: the cell must never connect directly to a GPIO or
  IADC pin.
- Vmpp/VOC ≈ 81 % sets the harvester's MPPT ratio to 80 % (ADR-0003).
- Assembly needs MSL 3 handling and low-temperature paste. Details are in
  [DESIGN-NOTES item 1](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md).
- To measure: harvested power and refill time under a phone torch ([power-budget.md](../power-budget.md)).
