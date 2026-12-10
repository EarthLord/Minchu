# Shared libraries

Code used by more than one app. Planned modules (create each folder when its code is written):

| Module | Purpose |
|---|---|
| `adxl366/` | Accelerometer driver: soft reset, wake-up mode, interrupts |
| `glitter/` | LED pattern engine: low-duty-cycle pulses, timed from low-energy peripherals |
| `energy/` | Supercap voltage, light detection, AEM10330 status, brown-out policy |
| `ble_config/` | GATT service for pattern settings and charge level |
| `ina228/` | Current/charge monitor driver (eval board only) |
