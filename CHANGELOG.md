# Changelog

Board revisions and firmware releases in one timeline. Newest first.

## Unreleased

- 2026-12-11: Design notes moved to `hardware/DESIGN-NOTES.md`, shared by both boards. Eval board
  plan: 11 switchable supercaps with a drain resistor, INA228s on source and storage read by a PC,
  external supply input, 330 Ω LED trimmers. KiCad project for the eval board started.

- 2026-12-10: Decision records updated with the author's reasons and the options compared in
  earlier research (ADR-0001 to ADR-0007). Datasheet links added. Firmware planned on Zephyr.

- 2026-12-10: Repository restructured and renamed from Firefly to Minchu. The design brief was
  split into `docs/` (overview, requirements, power budget, ADR-0001 to ADR-0007) and
  `hardware/earring-flex/DESIGN-NOTES.md`.
