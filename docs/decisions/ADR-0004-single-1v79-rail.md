# ADR-0004: One 1.79 V system rail, with the BG27 DC-DC unused

- **Status:** Accepted (v1)
- **Recorded:** 2026-12-10
- **Affects:** every part on the earring board, LED colour, firmware power settings

## Context

Every regulator stage costs quiescent current and board area. The earlier design used a 3.0 V rail,
raised to 3.3 V during LED pulses, mainly so blue and green LEDs could light.

## Options considered

| Option | Notes |
|---|---|
| **One 1.79 V rail from the AEM10330 LOAD output; BG27 runs directly from it with its DC-DC unused** (chosen) | No extra regulator. BG27, ADXL366 and LEDs all share the rail. |
| 2.50 V rail (AEM10330 LOAD_CFG = L H) with the BG27 buck DC-DC running | Kept as the fallback. More voltage margin, but needs the buck inductor fitted, and each LED then needs a series resistor that burns the extra ≈ 0.7 V (about a quarter of the LED energy). |
| 3.0 V / 3.3 V rail from a separate buck-boost (earlier design) | Allowed blue/green LEDs, but the extra chip costs board space and quiescent current. |

## Decision

Run everything from the AEM10330's 1.79 V LOAD output, with BG27 DVDD tied to VREGVDD and the DC-DC
unused.

The eval board lays out both options so the fallback can be tested: a 0 Ω DVDD–VREGVDD link
(fitted) and a 2.2 µH VREGSW → DVDD inductor (not fitted). Fit one or the other, never both: the
buck must not have DVDD tied to its input. The earring board gets only the option that eval
testing selects.

**Amendment 2026-12-21:** the eval board no longer lays out the buck. The BG27 draws little next
to the LEDs, so the buck's saving at 2.5 V is estimated from the datasheet after bench tests. Both
1.79 V and 2.5 V run with the DC-DC unused (DVDD tied to VREGVDD; allowed up to 3.8 V). DC-DC
bypass mode was rejected: it needs VREGVDD ≥ 1.8 V, against 1.71 V with DVDD shorted.

## Consequences

- **Thin margin.** The BG27 minimum in this mode is 1.71 V. The AEM10330 normally holds 1.75–1.82 V,
  but its minimum is 1.64 V, so the margin is only ~40 mV. Verify on the bench under radio peaks.
  The 2.5 V fallback exists for this.
- **Red LEDs only.** Blue, green and white LEDs need ≈ 2.7–3 V (ADR-0007).
- Each LED gets a 0 Ω series resistor so a current-limit resistor can be fitted if the rail is
  ever raised.
- The ADXL366 runs from the same rail (VS and VDDIO both on 1.79 V).

## Evidence

- Datasheets: BG27 and AEM10330, see [references.md](../references.md).
- To measure: rail voltage during BLE TX at low VSTO.
