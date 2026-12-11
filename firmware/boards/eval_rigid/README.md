# Board support: eval board

Pin map and setup for [hardware/eval-rigid](../../../hardware/eval-rigid/). Filled in once that
board's schematic exists. Differences from the earring: 3 LEDs, DIP-switch and jumper options,
test points. The INA228 monitors are read by a PC through a USB–I²C adapter on a Qwiic cable, not by the
BG27. The same cable's 3.3 V can power the board through SRC for programming (source switch on
Qwiic).
