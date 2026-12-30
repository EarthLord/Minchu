# T001: Light detection from the solar cell: plan

- **Question:** can the solar cell's voltage (SRC) tell when to switch from glitter to BLE, and is the
  glitter really invisible in that light?
- **Linked to:** [ble-protocol.md](../../docs/ble-protocol.md) (when advertising runs), `energy/` light
  threshold, [DESIGN-NOTES](../../hardware/DESIGN-NOTES.md) item 3 (sensing)
- **Board:** eval-rigid, first build. SW1 at 2-3 (solar cell), all 11 supercaps on (SW4)
- **Firmware:** part A `sleep-baseline`, parts B and C `light-detect`, part D `led-sweep`. None written
  yet

## Why SRC can't be read directly

SRC depends on what the AEM10330 is doing as well as on the light:

| AEM10330 state | SRC sits at |
|---|---|
| Charging | 80 % of the open-circuit voltage (VOC) |
| Storage full | VOC |
| SLEEP (EN_SLEEP high) | Expected: VOC, because nothing is harvested. The datasheet doesn't say so directly |

Expected values at 25 °C, estimated from the datasheet's 1-sun VOC and about 260 mV per 10× light:

| Light | Cell current | SRC charging | SRC at VOC |
|---|---|---|---|
| Room | 80 µA | 1.63 V | **2.03 V** |
| Torch, 1–2 cm | 1.3 mA | **1.88 V** | 2.35 V |
| Outdoor shade | 5 mA | 2.00 V | 2.50 V |
| Full sun | 50 mA | 2.21 V | 2.76 V |

A full earring in a room reads higher than one charging under a torch, so one fixed threshold on SRC
can't work. **Method under test:** raise EN_SLEEP briefly, read VOC, correct it for temperature, and
compare it with one threshold, about 2.2 V.

## Set-up

| Item | Use |
|---|---|
| Power logger (INA228s over Qwiic) | SRC voltage and current, STO voltage |
| Oscilloscope, 10 MΩ probe on TP1 (SRC) | Settling after EN_SLEEP changes. Not on TP9, the divider tap: the probe would pull its 750 kΩ source down by 7 % |
| Thermometer on the back of the cell | Cell temperature |
| Two different phones | Torch. Record model and brightness setting |
| Ruler or spacer | Torch distance |
| Phone lux meter | Optional and rough. The **cell current while charging** is the light reference |

- **JP1 and EN_SLEEP:** JP1 ties EN_SLEEP to GND. Never fit it while firmware drives PA06 high, as that
  shorts the pin.
- **JP9 stays fitted.** Without it the BG27 is unpowered and its PA00 pin can clamp the divider tap.

### Light levels

| ID | Light | Glitter or BLE |
|---|---|---|
| L1 | Dim room, evening | Glitter |
| L2 | Bright room or office | Glitter |
| L3 | Directly under a desk lamp or spotlight | Record only |
| L4 | Beside a window, daytime | Record only |
| L5 | Torch, centred, at 1, 2, 3 and 5 cm | BLE at 1–3 cm |
| L6 | Torch at 2 cm, covering about half the cell | BLE wanted |
| L7 | Outdoor shade | BLE |
| L8 | Full sun | BLE |

## Method

### A. SRC against light

PA06 is left floating by the firmware, so JP1 sets the state: fitted is charging, open is SLEEP.

1. Bank at about 2.0 V, JP1 fitted. At each light level, log SRC voltage and current for 10 s.
2. Same light, JP1 open. Log SRC for 10 s.
3. JP1 fitted, let the bank fill (2.95 V, source current near zero). Log SRC for 10 s, then again with
   JP1 open.
4. At L2 and L5 (2 cm), capture SRC on the oscilloscope as JP1 is opened, and note the settling time.
5. At L6, compare the current with L5 at 2 cm. This shows how far voltage overstates the available power.

In full sun the bank fills within seconds, so only the VOC readings (steps 2 and 3) count there.

### B. Temperature

1. Repeat A step 2 at L2 and L5 (2 cm) with the cell near 10 °C, 25 °C and 40 °C.
2. Fit mV/K and compare with the datasheet's −6.96 mV/K.
3. Log the BG27's temperature sensor beside the thermometer: it has to stand in for the cell.

### C. The whole method in firmware

JP1 open. The app waits in EM2 for ACMP0, raises EN_SLEEP for 500 ms, reads SRC and temperature, lowers
EN_SLEEP, and logs its decision.

| ACMP0 wake level, at the tap | When |
|---|---|
| ≈ 0.88 V | Charging |
| ≈ 1.10 V | Storage full or SLEEP |

1. Run every light level with the bank part-charged and full.
2. Leave it for 1 h at L2 and count wake-ups that turn out not to be strong light.
3. Move the torch as an unsteady hand would, and wave the board in shade. Tune the gap between the on and
   off levels, and the 1 s hold, until the decision doesn't flicker.

### D. Can the glitter be seen?

1. Run the planned glitter (start with 5 mA, 1 % duty) at each light level, with the cell current logged.
2. Two people, at arm's length and at 2 m, say whether it is glittering while someone else switches it on
   and off out of their sight. Ten tries each.
3. Find the light level where they are no better than guessing (7 or fewer right out of 10).

## Pass criteria

| # | Criterion | If it fails |
|---|---|---|
| 1 | After temperature correction, the lowest VOC under a centred torch at 1–3 cm is at least 100 mV above the highest in L1–L2 | Add a small photodiode |
| 2 | In SLEEP, part-charged and full banks give the same SRC within 10 mV at the same light, settled within 500 ms | Read SRC with the state known from STO, and scale by 80 % when charging |
| 3 | Part C decides correctly at every "Glitter" and "BLE" level, except L6 | Retune, then as 1 |
| 4 | At the chosen threshold the cell gives at least 200 µW, over twice the ≈ 80 µW estimated for advertising | Raise the threshold |
| 5 | The glitter can't be seen at or above the chosen threshold | Raise the threshold, or let the glitter run while advertising |

L6 is not pass or fail. If the current there is too low for a connection, the firmware must also check
that the supercap is charged or its voltage is rising.

## Results feed

- Light thresholds and hold time in `energy/`, and "To define" in ble-protocol.md
- Whether the earring board keeps the SRC divider as it is
