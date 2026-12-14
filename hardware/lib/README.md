# Shared library

One source of truth for every board in `hardware/`.

| Path | Contents |
|---|---|
| `minchu.kicad_sym` | Schematic symbols |
| `minchu.pretty/` | Footprints (e.g. the reverse-mount LED with its cutout) |
| `3D_models/` | STEP models for parts KiCad has no model for, referenced as `${KIPRJMOD}/../lib/3D_models/…` |

Add a part here once and use it on both boards. Note each part's source and datasheet revision in
the symbol's fields.

## Footprints

Copied unchanged from KiCad's built-in library unless noted, so the board doesn't depend on a
library update. 3D models come from KiCad's install (`${KICAD10_3DMODEL_DIR}`) unless the part's
model is in `3D_models/`.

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
| `C_0201_0603Metric`, `C_0402_1005Metric`, `C_0603_1608Metric` | Caps | Generic chip | 0201 for caps ≤ 1 µF on the mcu and accel sheets (earring size). |
| `R_0402_1005Metric`, `R_0603_1608Metric` | Resistors | Generic chip | 0603 on the eval board; 0402 for the RF π-pad R16. |
| `L_0402_1005Metric` | L3, L4 (RF match), FB2, FB3 | Generic chip | |
| `L_1008_2520Metric` | L1 (AEM10330 inductor) | Generic 1008 | Not the exact Murata land. Copper-pour keep-out under it on the board. |
| `L_Murata_DFE201610P` | L2 (BG27 DC-DC, DNP) | Murata DFE201610P | |
| `Crystal_SMD_2016-4Pin_2.0x1.6mm_Xtal13` | Y1 (39 MHz HFXO) | KiCad 2016 4-pin | **Modified:** pads renumbered so the crystal is on pads 1–2 (package pins 1 and 3) to match the 2-pin symbol. Case pads 3–4 have no net. |
| `Crystal_SMD_2012-2Pin_2.0x1.2mm` | Y2 (32.768 kHz LFXO) | KiCad 2012 2-pin | |
| `ADXL366BCCZRL7` | ADXL366 (LGA-12) | Added by hand | Model `3D_models/ADXL366BCCZ-RL7.stp`. |
| `KXOB121K04F` | Solar cell | Added by hand | Model is `3D_models/KXOB061K08F-TR.stp`, a different KXOB cell (stand-in). |
| `SolderJumper-2_P1.3mm_Bridged_RoundedPad1.0x1.5mm`, `SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm` | JP10, JP11 (BG27 DC-DC select) | KiCad Jumper library | Excluded from BOM and position files. The bridged one has a trace between the pads; cut it to open. |

Symbols `SolderJumper_2_Bridged` and `SolderJumper_2_Open` are KiCad's Jumper-library symbols, redrawn
with the same line style as `SolderJumper_3_Open`.

Still to draw (no KiCad match): CPH3225A (two 1 × 1 mm bottom terminals, not a 1210 chip),
QBLP655R (reverse mount, Ø 2.40 cutout, 1.08 × 1.25 pads).
