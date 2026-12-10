# Apps

Each app is a separate buildable project. Planned (create each folder when work starts):

| App | Board | Purpose |
|---|---|---|
| `earring/` | both | The shipping earring firmware |
| `sleep-baseline/` | both | Everything off: measures the sleep-current floor |
| `led-sweep/` | both | Brightness and duty cycle vs. charge used |
| `accel-tuning/` | both | Wake-up thresholds; logs motion events |
| `ble-intervals/` | both | Advertising/connection interval vs. energy |
| `power-monitor/` | eval | Reads the INA228s and streams the data to a PC |

Test apps link to the validation test they serve (`validation/Tnnn-.../`).
