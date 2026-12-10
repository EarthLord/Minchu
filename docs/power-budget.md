# Power budget

**Target:** with fully charged storage, the earring keeps working for at least **2 hours** with no
light (see [requirements.md](requirements.md)). With supercapacitor storage, this target sets the
number of caps.

BLE is not in this budget: it only runs while the solar cell is harvesting strongly, never from
storage alone (ADR-0002).

Storage part and settings: [ADR-0002](decisions/ADR-0002-storage-cph3225a-supercaps.md),
[ADR-0003](decisions/ADR-0003-harvester-aem10330.md).

## Energy per supercap

Usable energy per cap with the AEM10330 2.95 V supercap preset (charge to VOVCH 2.95 V, stop at
VOVDIS 1.00 V; see ADR-0003): ½ × 11 mF × (2.95² − 1.00²) ≈ **42 mJ**.

## Caps needed for 2 hours

What the 2-hour budget implies *(proposed, to confirm)*. Assumptions: 1.79 V rail, ~80 %
STO→LOAD efficiency, AEM10330 Iq ≈ 0.9 µA. Caps needed for 2 h with no light:

| Average load on 1.79 V rail | Caps for 2 h |
|---|---|
| 5 µA (sleep + occasional glitter) | 3 |
| 10 µA | 5 |
| 20 µA | 8 |

Each LED at ~1 mA and 1 % duty adds 10 µA on its own, so glitter duty sets the cap count.
The earring board lays out footprints for the expected maximum (e.g. 6) and populates as needed.

## Refill time

Typical fill: a phone torch 1–2 cm above the cell refills one cap from 1.0 to 2.95 V in roughly
10–20 s. This is an estimate; bench-measure it.

## To measure

Replace these estimates with bench results as they come in, linking each test in `validation/`.
