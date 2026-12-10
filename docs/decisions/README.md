# Design decisions (ADRs)

One file per decision, numbered in order. Each records the options considered, what was chosen,
and what follows from it.

**Rules**
- Never rewrite an accepted ADR's decision. If it changes, write a new ADR, set the old one to
  `Superseded by ADR-xxxx`, and leave its text in place. The history of the reasoning is the point.
- Small fixes (typos, links, adding a measured result under "Evidence") are fine.
- Design files point back here: schematic text notes and code comments say "see ADR-nnnn".
- Bigger comparisons that feed several decisions go in [../trade-studies/](../trade-studies/).
- Copy [TEMPLATE.md](TEMPLATE.md) to start a new one.

"Earlier design" in these records means the first architecture explored for this project
(nRF52832, BQ25504 + TPS63900, ceramic solid-state cells). It was dropped before any hardware was
built.

| ADR | Decision | Status |
|---|---|---|
| [0001](ADR-0001-solar-cell-kxob121k04f.md) | Solar cell: ANYSOLAR KXOB121K04F | Accepted |
| [0002](ADR-0002-storage-cph3225a-supercaps.md) | Storage: Seiko CPH3225A supercaps in parallel | Accepted |
| [0003](ADR-0003-harvester-aem10330.md) | Harvester and regulator: e-peas AEM10330 | Accepted |
| [0004](ADR-0004-single-1v79-rail.md) | One 1.79 V system rail, BG27 DC-DC off | Accepted |
| [0005](ADR-0005-mcu-efr32bg27.md) | BLE SoC: Silicon Labs EFR32BG27 | Accepted |
| [0006](ADR-0006-accelerometer-adxl366.md) | Accelerometer: ADI ADXL366 | Accepted |
| [0007](ADR-0007-led-qblp655r-red.md) | LEDs: QT Brightek QBLP655R red, reverse-mount | Accepted |
