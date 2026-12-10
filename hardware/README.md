# Hardware

KiCad projects, one per board, sharing one library. KiCad 9 or later (it adds design blocks, used
for circuits shared between boards).

| Board | Purpose | Status |
|---|---|---|
| [earring-flex/](earring-flex/) | The earring itself: 4-layer flex PCB that folds up. Carries only what eval testing shows is needed. | Design notes only |
| [eval-rigid/](eval-rigid/) | Same circuit on a rigid bench board, with options and current measurement. Built and tested first. | Planned, next |
| [DESIGN-NOTES.md](DESIGN-NOTES.md) | Circuit notes shared by both boards, until they move into the schematics | Temporary |
| [lib/](lib/) | Symbols, footprints, 3D models and circuit blocks shared by every board | Empty |

## Conventions

- **Document in the schematic.** Each sheet gets a text box: what the block does, why it's built
  that way, and which ADR to read. Key parts get a `Decision` field (e.g. `ADR-0003`), which carries
  into the BOM.
- **Board notes on the PCB.** Stackup, stiffeners and fold lines go on a user/fab layer.
- **No generated outputs in git.** Gerbers, BOMs, placement files and PDFs are built by CI (KiBot)
  and attached to tagged releases (`earring-flex-vX.Y`).
- Each board README keeps a revision table: revision, date, what changed, git tag.
