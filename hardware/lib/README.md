# Shared library

One source of truth for every board in `hardware/`.

| Path | Contents |
|---|---|
| `minchu.kicad_sym` | Schematic symbols |
| `minchu.pretty/` | Footprints (e.g. the reverse-mount LED with its cutout) |
| `3dmodels/` | Component STEP models used by the PCB 3D view |

Add a part here once and use it on both boards. Note each part's source and datasheet revision in
the symbol's fields.

## Footprints

Copied unchanged from KiCad's built-in library unless noted, so the board doesn't depend on a
library update. 3D models still come from KiCad's install (`${KICAD10_3DMODEL_DIR}`).

| Footprint | Parts | Checked against | Notes |
|---|---|---|---|
| `QFN-40-1EP_5x5mm_P0.4mm_EP3.8x3.8mm` | AEM10330 | DS-AEM10330 v1.5, Fig. 23 | Matches: EP 3.80, pads 0.20 × 0.775 (datasheet 0.80). Thermal vias (3 × 3, Ø 0.2) added at layout. 3D model points to the UQFN-40 EP3.8 STEP (0.55 mm body; the part is 0.75 mm), since KiCad has no QFN-40 EP3.8 model. |
| `QFN-32-1EP_4x4mm_P0.4mm_EP2.65x2.65mm` | EFR32BG27 (QFN32) | BG27 datasheet rev 1.3, Table 7.2 | Close: EP 2.65 (Silabs land 2.80), pads 0.20 × 0.80 (0.22 × 0.76). The 2 × 2 EP paste matches Silabs (1.07 at 1.32 vs 1.10 at 1.30). |
| `MSOP-10_3x3mm_P0.5mm` | INA228 (DGS, VSSOP-10) | TI DGS0010A | JEDEC MO-187 BA; TI's land is 1.45 × 0.30, KiCad's 1.5 × 0.35. |
| `SOT-23-5` | OPA376 (DBV) | TI DBV | Standard. |
| `SOT-23-6` | TPS22917 (DBV) | TI DBV | Standard. |
| `JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal` | Qwiic connector | JST SH | Exact part. |
| `PinHeader_2x05_P1.27mm_Vertical_SMD` | Mini Simplicity (FTSH-105-01-L-DV-K-P) | Generic 2 × 5, 1.27 mm SMD | KiCad has no Samtec FTSH footprint. Check pads against Samtec's FTSH-105 land pattern before ordering. |
| `MountingHole_3.2mm_M3` | H1–H4 | — | Unplated, no annular ring. |

Still to draw (no KiCad match): ADXL366 (LGA-12, 2.2 × 2.3 mm), CPH3225A (two 1 × 1 mm bottom
terminals, not a 1210 chip), QBLP655R (reverse mount, Ø 2.40 cutout, 1.08 × 1.25 pads),
KXOB121K04F (23 × 25 mm, two back-side pads).
