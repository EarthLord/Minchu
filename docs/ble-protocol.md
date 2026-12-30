# BLE protocol

What the earring and the [web app](../web/) say to each other. Firmware (`firmware/lib/ble_config/`)
and `web/ble.js` both follow this page, so change it first.

> **Status:** advertising proposed, not yet tested on hardware. Services and settings not designed yet.

## Known so far

| Point | Consequence |
|---|---|
| BLE is on only while the solar cell harvests strongly, e.g. under a phone torch | A connection can drop at any time when the torch moves |
| In strong light only BLE runs, no glitter. Assumes low-duty glitter can't be seen in that light (to be verified in [T001](../validation/T001-light-detection/plan.md)) | A new pattern shows on the earring only after the light is taken away |
| The earring reports supercap charge and accepts glitter settings | Needs at least one readable and one writable characteristic |

## Advertisement contents

One legacy packet, full at 31 of 31 bytes. No scan response data.

| Field | AD type | Value | Bytes |
|---|---|---|---|
| Flags | `0x01` | `0x06`: general discoverable, LE only | 3 |
| Service UUID (complete list, 128-bit) | `0x07` | `adc15082-0684-4935-969d-46147a5b2522`, sent least significant byte first | 18 |
| Complete local name | `0x09` | `Minchu` + 2 hex digits, e.g. `Minchu7F` | 10 |

- **UUID:** the app filters on it, so the phone's list shows only Minchus. 128-bit because 16-bit UUIDs
  are assigned by the Bluetooth SIG.
- **Hex digits:** last byte of the BG27's unique ID, to tell two earrings apart. Two earrings match
  1 time in 256.
- **Not included:** charge, pattern, firmware and protocol version. A web page normally can't read the
  advertisement, so these belong in characteristics.

Rejected: filtering on the name alone. It saves about 400 µs of transmit time per event, but a name is
easier to clash with.

## Advertising parameters

| Parameter | Value | Why |
|---|---|---|
| Type | `ADV_IND` (legacy, connectable, scannable) | Works with every phone |
| PHY | LE 1M | Required for legacy advertising |
| Interval | 318.75 ms (min = max = 510 × 625 µs) | Middle ground between power and discovery time |
| Channels | 37, 38, 39 | Dropping one saves little and slows discovery |
| TX power | 0 dBm, then try lower | Phone is right beside it, but the antenna is poor |
| Address | Static, no filter list | Any phone can configure it without pairing |
| Duration | As long as the light is strong | One rule for the user: light on the earring means a phone can find it |

Interval options, with average current at 1.8 V estimated from 15 µC per event. **To be measured with
the INA228.**

| Interval | Estimated current | On Apple's recommended list |
|---|---|---|
| 20 ms | 600 µA | Yes, for the first 30 s |
| 152.5 ms | 95 µA | Yes |
| **318.75 ms** | **46 µA** | **Yes** |
| 350 ms | 42 µA | No |
| 417.5 ms | 36 µA | Yes |

## When advertising runs

| Event | Condition or action |
|---|---|
| Start | Strong harvest **and** supercap above a threshold that also covers a connection |
| Stop | Light drops, supercap runs low, or a phone connects |
| Disconnect | Advertise again if the light is still strong |

- **In sunlight** it advertises all the time, so anyone nearby can see its fixed ID and connect to it.
  Accepted for v1.

Rejected: stopping after 60 s until the light goes away and returns. It avoids advertising all day in
sunlight, but the user can't tell why the earring has disappeared from the phone's list.

## To define

- Light and supercap thresholds for starting and stopping, from eval board measurements. Stop below the
  start level, so head movement or a shaky torch doesn't switch advertising on and off
- Whether the solar cell's voltage (SRC) is a good enough measure of light to switch between glitter
  and BLE: [T001](../validation/T001-light-detection/plan.md)
- Characteristic UUIDs
- Format, units and limits of each setting
- Protocol version, so an old app and new firmware can recognise each other
- Connection parameters
