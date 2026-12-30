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
| `QFN-40-1EP_5x5mm_P0.4mm_EP3.8x3.8mm` | AEM10330 | DS-AEM10330 v1.5, Fig. 23 | Matches: EP 3.80, pads 0.20 × 0.775 (datasheet 0.80). EP vias: 4 × Ø 0.15 drill / 0.35 pad (pin 41) where the 3 × 3 paste squares meet. Paste unchanged (≈ 62 % EP coverage; rounded corners clear the via pads by 0.1 mm). 3D model points to the UQFN-40 EP3.8 STEP (0.55 mm body; the part is 0.75 mm), since KiCad has no QFN-40 EP3.8 model. |
| `QFN-32-1EP_4x4mm_P0.4mm_EP2.65x2.65mm` | EFR32BG27 (QFN32) | BG27 datasheet rev 1.3, Table 7.2 | Close: EP 2.65 (Silabs land 2.80), pads 0.20 × 0.80 (0.22 × 0.76). EP vias: 5 × Ø 0.15 drill / 0.35 pad (pin 33) in a cross between the paste squares. Paste squares 1.025 at 1.375 pitch, edges touching the via pads (≈ 57 % EP coverage; stock was 1.07, 65 %). |
| `MSOP-10_3x3mm_P0.5mm` | INA228 (DGS, VSSOP-10) | TI DGS0010A | JEDEC MO-187 BA; TI's land is 1.45 × 0.30, KiCad's 1.5 × 0.35. |
| `SOT-353_SC-70-5` | OPA376 (DCK, OPA376AIDCKR) | TI DCK | Standard SC70-5. DCK pins differ from DBV: 1 +IN, 2 V−, 3 −IN, 4 OUT, 5 V+; the `OPA376` symbol is numbered for DCK. |
| `SOT-23-5` | Unused (was OPA376 DBV) | TI DBV | Kept for reference. |
| `SOT-23-6` | Unused (was TPS22917, DBV) | TI DBV | Kept for reference. |
| `Texas_DSBGA-4_0.78x0.78mm_Layout2x2_P0.4mm` | U7 (TPS22916BYFPR, YFP) | TI YFP0004, TPS22916 datasheet rev F | **Modified** copy of KiCad's `Texas_PicoStar_BGA-4_0.758x0.758mm_Layout2x2_P0.4mm` (same Ø 0.23 NSMD land at 0.4 mm): mask margin 0.05, paste 0.25 mm squares per TI's 0.1 mm stencil (was the round pad), fab, silk and courtyard (±0.85) redrawn for the 0.78 × 0.78 body. 3D model is the stock `WLP-4_0.83x0.83mm_P0.4mm` (stand-in). |
| `JST_SH_BM04B-SRSS-TB_1x04-1MP_P1.00mm_Vertical` | J1 Qwiic connector | JST SH | Used with the `Conn_01x04_MountingPin` symbol: the two `MP` tabs are on GND. |
| `JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal` | Unused (was J1) | JST SH | Exact part. |
| `PinHeader_2x05_P1.27mm_Vertical_SMD` | Mini Simplicity (FTSH-105-01-L-DV-K-P) | Generic 2 × 5, 1.27 mm SMD | KiCad has no Samtec FTSH footprint. Check pads against Samtec's FTSH-105 land pattern before ordering. |
| `MountingHole_3.2mm_M3` | H1–H4 | — | Unplated, no annular ring. |
| `C_0201_0603Metric`, `C_0402_1005Metric`, `C_0603_1608Metric` | Caps | Generic chip | 0201 for caps ≤ 1 µF on the mcu and accel sheets (earring size). |
| `R_0402_1005Metric`, `R_0603_1608Metric` | Resistors | Generic chip | 0603 on the eval board. `R_0402` is currently unused (was the RF π-pad). |
| `L_0201_0603Metric` | L3, L2 (RF match) | Generic chip | Murata LQP03HQ, 0201 (earring size). |
| `L_0402_1005Metric` | FB2, FB3 | Generic chip | |
| `L_1008_2520Metric` | L1 (AEM10330 inductor) | Generic 1008 | Not the exact Murata land. Copper-pour keep-out under it on the board. |
| `L_Murata_DFE201610P` | Unused (was L4 as BG27 DC-DC, then boost inductor) | Murata DFE201610P | |
| `Texas_DSBGA-6_0.88x1.268mm_Layout2x3_P0.4mm` | U10 (TPS612994YBHR, YBH) | TI YBH0006-C03, TPS61299 datasheet rev G | **Modified** copy of KiCad's `Texas_DSBGA-6_0.855x1.255mm_Layout2x3_P0.4mm_LevelB`: pads Ø 0.2 NSMD with 0.05 mask margin (was Ø 0.23), paste 0.21 mm squares (was 0.15), courtyard ±0.8 × ±1.0 (was ±1.43 × ±1.63), fab outline to the 0.88 × 1.268 body. 3D model is the stock `WLCSP-6_1.46x1.1mm_Layout3x2_P0.4mm`, turned 90° (larger stand-in). |
| `Crystal_SMD_WE_IQXC-26-4Pin_1.6x1.2mm` | Y1 (38.4 MHz HFXO, NDK NX1612SD) | NDK NX1612SD land pattern | Stock KiCad, unchanged. Pads 0.75 × 0.6 at 1.05 × 0.8 vs NDK 0.75 × 0.65 at 1.05 × 0.75: same outer extent, 0.2 mm gap instead of 0.1. Used with the `Crystal_GND24` symbol: pads 2 (cover) and 4 (thermistor) on GND. |
| `Crystal_SMD_2016-4Pin_2.0x1.6mm_Xtal13` | Unused (was Y1, TZ3398B) | KiCad 2016 4-pin | Pads renumbered for the 2-pin `Crystal` symbol (crystal on pads 1–2). |
| `Crystal_SMD_2012-2Pin_2.0x1.2mm_ProbeTabs` | Y2 (32.768 kHz LFXO) | KiCad 2012 2-pin | **Modified:** a Ø 0.8 mm probe tab above pad 1 and below pad 2 (Cu + mask, no paste), each joined by a 0.35 mm long, 6 mil (0.1524 mm) mask-covered neck. Stock pads and paste unchanged; silk trimmed clear of the tabs; courtyard is a polygon hugging the crystal and the two tabs. |
| `Crystal_SMD_2012-2Pin_2.0x1.2mm` | Unused (was Y2) | KiCad 2012 2-pin | |
| `ADXL366BCCZRL7` | ADXL366 (LGA-12) | Added by hand | Model `3D_models/ADXL366BCCZ-RL7.stp`. |
| `KXOB121K04F` | Solar cell | Added by hand | Model is `3D_models/KXOB061K08F-TR.stp`, a different KXOB cell (stand-in). |
| `SolderJumper-2_P1.3mm_Bridged_RoundedPad1.0x1.5mm`, `SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm` | JP2–JP5 use the open one; the bridged one is unused (was JP9) | KiCad Jumper library | Excluded from BOM and position files. The bridged one has a trace between the pads; cut it to open. |
| `R_0805_2012Metric`, `R_1206_3216Metric` | 14 Ω Qwiic source resistor (0805), 10 Ω bank resistor (1206) | Generic chip | |
| `L_0603_1608Metric` | FB1 ferrite bead (0603), L4 boost inductor (Murata DFE18SAN1R0MG0L) | Generic chip | KiCad has no separate ferrite footprint. Check L4 against Murata's DFE18SAN land pattern before ordering. |
| `Fiducial_1mm_Mask2mm` | FID1–FID3 | — | |
| `Logo_Minchu_QR_15mm_*`, `Logo_Minchu_QR_19mm_*` | Project logo, a QR code to `https://earthlord.github.io/minchu` | — | Two finishes: `SilkScreen`, `GoldSilk` (bare copper outer line, rigid boards only: a closed ring can't be cut in coverlay). For white silkscreen on dark mask. Board-only (no symbol, not in BOM or position files). Details: [`assets/logo/`](../../assets/logo/README.md). |
| `Logo_Minchu_QR_15mm_Flex_*`, `Logo_Minchu_QR_19mm_Flex_*` | Project logo for flex with black coverlay | — | Two bolts: `CopperBolt` (bare copper), `PolyimideBolt` (coverlay opening, no copper, F.Cu rule area). Bare copper outer line in four bars. Board-only. |
| `Logo_Minchu_Mark_5mm_*`, `Logo_Minchu_Mark_10mm_*` | Small mark, same diamond and bolt without the code | — | Four finishes: `SilkScreen`, `CopperMask`, `CopperBare`, `GoldSilk`. Board-only. |
| `PinHeader_1x02_P2.54mm_Vertical` | 2-pin header jumpers (PZ254V-11-02P): JP1, JP6, JP9–JP11, JP13–JP16 | Generic 1 × 2, 2.54 mm | |
| `SolderJumper-3_P1.3mm_Bridged12_RoundedPad1.0x1.5mm` | 3-pad jumpers defaulting to A–C (JP8) | KiCad Jumper library | Pads 1–2 (A–C) bridged by a trace. Use with the `SolderJumper_3_Bridged12` symbol, which draws the same bridge. |
| `SolderJumper-3_P1.3mm_Open_RoundedPad1.0x1.5mm` | Unused (was JP11, JP12 for the LFXO) | KiCad Jumper library | KiCad has no pads 2–3 bridged version: solder B–C at assembly. |
| `Potentiometer_Bourns_TC33X_Vertical` | LED trimmers (TC33X-2-501E) | Bourns TC33 | Exact part. |
| `SW_SPDT_Wurth_WS-SLSU_450404015514` | SW1, SW3, SW5 (Würth 450404015514) | Würth datasheet rev 002.000, recommended land pattern | Copy of `SW_SPDT_Shouhan_MSK12C02` (same pin positions: pin 2 0.75 mm off-centre toward pin 3, pegs at ±1.5). Changed to Würth's land: signal pads 0.7 × 1.1 at y −2.05 (outer edge 2.6 from the pegs), frame tabs 1.0 × 0.8 at ±3.75, ±1.15, peg holes Ø 0.9. Frame tabs unnumbered; the frame floats. The MSK12C02 also fits. 3D model is the MSK stand-in. |
| `SW_SPDT_Shouhan_MSK12C02` | Unused (was SW1, SW3) | Shou Han MSK12C02 | **Modified:** the 4 frame legs (`SH`) are unnumbered, so they need no symbol pin; the frame floats. |
| `TestPoint_Pad_D1.5mm` | Test points | — | 1.5 mm SMD pad, sized for a probe hook. |
| `SW_DPDT_Hroparts_K3-2235S-L1` | SW2 (K3-2235S-L1, LCSC C188179) | LCSC PCB layout drawing | Drawn here, body and silk styled on KiCad's JS202011JCQN. Pads 1.2 × 1.95 at 2.5 mm pitch, rows 5.65 mm apart; pad 4 under pad 1. Locating holes 0.9 mm (measured, not dimensioned). 3D model `3D_models/SWS030-020V22SSA.stp` (compatible part). |
| `CPH3225A`, `LED_QBLP655R-R03-S2897_D2mm_ReverseMount` | Supercaps, LEDs | Added by hand | Models in `3D_models/`. |
| `ANT2012LL13R2400A` | AE1 (Pulse/Yageo 2.4 GHz chip antenna) | Datasheet land pattern (eval-board reference) | Added by hand. Pad 1 = S1 feed (top-left from the top side), pads 2 = S2 and S3 GND. Model `3D_models/ANT2012LL13R2400A.stp`. |
| `SW_DIP_SPSTx10_Slide_KingTek_DSHP10TS_W7.62mm_P1.27mm` | SW4 (KingTek DSHP10TSGER, LCSC C3293148) | KiCad, KingTek DSHP10TS | Exact family. |

Symbols `SolderJumper_2_Bridged` and `SolderJumper_2_Open` are KiCad's Jumper-library symbols, redrawn
with the same line style as `SolderJumper_3_Open`.

Symbol `PWR_FLAG` is KiCad's power-library symbol, unchanged; it marks rails fed through jumpers,
ferrites or connectors as driven, for ERC.

Symbol `SolderJumper_3_Bridged12` is KiCad's Jumper-library symbol, unchanged: pins 1 (A) and 2 (C)
are drawn bridged, matching the bridged footprint.

Symbol `TPS22916` is a copy of `TPS22917` with the CT and QOD pins removed and the pins numbered for
the YFP balls (A1 VOUT, A2 VIN, B1 GND, B2 ON); the pin positions are unchanged, so it drops into
the same wiring. It fits every TPS22916x YFP version.

Symbol `TPS61299_YBH` is a copy of `TPS22917` with the box widened and pins redrawn for the YBH
balls (A1 VIN, B1 SW, C1 EN, A2 GND, B2 VOUT, C2 VSEL); it fits every TPS61299x YBH version.

Symbol `Antenna_Shield` is KiCad's Device-library symbol (pin 1 antenna, pin 2 shield/GND), redrawn
in this library's format; AE1 uses it mirrored so pin 2 sits away from the feed trace.
