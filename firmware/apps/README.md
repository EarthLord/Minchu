# Apps

Each app is a separate buildable project. Planned (create each folder when work starts):

| App | Board | Purpose |
|---|---|---|
| `earring/` | both | The shipping earring firmware |
| `sleep-baseline/` | both | Everything off: measures the sleep-current floor |
| `led-sweep/` | both | Brightness and duty cycle vs. charge used |
| `accel-tuning/` | both | Wake-up thresholds; logs motion events |
| `light-detect/` | eval | Decides glitter or BLE from the solar cell's voltage, for [T001](../../validation/T001-light-detection/plan.md) |
| `ble-intervals/` | both | Advertising/connection interval vs. energy |

Test apps link to the validation test they serve (`validation/Tnnn-.../`).
