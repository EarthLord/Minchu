# Minchu

**Minchu** is an open-source, solar-powered earring that glitters.

Two folded flex-PCB flaps form the earring. A small solar cell charges a bank of chip
supercapacitors, and a Bluetooth LE microcontroller blinks red LEDs at a very low duty cycle to
make the glitter. An accelerometer wakes the glitter when the wearer's head moves. Hold a phone
right next to the earring to change the glitter patterns over BLE, and shine the phone's torch on
it to recharge the supercaps in about a minute.

> **Status:** design phase. Parts are chosen for v1; no schematic or firmware yet.

## v1 at a glance

| Function | Part |
|---|---|
| Solar cell | ANYSOLAR KXOB121K04F |
| Energy harvester / regulator | e-peas AEM10330, 1.79 V output |
| Energy storage | Seiko CPH3225A chip supercapacitors, in parallel |
| BLE microcontroller | Silicon Labs EFR32BG27 (QFN32) |
| Accelerometer | Analog Devices ADXL366 |
| LEDs | QT Brightek QBLP655R reverse-mount red |

More detail: [docs/overview.md](docs/overview.md).

## Repository map

| Folder | What's in it |
|---|---|
| [`docs/`](docs/) | Overview, requirements, power budget, design decisions (ADRs), trade studies, references |
| [`hardware/`](hardware/) | KiCad projects: `earring-flex` (the earring itself), `eval-rigid` (bench/eval board), shared `lib/` |
| [`firmware/`](firmware/) | EFR32BG27 firmware: board support, shared libraries, the earring app and test apps |
| [`mechanical/`](mechanical/) | Enclosure, ear hook, assembly fixtures (anything that isn't a PCB) |
| [`tools/`](tools/) | PC/phone-side tools: power logger, analysis scripts, configuration app |
| [`validation/`](validation/) | Bench tests: plans, raw data, analysis and reports |

## How this project is documented

- **The design files say what the design is and why.** Schematic sheets carry text notes, and code
  carries comments. Each note points to the decision record behind it, e.g. "see ADR-0003".
- **[`docs/decisions/`](docs/decisions/) keeps what was considered and rejected.** Decision records
  are never rewritten; a changed decision gets a new ADR that supersedes the old one.
- **[`validation/`](validation/) holds what was measured.** Each test (T001, T002, ...) records the
  board revision and firmware version it ran on.
- Releases are git tags: `earring-flex-vX.Y`, `eval-rigid-vX.Y`, `fw-vX.Y`.

## Licence

Hardware: CERN-OHL-W-2.0 · Code: BSD-3-Clause · Docs: CC-BY-SA-4.0. See [LICENSE.md](LICENSE.md).
