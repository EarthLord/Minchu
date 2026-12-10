# ADR-0003: Harvester and regulator: e-peas AEM10330

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, eval-rigid, firmware `energy` module

## Context

Something has to harvest from the solar cell at its maximum power point, charge the supercaps
without overcharging them, cold-start from empty, and give the rest of the circuit a regulated
supply, all at a quiescent current small enough for a µA-level budget.

## Options considered

| Option | Notes |
|---|---|
| **e-peas AEM10330** (chosen) | One chip: MPPT harvesting from SRC, storage management on STO, and a regulated LOAD output. LOAD voltage, storage thresholds and MPPT settings are set by pin straps, so presets need no resistor strings. QFN-40 5 × 5 mm. LOAD supplies 30 mA in low-power mode. Iq ≈ 0.9 µA. |
| TI BQ25504 (or BQ25505) + TI TPS63900 buck-boost (earlier design) | Two chips. Resistor strings (~10 MΩ each) set the battery thresholds. A 3.0 V rail, raised to 3.3 V during LED pulses. |
| TI BQ25570 | Rejected in the earlier design: its built-in buck could not make 3.0 V from a ≤ 3.2 V stack, leaving an unused block and ~160 nA extra Iq. |
| e-peas AEM10941 | Fallback in the earlier design if JLCPCB stock ran out. |

## Decision

Use the AEM10330 with:
- LOAD_CFG = H L → 1.79 V output (ADR-0004).
- STO_CFG = L H L H → single-cell supercap preset: charge to 2.95 V, ready at 1.20 V, stop
  discharging at 1.00 V.
- MPPT ratio 80 % (R_MPP = H L L), matching the cell's Vmpp/VOC (ADR-0001).

> TODO(author): record the main reason for choosing the AEM10330 over the two-chip design.

## Consequences

- Custom-mode resistors (R1–R4) are laid out but not fitted, so thresholds can be raised later
  (e.g. 3.2 V charge for ≈ 20 % more energy per cap) by moving resistors.
- EN_SLEEP is driven by a BG27 GPIO, with a pull-down so it is defined while the MCU is off.
- Status pins (ST_LOAD, ST_STO, ...) can go straight to GPIOs.
- Programming may need the LOAD rail back-fed. Whether that's allowed is an open question for
  e-peas.
- All pin settings and external parts: [DESIGN-NOTES item 3](../../hardware/earring-flex/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md).
