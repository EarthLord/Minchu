# Guidelines for Claude: KiCad schematics and symbols

Applies to every KiCad project in this folder. KiCad 10 (file version 20260306). Read this before
touching a `.kicad_sch` or `.kicad_sym` file.

## Before editing

| Check | Why |
|---|---|
| KiCad is closed: no `*.lck` / `~*.lck` next to the files | KiCad overwrites on save; edits made while it is open are lost |
| The file is unchanged since your last write (hash or mtime) | The author edits in KiCad between sessions (notes, images, layout). If it changed, re-read it and patch in place; never regenerate over it |
| The datasheet is in the repo's datasheet folder | Take pinouts, limits and equations from it, not from memory. If it is missing, ask for it |
| The design notes, the board README and the decision records (ADRs) | Decisions already made there; keep them in sync with the sheet |

## Symbols (the project's own `.kicad_sym` library)

- Every symbol on every sheet comes from the project's own library, generic R/C/GND included,
  so the project is portable. If a part is missing, add it to the library first.
- Draw pins grouped by function (supplies top/bottom, inputs left, outputs right), not in package
  order.
- Pin numbers follow the chosen package's pin table in the datasheet.
- On placed parts, `Description` says what the part is (`22µF 6.3V X5R ±20% 0603 MLCC`,
  `Low-noise CMOS rail-to-rail op-amp, SOT-23-5`) and `Function` says what it does in this
  circuit (`VREG_OUT decoupling, required`). The orderable part number goes in `PN`.
- Passive `Value`s use the RKM code (IEC 60062): the multiplier letter replaces the decimal
  point, and the prefix keeps the number between 1 and 999. No unit, and `u` rather than `µ`:
  | Kind | Examples |
  |---|---|
  | Resistors | `0R`, `4R7`, `100R`, `2k2`, `10k`, `1M58` |
  | Capacitors | `1p6`, `100p`, `10n`, `100n` (not `0.1µF`), `4u7`, `22u` |
  | Inductors, ferrites, crystals | `2n0`, `2u2`, `600R@100M`, `32k768`, `38M4` |
  `Description` keeps the full spec in ordinary SI (`100nF 16V X7R …`), as datasheets and
  distributors write it. Notes use the RKM form when naming a part's value (`C3 4u7`) and
  normal units for quantities and specs (`1.05 V`, `≤ 10 Ω`, `ESR 160 Ω`).
- Value = part family (`INA228`, `OPA376`). Footprint stays empty in the library; it is assigned
  at layout.
- Op-amps: amplifier in unit A, supply pins in a separate power unit (`ki_locked`), so supplies
  and decoupling can sit in their own group on the sheet.
- Pin electrical types must be right (power_in, input, output, passive), because ERC depends on
  them.
- Copying a stock KiCad symbol is fine; rename it, check its pinout against the datasheet, and
  write it in the library's KiCad 10 format.

## Sheet conventions

| Rule | Detail |
|---|---|
| Paper | A4 |
| Power symbols | GND only. Rails are labels named for their voltage or source (e.g. `1V8`, `3V3_USB`) |
| Hierarchical pins | input, output or bidirectional; never passive |
| SPI signal names | `SCLK`, `COPI`, `CIPO`, `CS`; never MOSI/MISO. Buses as `ACC_SPI{SCLK COPI CIPO CS}`. Same names in docs, test-point values and firmware |
| Test points | In the sheet whose node they probe |
| Design blocks | Not used |
| Grid | Pin ends on 2.54 mm; two-pin parts centred so both ends land on grid |
| Wires | Split a wire where a pin or test point lands on it; add junctions at T-joins |
| Configuration straps | Follow the IC's datasheet: where pins have internal pull-ups, HIGH = floating and LOW = GND |
| Refs and values | Never on a wire or another symbol. For a symbol rotated 90°, field angle 90 gives horizontal text. Set `justify` explicitly (unset = centred); on rotated symbols it can flip sides, so check the render |

## Documentation on the sheet

- Explain why and what follows from it, and what was rejected. Don't restate what the drawing
  already shows (connections, hierarchy).
- Prefer tables and short bullet points with values over prose, so relations read at a glance.
  Use native KiCad tables for anything with rows and columns.
- Put each note next to the parts it describes. No large text boxes.
- Space circuit groups and their notes evenly over the sheet; keep clear of the title block.
- Mark estimates as estimates and say what would confirm them (e.g. "check on the bench").
- Cite the datasheet table or equation for numbers (e.g. "Table 8-2: 16.0 bits").
- When a sheet decision changes, update the markdown docs in the same change: board README,
  the design notes, the ADR if one covers it, and the changelog.

## KiCad 10 file format notes

- Symbol instances: `(symbol (lib_id "<lib>:X") (at x y rot) (unit n) … (pin "1" (uuid …)) …
  (instances (project "<project>" (path "/<root>/<block sheet>/<this sheet>" (reference "R1")
  (unit 1)))))`. KiCad lists every pin of the symbol in each unit's instance.
- The sheet's `lib_symbols` cache holds copies named `<lib>:X`, sub-units `X_1_1`. Changing a
  library symbol means updating the cache in every sheet that uses it.
- A local label connects to the hierarchical label of the same name in the same sheet.
- Tables: `(table (column_count n) (border …) (separators …) (column_widths …) (row_heights …)
  (cells (table_cell "text" (at x y 0) (size w h) (margins …) (span 1 1) (fill …) (effects …)
  (uuid …)) …) (uuid …))`, cells row by row.
- Power symbols are numbered `#PWRnn`; keep them unique per sheet.

## Checking the work

- Export a netlist with `kicad-cli sch export netlist` and check every net you touched, pin by
  pin, against the intent. Check for dangling wires and unconnected pins.
- Render the sheet (`kicad-cli sch export svg`) and look at it: overlaps, legibility, spacing.
- If only an older kicad-cli is available (KiCad 7), convert a copy first: drop KiCad 10-only
  tokens (`exclude_from_sim`, `in_pos_files`, `show_name`, `do_not_autoplace`, `margins`,
  `body_style`, `embedded_fonts`, `(hide yes)`, `(property private …)`, `(power global)`), and
  remove tables and images, which KiCad 7 can't load. Say that the check was done in KiCad 7.
- Ask the author to open the sheet in KiCad 10 after structural changes (new tables, new symbols).

## Git

- Commit only when asked. Push only when the author says to push, never as part of a commit.
- Commit only the files you changed; leave the author's own uncommitted edits alone and mention
  them.
- Never commit the `Claude outputs/` folder the desktop app creates; keep it git-ignored.
