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

## Block diagram

**Thick orange:** power. **Thin blue:** signals. **Dotted grey:** light and radio to the phone.

```mermaid
flowchart TB
    torch(["Phone torch"])
    sc["Solar cell<br/>KXOB121K04F"]
    aem["Harvester + regulator<br/>AEM10330"]
    cap[("Supercaps<br/>CPH3225A, in parallel")]
    rail{{"1.79 V rail"}}
    mcu["BLE SoC<br/>EFR32BG27"]
    acc["Accelerometer<br/>ADXL366"]
    led["Red LEDs<br/>QBLP655R"]
    ant["Chip antenna"]
    app(["Phone app"])

    %% Power (links 0-5)
    sc ==>|"SRC"| aem
    aem <==>|"STO"| cap
    aem ==>|"LOAD"| rail
    rail ==> mcu
    rail ==> acc
    rail ==>|"anodes"| led

    %% Signals (links 6-12)
    mcu -->|"cathodes,<br/>GPIO sink"| led
    mcu <-->|"SPI,<br/>INT1,<br/>INT2"| acc
    mcu -->|"EN_SLEEP"| aem
    aem -->|"storage status"| mcu
    sc -->|"solar cell<br/>voltage"| mcu
    cap -->|"supercap<br/>voltage"| mcu
    mcu <-->|"RF"| ant

    %% Light and radio (links 13-14)
    torch -.->|"light"| sc
    ant <-.->|"BLE"| app

    %% linkStyle numbers follow the order the links are written above
    linkStyle 0,1,2,3,4,5 stroke:#e8590c,stroke-width:3px
    linkStyle 6,7,8,9,10,11,12 stroke:#1c7ed6,stroke-width:1.5px
    linkStyle 13,14 stroke:#868e96,stroke-width:1.5px
```

## Repository map

| Folder | What's in it |
|---|---|
| [`docs/`](docs/) | Overview, requirements, power budget, design decisions (ADRs), trade studies, references |
| [`hardware/`](hardware/) | KiCad projects: `earring-flex` (the earring itself), `eval-rigid` (bench/eval board), shared `lib/` |
| [`firmware/`](firmware/) | EFR32BG27 firmware: board support, shared libraries, the earring app and test apps |
| [`mechanical/`](mechanical/) | Enclosure, ear hook, assembly fixtures (anything that isn't a PCB) |
| [`web/`](web/) | Web app that sets the glitter patterns over BLE, published at `earthlord.github.io/minchu` |
| [`tools/`](tools/) | PC-side tools: fab outputs, power logger, analysis scripts |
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
