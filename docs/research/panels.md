# 7.8" panel compatibility matrix

Snapshot date: **2026-12-12**. Prices are as seen from Taiwan.
Evidence labels (same as [`../requirements.md`](../requirements.md)): **C** confirmed (datasheet, official page, source code/netlist), **R** reported (seller, forum, repo issue, third-party table), **E** estimated (our inference, reasoning given), **U** unknown. `[Sn]` points to [Sources](#sources).
FX: **1 USD = 33.07 TWD** (open.er-api.com, 2026-12-12 00:02 UTC) [S30].

## TL;DR

| Question | Answer |
|---|---|
| B/W bring-up panel | **ED078KC1**, bare, NT$1,451–1,593 on AliExpress with free shipping. It is the only 7.8" panel EPDiy lists as "yes, tested" on V7 (C [S4]) |
| Color panel | **EC078KH7** (Kaleido 3), NT$2,638 new / NT$1,499 B-grade (R [S20]). Buy it after B/W bring-up works and after the seller sends photos of every FPC tail |
| Can EPDiy V7 drive EC078KH6/KH7 today? | **Not demonstrated.** It may work as a grayscale panel if the pinout matches (E). Main has no color/CFA support, and nobody has written a 7.8" color definition, a waveform or a test report. See [§4.1](#41-can-epdiy-v7-drive-ec078kh6kh7-today) |
| Is the ED078KC1 pinout the same as EC078KH6/7? | **U.** Only Modos' screen list says "40-pin TTL, same adapter" (R [S11]). The E Ink datasheet sits behind a request form |
| Biggest unknowns | KH6/KH7 datasheet (rails, power sequence, front-light and touch FPCs), CFA layout, waveform |

## 1. Identity and mechanics

| Panel | E Ink model no. | Tech | Resolution | Outline (mm) | Mass | Front light / touch in the part | Repair part for | Lifecycle |
|---|---|---|---|---|---|---|---|---|
| **EC078KH7** | SC1452-GHE (R [S11]) | Kaleido 3, anti-glare film (C [S2]) | 1404×1872 B/W, 702×936 color, 300/150 ppi (C [S2]) | 127.6×173.8×**1.95** (C [S2]) | **76±5 g** (C [S2]) | Page says "with glass touch and front light" (C [S2]). Bare ED078KC2 is 0.78 mm / 36.9 g, so the 1.95 mm / 76 g figure most likely includes the FL + touch stack (E). Repair listings don't say either way (U) | PocketBook InkPad Color 3 PB743K3 (R, ≥5 AliExpress sellers [S20]) | Listed on E Ink site (C [S2]). Not in E Ink sample shop (C [S21]) |
| **EC078KH6** | SC1452-GHD (R [S11]) | Kaleido 3, PET surface "no haze" (C [S1]) | Page says 1264×1680, but its own AA 118.638×158.184 mm at 300 ppi gives 1404×1872, the same as KH7 and KC2 (C conflict, E 1404×1872) | 127.6×173.8×**1.83** (C [S1]) | 76±5 g (C [S1]) | Same wording and same inference as KH7 (C/E) | InkPad Color 3 "PB743", single listing (R [S20]) | Listed (C [S1]) |
| **ED078KC1** | — | Carta 1.2 (R [S11]) | 1872×1404, 300 ppi (C [S4]) | 173.8×127.6×0.78 (R, Waveshare raw panel [S23]) | 38 g (R [S23]) | None: "No backlight" (R [S23]). Sellers also list a "no touch no backlight" version (R [S20]) | Nook GlowLight Plus 7.8, Likebook (R [S20]). Kobo Aura One (R [S25]) | No E Ink product page (C, page missing). Probably EOL (E) |
| **ED078KC2** | VB3300-GHC (C [S3]) | Carta, pure reflective (C [S3]) | 1404×1872, 84.5 µm pitch (C [S3]) | 127.6×173.8×**0.78** without FPC (C [S3]) | **36.9±5 g** (C [S3]) | None (C [S3]) | PocketBook InkPad 4 / Vivlio, Likebook (R [S20]) | DigiKey: **Obsolete**, 4 in stock (C [S22]) |
| ED078KH1 | — | Carta (R [S11]) | 1872×1404 (R [S11]) | U | U | Title says "Touch screen with Lcd Backlight" (R [S20]) | Kobo Aura One N709 (R [S20]). Conflicts with [S25], which names ED078KC1 for the Aura One | U |
| ED078KH3 | — | Carta 1.2 (R [S11]) | 1872×1404 (R) | U | U | "Touch screen with Lcd Backlight" (R [S20]) | RIDIBOOKS Paper Pro (R [S20]) | U |
| ED078KH4 / KHB | VB3300-GHB (R [S11]) | Carta (R) | 1872×1404 (R) | U | U | U | PocketBook InkPad 3 Pro PB740 (R [S20]) | U |
| EC078KH3 / KH5 | SC1452-GHA / GHC (R [S11]) | Kaleido Plus (R [S11]) | 1872×1404 (R) | U | U | U | InkPad Color PB741 / InkPad Color 2 PB743C (R [S20][S24]) | U |
| "EC078KH8" | — | U | U | U | U | U | eBay seller (0 feedback) lists it "for InkPad Color 3, not 1/2" (R [S24]) | No E Ink page found (U) |

Other 7.8" color devices: the BOOX Tab Mini C uses a 7.8" Kaleido 3 at 1404×1872 / 702×936 with an AG glass cover lens (R [S26]), but we found no part number (U). We found no 7.8" color Meebook (U).

Mass budget: a KH6/KH7 module at 76 g is **38%** of the ≤200 g flat target in requirements.md (C numbers, E share).

## 2. Interface, connector, rails

None of these panels has an integrated controller (TCON). The host drives the gate and source drivers directly (R [S11], Glider list of "screens without controller").

| Panel | Interface | Main FPC | Public pinout? | Evidence |
|---|---|---|---|---|
| ED078KC1 | 16-bit parallel TTL (D0–D15). Gate: CKV/SPV/MODE. Source: XCL/XSTL/XLE/XOE | 40-pin, 0.5 mm. EPDiy V7 uses Hirose FH12-40S-0.5SH | No E Ink sheet. EPDiy V7 netlist works as a de-facto pinout and was tested with this panel | C [S4][S10] |
| ED078KC2 | Same 16-bit TTL (C [S3]) | 40-pin. Datasheet connector: P-TWO 196033-40041-1 | **Yes**, public datasheet. Pin-for-pin identical to the EPDiy V7 40-pin net map ([§2.1](#21-40-pin-assignment)) | C [S3][S10] |
| ED078KH1/KH3/KH4 | TTL, 40-pin, adapter 40P-A | 40-pin | No | R [S11]. A seller lists KC1/KC2/KH1/KH4 as one item (R [S20]) |
| **EC078KH6/KH7** | TTL, 40-pin, adapter **40P-A (same as ED078KC1)** | 40-pin, pitch U | **No**: datasheet is behind E Ink's form | R [S11] / U |
| FL and touch tails (all stacks) | U | Separate FPCs (E) | No | U |

### 2.1 40-pin assignment

Source: ED078KC2 datasheet §5.1.1 (C [S3]), checked against the EPDiy V7 netlist, connector U6 (C [S10]).

| Pin | Signal | EPDiy V7 net | | Pin | Signal | EPDiy V7 net |
|---|---|---|---|---|---|---|
| 1 | VGL | `/-20V` | | 13 | XCL | `/XCL` |
| 2, 4, 35, 37, 39 | NC | unconnected | | 14–21 | D0–D7 | `/D0`–`/D7` |
| 3 | VGH | `/+22V` | | 23–30 | D8–D15 | `/D8`–`/D15` |
| 5, 11 | VDD | `EPD_VDD` | | 31 | XSTL | `/XSTL` |
| 6 | MODE | `/EP_MODE` | | 32 | XLE | `/LEH` |
| 7 | CKV | `/CKV` | | 33 | XOE | `/EP_OE` |
| 8 | SPV | `/EP_STV` | | 34 | TEST ("connect to VDD") | `EPD_VDD` |
| 9, 12, 22 | VSS | `GND` | | 36 | VPOS | `/15V` |
| 10 | VCOM | `/EP_VCOM` | | 38 | VNEG | `/-15V` |
| | | | | 40 | Border | `/BORDER` |

The EPDiy V7 schematic names this connector symbol **"ED078KH6"** (C [S10]). We found no E Ink part with that name, so we read it as a label and not as evidence of KH6 support (E).

### 2.2 Supply rails and timing

| Rail | ED078KC2 typ (range) [S3] | EPDiy V7 (TPS651851) net [S10] | Note |
|---|---|---|---|
| VDD | 3.3 V (3.0–3.6), 12 mA typ | `EPD_VDD` | — |
| VPOS / VNEG | +15 / −15 V (±0.4) | `/15V` / `/-15V` | match |
| VGH | +25 V (24–26) | `/+22V` | V7 is about 3 V under the KC2 spec, yet ED078KC1 runs on V7 (C/R [S4]). Measure it (E) |
| VGL | −23 V (−24 to −22) | `/-20V` | same as VGH |
| VCOM | −0.3 to −4 V, "adjusted" per panel, set ±0.1 V of the label | `/EP_VCOM`, set in software since v6 (C [S5]) | Read the sticker on the FPC |
| EC078KH6/KH7 rails | U | — | Needs datasheet |

ED078KC2 also specifies (C [S3]):
- Power: 164.6 mW typ, 6.57 W max (85 Hz waveform). Standby 0.17 mW. VCOM inrush about 1.5 A.
- Timing: XCL ≤ 60 MHz (t_cy ≥ 16.67 ns, typ 50 ns). CKV ≤ 200 kHz.
- Power-off: switch VGL off only after VPOS/VNEG have discharged. VGL must stay below VCOM while the rails decay.

EPDiy runs ED078KC1 at bus_speed 11 MHz (C [S5]).

## 3. Is ED078KC1 pin-equal to EC078KH6/7?

| Evidence | What it says | Label |
|---|---|---|
| Modos Glider screen list [S11] | EC078KH3…KH7: TTL, 40 pins, adapter 40P-A, the same entry as ED078KC1. None is marked tested. Glider's own caveat: "no guarantee that it would work, even if it's listed as tested" | R |
| EPDiy #266 [S8] | A 6" Kaleido panel "works good with the 34 pin connector", the same one used for B/W ED060XC3 | R (6" analogue only) |
| EPDiy #366 / discussion #399 [S7] | Issue author: 6" color panel FPC is "the same as the 060XCH" | R (6" analogue) |
| E Ink KH7 page vs KC2 datasheet [S2][S3] | Same active area (118.638×158.184) and outline (127.6×173.8) | C, mechanical only |
| KH6/KH7 datasheet | Not public | U |

**Verdict:** the 40-pin map is *probably* the same (E), but nothing confirms it. Verify with [§9](#9-verify-the-pinout-before-power-on).

## 4. Driver support

| Driver | ED078KC1 | Other 7.8" B/W | EC078KH6/KH7 | Color / CFA |
|---|---|---|---|---|
| EPDiy `main` @ `42c16127` (2026-08-23) | "yes, tested", v7, 16 data lines (C [S4]). Definition: 1872×1404, 16-bit, 11 MHz, borrowed `epdiy_ED047TC2` waveform (C [S5]) | Not listed (C). Should run with the ED078KC1 definition if the map is identical (E) | Not listed (C) | None in main (C [S5]) |
| EPDiy `s3_color_implementation` @ `47e31ccd` (2025-12-14) | Same definition with `epdiy_ED097TC2` waveform at 10 MHz (C [S6]) | — | **No 7.8" color definition** (C [S6]) | `DISPLAY_CFA_KALEIDO` for **EC060KH5 (6", 8-bit)** only, plus `epd_draw_cpixel()` and a gamma curve (C [S6]). A commit says "Kaleido working as expected" (R [S6]). The branch is 67 commits ahead and 40 behind main, unmerged, and its author calls it "personal experimentation" (C/R [S6][S7]) |
| Modos Glider + Caster (FPGA) @ `ed94ef7` | 40P-A adapter (R [S11]) | KC2, KH1, KH3, KH4 on 40P-A (R) | Listed on 40P-A, **untested** (R [S11]) | README claims Kaleido, DES and Triton CFA support (R [S11]) |
| IT8951 (Waveshare 7.8" HAT) | Waveshare sells the raw 7.8" panel (R [S23]) | — | U | None. Closed firmware that needs a vendor .wbf (R [S9]) |

### 4.1 Can EPDiy V7 drive EC078KH6/KH7 today?

**Short answer: nobody has shown it working.** We found no issue, discussion or code for a 7.8" color panel. If the 40-pin map matches, V7 should show a grayscale image through the CFA, which looks like colored fringing (E). Color rendering needs the unmerged branch or our own CFA mapping. What's missing:

| # | Missing | Status | How to close it |
|---|---|---|---|
| 1 | Confirmed 40-pin map and rail limits | U (datasheet gated) | [§9](#9-verify-the-pinout-before-power-on). Ask E Ink, a distributor or a seller for the sheet |
| 2 | `EpdDisplay_t` for EC078KH7 | Absent in main and in the branch (C [S5][S6]) | Copy the ED078KC1 struct and add a CFA field (E, one struct) |
| 3 | CFA map for 7.8" Kaleido 3 | U | Microscope plus line test pattern ([§5](#5-kaleido-cfa-layout)) |
| 4 | Waveform | Only borrowed generic tables, nothing Kaleido-tuned (C [S5]) | [§6](#6-waveforms) |
| 5 | VCOM | Per-panel sticker (C [S3]) | Read the sticker. `epd_set_vcom()` |
| 6 | Color pipeline in main | Branch stale and diverged (C [S6]) | Port `epd_draw_cpixel`, or apply the CFA in our own renderer before the 4bpp framebuffer |
| 7 | Front light and touch | Out of EPDiy's scope. The maintainer points to LVGL for touch (R [S8]) | Our own drivers, after the FPC pinouts are known |
| 8 | Gate rails | V7 gives +22/−20 V. KC2 asks for +25/−23 V (C [S3][S10]) | Get the KH7 datasheet value. Scope the rails |

## 5. Kaleido CFA layout

| Panel / generation | Layout | Label |
|---|---|---|
| EC078KH7 | Color grid 702×936 is half the mono resolution on each axis, so one color dot spans 2×2 mono pixels | C (numbers [S2]) / E (geometry) |
| Kaleido 3 in general | At least two layouts exist: RGB at 1 px per color, and 2R/2G/1B (5/3 px per color on average) | R [S11] |
| EC060KH5 (6"), EPDiy branch | `(x + y) % 3` maps to 0 = B, 1 = G, 2 = R. A commit notes the "KH3 has different color pattern" | C code [S6] |
| Kaleido 1, PocketBook 633 (6") | Diagonal stripes, `(x/3 + y) % 3` | R [S13] |
| **EC078KH6 / KH7** | **U.** Must be measured per panel | U |

## 6. Waveforms

| Item | Finding | Label |
|---|---|---|
| Public vendor waveform for any 7.8" panel | None found | U |
| E Ink's position | Datasheet: characteristics "only guaranteed under the controller & waveform provided by E Ink" | C [S3] |
| Hobbyist access | One hobbyist dropped a 6" Kaleido project because E Ink would not provide the waveform. Another notes .wbf files are only available under NDA | R [S8][S9] |
| What EPDiy uses for ED078KC1 | Tables borrowed from other panels: ED047TC2 (main), ED097TC2 (branch) | C [S5][S6] |
| Tooling | inkwave (.wbf to .wrf/JSON) [S27]. EPDiy `scripts/waveform_hdrgen.py` and `epdiy_waveform_gen.py` (C [S5]). aceisace python-waveform-parser, Hanley-Yao WaveHack (IT8951 capture) (R [S9]). Glider IWF tools (R [S11]) | C/R |
| Extracting from a device | Glider: from a panel/controller flash dump or T1000 SPI flash (R [S11]). Kobo: hidden eMMC partition, postmarketOS extractor (R [S28]). PocketBook: firmware zip format partly documented (R [S29]). Where the InkPad Color 3 keeps its waveform is U | R / U |
| Legality | Not legal advice. Waveforms are E Ink proprietary data shared under NDA (R [S9]). Extracting from a device you own for interoperability may be tolerated in some jurisdictions; redistributing is the risky part (E). **Policy: never commit .wbf files or tables derived from them. Ship an extractor the builder runs on their own dump** | E |

## 7. Price and availability (2026-12-12)

All AliExpress rows were read from the search-result data served to a Taiwan visitor: TWD, "Free shipping" badge, shipped from CN, tax excluded [S20]. Sale prices change daily; a manual browser check the same day saw ED078KC1 at NT$1,403–1,419 (R). Item URLs follow the pattern `https://www.aliexpress.com/item/<id>.html`.

| Panel | What the listing claims | NT$ | ≈ US$ | Ship to TW | Sold | Item id / URL |
|---|---|---|---|---|---|---|
| ED078KH3 | "Touch screen with Lcd Backlight", RIDIBOOKS Paper Pro | **1,387** | 41.94 | free | 6 | 1005012072228604 |
| ED078KC1 | "New Original", Nook GlowLight Plus 7.8 / Likebook | **1,451** | 43.88 | free | 16 | 1005011751696198 |
| ED078KC1 | same, another listing | 1,577 / 1,593 | 47.68 / 48.17 | free | 7 / 30 | 1005011797298038, 1005009467939928 |
| KC1/KC2/KH1/KH4 | "no touch no backlight" | 1,701 | 51.44 | free | 27 | 1005005578601383 |
| ED078KC2 | for PocketBook InkPad 4 / Vivlio | 1,757 | 53.13 | free | 2 | 1005013272401610 |
| ED078KH4 / KHB | for PocketBook InkPad 3 Pro PB740 | 1,757 | 53.13 | free | 90 | 1005013115189802 |
| ED078KC2 | for Likebook | 1,973 | 59.65 | free | 17 | 1005008350737692 |
| ED078KH1 | "Touch screen with Lcd Backlight", Kobo Aura One N709 | 2,089 | 63.18 | free | 6 | 1005005681554767 |
| **EC078KH7** B-grade | "The Screen Is Defect!" / "B-grade" | **1,499** / 1,746 | 45.33 / 52.79 | free | 5 / 1 | 1005011882986804, 1005011875764452 |
| **EC078KH7** new | "New Original … InkPad Color3", sale price; regular NT$3,117 | **2,638** | 79.78 | free | 18 | [1005009748811879](https://www.aliexpress.com/item/1005009748811879.html) |
| EC078KH7 new | other sellers | 2,638–3,346 | 79.78–101.18 | free | 0–4 | 1005011832822401, 1005011830651284, 1005013069565633, 1005013069453225 |
| EC078KH6 | only listing found | 5,885 | 177.94 | no free-shipping badge (cost U) | 0 | 1005012635539979 |
| EC078KH3 | InkPad Color PB741 | 2,799 | 84.62 | free | 106 | 1005004763711260 |
| EC078KH5 | InkPad Color 1/2 | 2,868 / 5,119 | 86.72 / 154.78 | free | 0 / 2 | 1005013496173890, 1005007137181218 |

Other channels:

| Channel | Item | Price | Label |
|---|---|---|---|
| DigiKey TW [S22] | ED078KC2, obsolete, 4 in stock | NT$4,054 (US$122.58). Shipping U | C |
| Waveshare [S23] | "7.8inch e-Paper" raw panel (part number not stated; ED078KC1 per sellers) | US$100.99 (NT$3,340), **out of stock** | C price / R part |
| LCSC | ED078KC2 C17656744 | about US$202 for 1 pc | R (search snippet) |
| eBay [S24] | ED078KC1 US$69.35 + US$6. EC078KH3 US$144.40 + 6. EC078KH5 US$185.25 + 6. "EC078KH8" US$125, free shipping, 0-feedback seller. Destination for the shipping price not shown | — | R (search snippets; eBay blocked direct fetch) |
| Ruten (TW) | ED078KC1, cross-border only | NT$3,430 | R (manual check) |
| Shopee TW / Yahoo TW | no panel listings | — | R (manual check) |
| Taobao / Xianyu | not checked (login required) | — | U |
| E Ink sample shop [S21] | no 7.8" Kaleido 3 offered (2.84", 13.3", 25.3", 75" only) | — | C |

Taiwan import rules:
- Goods with a customs value of **≤ NT$2,000** are exempt from duty and business tax, up to 6 times per half-year (C [S31]).
- Since 2026-03-01, personal express imports must be pre-confirmed in the EZ WAY app (R [S32]).
- So one ED078KC1 or one B-grade KH7 stays under the threshold. A new KH7 (NT$2,638) does not: expect 5% business tax plus duty at a rate we don't know (E).

### 7.1 7" alternative checked (2026-12-12)

| Panel | Type | AliExpress single unit | Notes |
|---|---|---|---|
| EC070KH2 | 7" Kaleido 3, 1264×1680 | NT$4,206 (one seller, Kobo Libra Colour repair part) | Touch + front light per E Ink; pinout, pin count and EPDiy support unknown |
| ED070KC4 | 7" Carta 1200/1300, 1680×1264 | NT$2,477 | Kobo Libra 2 panel; bare; pinout unknown |

**Conclusion:** 7" costs more than 7.8" per panel (KH7 NT$2,640–3,150, ED078KC1 bare NT$890). 7.8" panels are widely resold as surplus; 7" panels appear only as low-volume repair parts. EPDiy ships no 7" display definition, and only ED078KC1 is tested on V7. Stay at 7.8".
Sources: https://www.aliexpress.com/w/wholesale-EC070KH2.html · https://www.aliexpress.com/item/1005012025793551.html · https://www.eink.com/product/detail/EC070KH2 · https://www.eink.com/product/detail/ED070KC4

## 8. Recommendation (ranked)

| Rank | Buy | Why | Listing |
|---|---|---|---|
| **B/W 1** | ED078KC1 bare | Only 7.8" panel EPDiy tested on V7 (C [S4]). Plugs straight into V7's 40-pin FH12. Cheapest. Under NT$2,000 | 1005011751696198 (NT$1,451) or 1005009467939928 (NT$1,593, 30 sold) |
| B/W 2 | ED078KC2 bare | Public datasheet with rails, timing and power sequence (C [S3]), and the same 40-pin map. Our electrical reference | 1005013272401610 (NT$1,757) |
| ~~Color 1~~ | ~~EC078KH7 B-grade~~ | **Dropped 2026-12-12: no sacrificial units, buy new.** Low-cost sacrificial unit for FPC-tail photos, pinout signature and CFA microscopy. Only if the seller states the defect: cosmetic is fine, line or pixel defects confuse CFA mapping (E) | 1005011882986804 (NT$1,499) |
| **Color 1** | EC078KH7 new | Primary panel (color is the main product). Bought together with ED078KC1; KC1 brings up the V7 board first and is the reference for unpowered pin-by-pin checks of KH7 | 1005009748811879 (NT$2,638) |
| Skip | EC078KH6 | One listing at 2.2× the KH7 price, glossy PET surface, same unknowns (R/C) | — |
| Side track | ED078KH3 or ED078KH1 "with backlight + touch" | Cheapest laminated FL + touch stack to reverse-engineer. The Aura One has warm + cold light: KOReader drives LM3630A "white" and "red" channels (R [S14]) | 1005012072228604 (NT$1,387), 1005005681554767 (NT$2,089) |

Skip DigiKey KC2 (NT$4,054, obsolete) and Waveshare (out of stock) unless the repair-market units turn out bad.

**Added 2026-12-12 (reported, public E Ink doc):** E Ink's own MeeNote EVK quick-start guide for the 7.8" Kaleido **Plus** panel lists a **45P FFC** to a "Kaleido plus color EPD bridge board", a separate **12P touch FFC** and a separate **8P front-light FFC** ([Quick Start Guide - MeeNote for 7.8" Kaleido Plus (SC1452-GHA)](https://shopkits.eink.com/en/download/0223013118ay621796/Quick%20Start%20Guide%20-%20MeeNote%20for%207.8''%20Kaleido%E2%84%A2%20Plus%20ePaper%20Display%20(SC1452-GHA).pdf)). E Ink's KH7 product photo also shows three tails. So expect KH7 = main EPD tail + touch tail + front-light tail; the main tail's pin count on KH7 itself is still unknown. No public KH6/KH7 datasheet was found (web, Taobao "规格书" search, seller 墨非墨电子书 has none).

## 8.1 Open questions (need a datasheet or seller photo)

| # | Question | Source to ask | Blocks |
|---|---|---|---|
| 1 | KH6/KH7 40-pin map, VGH/VGL/VPOS/VNEG/VCOM values, power sequence | E Ink datasheet (request form or distributor) | Color power-on |
| 2 | Do KH7 repair parts include FL + touch? How many FPC tails (40-pin main + FL + touch)? | Seller photos of the back and every tail | Thickness, mass, FL design |
| 3 | FL LED config: warm/cold strings, LED count, forward voltage, FL FPC pins. LM3630A is a boost "string" driver, so LEDs are probably in series (E) | Datasheet or bench measurement | FL driver |
| 4 | Touch controller IC, FPC pinout, I2C address, INT/RST | Photo of the touch FPC chip marking | Touch driver |
| 5 | KH6/KH7 CFA layout | Microscope photo | Color rendering |
| 6 | What does "PCB included: Yes" mean on the KH7 listing? | Seller | Ordering |
| 7 | InkPad Color 3: KH6 vs KH7 vs "KH8" batches? | Label photo | Ordering |
| 8 | VCOM sticker value on the actual unit | Photo before shipping | Setup |
| 9 | Are ED078KH1/KH3 really 40-pin with the KC2 map? | Tail photo + [§9](#9-verify-the-pinout-before-power-on) | FL/touch side track |
| 10 | Where does the InkPad Color 3 store its waveform? | Firmware and device dump analysis | Color quality |
| 11 | Are V7's +22/−20 V gate rails within KH7 spec? | Datasheet, scope | Reliability |

## 9. Verify the pinout before power-on

Do every step on the known-good ED078KC1 first. It becomes the "golden" reference.

1. **Labels:** photograph the FPC labels: part number, FPL/lot, VCOM (e.g. "-1.65"). No VCOM sticker means stop and ask the seller.
2. **Geometry:** count the contacts and measure the tail width with calipers (40 × 0.5 mm ≈ 20 mm). Note which side the contacts and the stiffener are on. Glider ships 40P-A (contacts down) and 40P-B (contacts up), so orientation varies [S11]. Compare with V7's FH12 footprint.
3. **Copper read-out:** under magnification, find the wide traces. Power rails and GND (pins 1, 3, 9, 10, 12, 22, 36, 38) should be wider or tied to copper pours. Compare against [§2.1](#21-40-pin-assignment).
4. **Unpowered continuity (DMM, ≤ 3 V test voltage):** pins 9, 12 and 22 should short together (VSS). NC pins 2, 4, 35, 37 and 39 should be open to every other pin. Write down which pins short to 5/11 (VDD) and 34 (TEST).
5. **Diode signature:** DMM diode mode, red on GND, black on each signal pin, then reversed. D0–D15 should give near-identical readings (ESD diodes). Record a 40-row table.
6. **Compare** the KH7 table with the ED078KC1 table. Proceed only if every row matches. One mismatch means stop until you have a datasheet.
7. **Board without panel:** power V7 from a current-limited bench supply. Measure at the connector pads: VPOS +15, VNEG −15, VGH ≈ +22, VGL ≈ −20, VCOM at the sticker value. Scope the power-up and power-down order against the KC2 sequence (VGL must stay below VCOM during decay) [S3].
8. **Extension:** put a 40-pin 0.5 mm FPC extension or breakout between board and panel, so you can probe and flip orientation without re-bending the panel tail. Tape the tail to a rigid backer; never bend it near the glass (R [S23]).
9. **First light:** keep the current limit low (about 500 mA at 5 V in; the limit is E). Use the ED078KC1 display definition and a short clear plus a test pattern. Abort on rail sag, a current spike, or a panel that shows only bands.
10. **CFA (color panels):** show a 1-px vertical-line pattern every 3rd and 6th column at full white. Photograph it under the microscope, then derive the `(x, y) → color` map before writing any color code.

## Sources

| # | Source | Accessed |
|---|---|---|
| S1 | E Ink EC078KH6 page, [zh-TW](https://tw.eink.com/product/detail/EC078KH6) / [en](https://www.eink.com/product/detail/EC078KH6) | 2026-12-12 |
| S2 | E Ink EC078KH7 page, [zh-TW](https://tw.eink.com/product/detail/EC078KH7) | 2026-12-12 |
| S3 | [ED078KC2 (VB3300-GHC) datasheet V3.0](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5342/VB3300-GHC_ED078KC2_V3.0_12-13-21.pdf), hosted by DigiKey | 2026-12-12 |
| S4 | [EPDiy README displays table](https://github.com/vroland/epdiy/blob/42c16127dc5d4bca15e830624f22666ad914575f/README.md) | 2026-12-12 |
| S5 | EPDiy `main` [`src/displays.c`](https://github.com/vroland/epdiy/blob/42c16127dc5d4bca15e830624f22666ad914575f/src/displays.c), [`scripts/`](https://github.com/vroland/epdiy/tree/main/scripts), [getting started (VCOM)](https://github.com/vroland/epdiy/blob/main/doc/source/getting_started.rst) | 2026-12-12 |
| S6 | EPDiy [`s3_color_implementation`](https://github.com/vroland/epdiy/tree/s3_color_implementation) @ 47e31ccd, [compare with main](https://github.com/vroland/epdiy/compare/main...s3_color_implementation) | 2026-12-12 |
| S7 | EPDiy [issue #366](https://github.com/vroland/epdiy/issues/366), [discussion #399](https://github.com/vroland/epdiy/discussions/399) | 2026-12-12 |
| S8 | EPDiy [issue #266](https://github.com/vroland/epdiy/issues/266) (6" Kaleido), [issue #88](https://github.com/vroland/epdiy/issues/88) | 2026-12-12 |
| S9 | EPDiy [issue #226](https://github.com/vroland/epdiy/issues/226) (waveform parsing, NDA, IT8951) | 2026-12-12 |
| S10 | epdiy-hardware V7 [netlist](https://github.com/vroland/epdiy-hardware/blob/d0b08796f42426549c3c7dc4126615230c8961e4/epdiy-v7/epdiy-v7.xml) and [symbol lib](https://github.com/vroland/epdiy-hardware/blob/d0b08796f42426549c3c7dc4126615230c8961e4/epdiy-v7/epdiy.kicad_sym) | 2026-12-12 |
| S11 | [Modos Glider README](https://github.com/Modos-Labs/Glider/blob/ed94ef7fd95a42cfdcdaf5e5da1dcdd709122763/README.md): screen list, adapters, Kaleido generations, waveform extraction | 2026-12-12 |
| S13 | KOReader [issue #6479](https://github.com/koreader/koreader/issues/6479) (Kaleido 1 CFA) | 2026-12-12 |
| S14 | KOReader [kobo/device.lua](https://github.com/koreader/koreader/blob/master/frontend/device/kobo/device.lua) (Aura One natural light on LM3630A) | 2026-12-12 |
| S20 | AliExpress search results ([EC078KH7](https://www.aliexpress.com/w/wholesale-EC078KH7.html), [EC078KH6](https://www.aliexpress.com/w/wholesale-EC078KH6.html), [ED078KC1](https://www.aliexpress.com/w/wholesale-ED078KC1.html), [ED078KC2](https://www.aliexpress.com/w/wholesale-ED078KC2.html), [ED078KH1](https://www.aliexpress.com/w/wholesale-ED078KH1.html), [ED078KH4](https://www.aliexpress.com/w/wholesale-ED078KH4.html), [EC078KH3](https://www.aliexpress.com/w/wholesale-EC078KH3.html), [EC078KH5](https://www.aliexpress.com/w/wholesale-EC078KH5.html)) plus item pages listed in §7 | 2026-12-12 |
| S21 | [E Ink sample shop](https://shopkits.eink.com) | 2026-12-12 |
| S22 | [DigiKey TW ED078KC2](https://www.digikey.tw/en/products/detail/e-ink-corporation/ED078KC2/16583780) | 2026-12-12 |
| S23 | [Waveshare 7.8inch e-Paper (raw)](https://www.waveshare.com/7.8inch-e-Paper.htm) | 2026-12-12 |
| S24 | eBay (search snippets only): [ED078KC1](https://www.ebay.com/itm/286020323353), [EC078KH3](https://www.ebay.ca/itm/286120978930), [EC078KH5](https://www.ebay.co.uk/itm/286012187800), ["EC078KH8"](https://www.ebay.com/b/Display-LCD-Screens-Parts-for-PocketBook/180235/bn_7112957888) | 2026-12-12 |
| S25 | [e-ink-reader.ru, Kobo Aura One screen](https://e-ink-reader.ru/screen_info_en.php?dev_id=202) | 2026-12-12 |
| S26 | [BOOX Tab Mini C spec](https://shop.boox.com/products/tabminic) (via search snippet) | 2026-12-12 |
| S27 | [fread-ink/inkwave](https://github.com/fread-ink/inkwave) | 2026-12-12 |
| S28 | [postmarketOS Kobo EPDC waveform extractor MR](https://gitlab.com/postmarketOS/pmaports/-/merge_requests/3099) (via search) | 2026-12-12 |
| S29 | [Synacktiv: PocketBook firmware reversing](https://synacktiv.com/publications/e-ink-maiden-bring-your-reader-to-the-reverser) (via search) | 2026-12-12 |
| S30 | [open.er-api.com USD rates](https://open.er-api.com/v6/latest/USD) | 2026-12-12 |
| S31 | [MOF eTax: overseas online shopping, NT$2,000 de minimis](https://www.etax.nat.gov.tw/etwmain/tax-info/network-transaction-taxtation-area/consumer/oversea-online-shopping-notice) (via search) | 2026-12-12 |
| S32 | [TVBS: EZ WAY pre-confirmation from 2026-03-01](https://news.tvbs.com.tw/life/3142203) (via search) | 2026-12-12 |
