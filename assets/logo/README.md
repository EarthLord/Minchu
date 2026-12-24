# Minchu logo

*Minchu* (ಮಿಂಚು) is Kannada for lightning, or a flash or glint. The logo is a working QR code: a diamond,
like the solar cell mounted at 45°, with lightning through it.

| Artwork | Versions | Use |
|---|---|---|
| `minchu-logo-*` | `color`, `black` | The logo. Scans to `https://earthlord.github.io/minchu` |
| `minchu-mark-*` | `color-on-light`, `color-on-dark`, `black`, `white` | Same diamond and bolt without the code, where the logo is too small to scan |

Yellow is `#FFC629`, ink is `#161A1D`. The white border belongs to the logo: keep it clear.

## On a PCB

Footprints are in [`hardware/lib/minchu.pretty`](../../hardware/lib/minchu.pretty).

| Footprint | Finishes | Size across |
|---|---|---|
| `Logo_Minchu_QR_15mm_*` | `SilkScreen`, `GoldSilk` | 20.5 mm, 21.9 mm with the gold frame. 0.4 mm modules |
| `Logo_Minchu_QR_19mm_*` | `SilkScreen`, `GoldSilk` | 25.7 mm, 27.1 mm with the gold frame. 0.5 mm modules |
| `Logo_Minchu_QR_15mm_Flex_*`, `Logo_Minchu_QR_19mm_Flex_*` | `CopperBolt`, `PolyimideBolt` | 21.0 mm, 26.3 mm. For flex only, see below |
| `Logo_Minchu_Mark_5mm_*`, `Logo_Minchu_Mark_10mm_*` | `SilkScreen`, `CopperMask`, `CopperBare`, `GoldSilk` | 5 mm, 10 mm |

| Finish | Layers | Look |
|---|---|---|
| `SilkScreen` | F.SilkS | White |
| `CopperMask` | F.Cu | Lighter shade of the mask colour |
| `CopperBare` | F.Cu + F.Mask | Plated copper (gold with ENIG) |
| `GoldSilk` | F.Cu + F.Mask + F.SilkS | White with a gold bolt (mark) or a gold frame (QR) |

- **QR: white is printed, dark is the mask.** Use a dark solder mask with white silkscreen. A white or
  yellow board needs an inverted footprint with black silkscreen.
- **QR: keep the area clear.** No pads, untented vias or cutouts under it: the fab clips silkscreen there.
- **QR: the bolt stays white, not gold.** In simulated photos a gold bolt that reflected dark made
  scanning unreliable, so the gold is in the frame.
- **Copper finishes have no net**, so a pour keeps its normal clearance. `CopperMask` needs a rule area
  (no copper pour) around it to be visible.
- Printed lines and gaps are at least 0.2 mm (JLCPCB's silkscreen limit is 0.15 mm).

## On flex with black coverlay

JLCPCB removes coverlay strips narrower than 0.5 mm, so the code's modules can't be cut out of the
coverlay. They are either printed on it, or etched in copper inside one opening. Results are from
simulated photos with two QR readers, not from real boards.

| QR | Bolt | Scanning |
|---|---|---|
| White silkscreen | White silkscreen | Good |
| White silkscreen | Bare polyimide (opening, no copper) | Good |
| White silkscreen | Bare copper | Good, but one reader failed when the gold reflected dark |
| White silkscreen | Copper under coverlay | One reader failed |
| Bare copper on bare polyimide | Bare copper | Good, but one reader failed when the gold reflected dark |
| Bare copper on bare polyimide | Bare polyimide | One reader failed |
| Copper under coverlay | Any | Does not scan |

The outer line can be any of these materials; it makes no difference to scanning.

**Footprints for flex:** `Logo_Minchu_QR_<15mm|19mm>_Flex_<CopperBolt|PolyimideBolt>`, white silkscreen
with a bare copper outer line.

- **The outer line is four bars, not a closed ring.** Coverlay is a film cut before it is laminated. A
  closed ring would cut its middle loose, so 1.85 mm of coverlay joins each corner. The closed-ring
  `Logo_Minchu_QR_*_GoldSilk` footprints are for rigid boards only.
- **Copper reaches 0.2 mm under the coverlay edge**, so a small shift in lamination still shows only gold.
- **The polyimide bolt has a rule area on F.Cu** (no tracks, vias or pour). Copper on the next layer down
  still shows through: keep it solid or empty behind the bolt, not patterned.
- **Ask the fab to confirm the narrow openings:** the bars are 0.5 mm wide and the bolt tips taper to
  about 0.2 mm.
- In simulated photos the 19 mm size read more reliably than the 15 mm one.

## How the code works

| | |
|---|---|
| Encoded text | `HTTPS://EARTHLORD.GITHUB.IO/minchu`. The capitals pack smaller; host names ignore case. The path keeps its case |
| Code | Version 3 (29 × 29), error correction M |

The bolt isn't pasted over the code. A QR code has unused bits after its text, and the values of those
bits were chosen so that the modules themselves form the bolt. The error correction is left for dirt,
glare and print flaws. Changing the link means drawing the logo again.
