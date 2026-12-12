# ADR-0003: Harvester and regulator: e-peas AEM10330

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** earring-flex, eval-rigid, firmware `energy` module

## Context

Something has to harvest from the solar cell at its maximum power point, charge the supercaps
without overcharging them, cold-start from empty, and give the rest of the circuit a regulated
supply, all at a quiescent current small enough for a µA-level budget.

Two things matter most for supercap storage:
- **How low the load regulator can draw the storage.** Energy in a capacitor goes with V², but the
  bottom of the range still holds a useful share. Between the 1.0 V cut-off and 1.8 V, each
  CPH3225A holds ≈ 12 mJ of its ≈ 42 mJ (≈ 29 %).
- **Settings by pin straps, not high-value resistors.** Multi-megaohm resistor strings on an
  earring can drift with humidity and sweat.

## Options considered

| Option | Notes |
|---|---|
| **e-peas AEM10330** (chosen) | One QFN-40 (5 × 5 mm) chip with one inductor: MPPT harvesting from the cell, storage management, and a regulated buck-boost load output. The buck-boost keeps the 1.79 V output up as storage falls to 1.0 V. LOAD voltage, storage thresholds and MPPT ratio are set by pin straps. LOAD supplies 30 mA in low-power mode. |
| ADI ADP5091 / ADP5092 | Boost charger with MPPT, plus a **linear (LDO) load regulator**. The LDO only works while storage stays above about 2.0 V (1.8 V plus dropout), leaving roughly half of each charge unused: ≈ 19 mJ delivered per cap against ≈ 36 mJ for the AEM10330. The boost-only charger can't regulate the cell's operating point while storage is below the cell's ≈ 2.2 V MPP. Charge and discharge limits, power-good and output voltage are all set by external resistors. 24-lead LFCSP (4 × 4 mm). Lower, clearly specified standby current (≈ 0.4–0.5 µA). |
| TI BQ25504 (or BQ25505) + TI TPS63900 buck-boost (earlier design) | Two chips and two inductors. Resistor strings (~10 MΩ each) set the storage thresholds. The **TPS63900 only runs down to 1.8 V input**, so supercap energy between 1.0 V and 1.8 V (the ≈ 29 % above) is lost. |
| TI BQ25570 | Harvester with a built-in **buck** converter for the load. A buck can't produce more than its input, so once storage falls to about the output voltage the load stops: the same lost bottom range as the TPS63900. Thresholds also set by resistors. |
| e-peas AEM10941 | Fallback in the earlier design if JLCPCB stock ran out. |

## Decision

Use the AEM10330. It is the only option that puts harvesting, storage management and a regulated
buck-boost load output in one QFN with a single inductor, sets everything by pin straps instead of
resistor strings, and draws the supercaps all the way down to 1.0 V.

Settings:
- LOAD_CFG = H L → 1.79 V output (ADR-0004).
- STO_CFG = L H L H → single-cell supercap preset: charge to 2.95 V, ready at 1.20 V, stop
  discharging at 1.00 V.
- MPPT ratio 80 % (R_MPP = H L L), matching the cell's Vmpp/VOC (ADR-0001).

## Consequences

- Custom-mode resistors (R1–R4) are laid out but not fitted, so thresholds can be raised later
  (e.g. 3.2 V charge for ≈ 20 % more energy per cap) by moving resistors.
- EN_SLEEP is pulled up, so SLEEP is on by default. Nothing is harvested in SLEEP, so firmware
  must pull EN_SLEEP low whenever light is available; a board without running firmware charges
  only to VCHRDY.
- ST_STO_RDY and ST_STO_OVDIS go straight to GPIOs. ST_STO swings to VSTO, above the BG27's I/O
  rail, so it does not. On the eval board ST_LOAD stops at a test point: the BG27 only runs while
  LOAD is on.
- The AEM10330's own standby current is not yet confirmed from the datasheet; the power budget
  assumes ≈ 0.9 µA. At a 5–10 µA load this matters, so confirm it and measure it on the eval board.
- Programming may need the LOAD rail back-fed. Whether that's allowed is an open question for
  e-peas.
- All pin settings and external parts: [DESIGN-NOTES item 3](../../hardware/DESIGN-NOTES.md).

## Evidence

- Datasheet: see [references.md](../references.md).
- Energy comparison with the ADP509x: from the storage trade-off discussion, for one 11 mF cap,
  1.8 V load. AEM10330: 2.95 → 1.0 V at ~85 % efficiency. ADP509x: 2.95 → ~2.0 V through the LDO.
