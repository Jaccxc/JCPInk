# Components & sourcing: first BOM

Status: research. Nothing has been ordered. Prices are as of **2026-12-12** and will drift.

**FX used everywhere:** 1 USD = **33.07 NTD**, 1 CNY = **4.94 NTD**, 1 EUR = **35.70 NTD**. Source: open.er-api.com, updated 2026-12-12 00:02 UTC. AliExpress shows its own TWD prices (about 34.8 NTD/USD); those are copied as shown.

**Price evidence tags.** These map onto the project's confirmed / reported / estimated / unknown labels.

| Tag | Meaning |
|---|---|
| **Q** | Quoted: read from the live page on 2026-12-12 |
| **M** | Manual browser check by the team on 2026-12-12 (reported) |
| **S** | Search snippet or cached page, undated (reported). LCSC/JLCPCB pages render prices with JavaScript, so most LCSC figures are S. Different snapshots of the same part often disagree, so these are given as ranges |
| **E** | Estimated (our model or interpolation) |

**Taiwan import rule assumed:** parcels at or under **NT$2,000 CIF** enter duty- and tax-free. Above that we add **+5 % business tax** (E); duty on PCBs and modules is assumed to be 0 %. The Ministry of Finance has been studying removing the NT$2,000 exemption for parcels from China and Hong Kong (2025 reports). If that happens, add about 5 % to every China-sourced row.

---

## Summary

- **First EPDiy V7 board:** the AliExpress ready-made board (ICBbuy / QSZNTEC) at **NT$1,018** (new-shopper deal, M) is the cheapest by far. After that, for 2 or more identical boards, JLCPCB Economic PCBA works out to about **NT$1,700/board at 2** or **NT$990/board at 5** (E).
- **Self-assembling the EPDiy V7 isn't worth it.** It saves only about NT$450/board at 2 boards and about NT$180/board at 5 (E). That is below the ~NT$500 threshold, so **buy assembled**.
- **Self-assembling the V1 board does pay at 2-board prototype spins**, saving about NT$775/board (E). The reason is that V1 has about 17 JLC *extended* parts at US$3.07 each per order. At 5 boards the saving falls to about NT$310, so buy assembled there. The estimates carry roughly ±NT$300 of error, so re-quote with the real BOM before deciding.
- **Phase-1 bring-up set** (board + ED078KC1 + FPC extender + bench LiPo): **≈ NT$2,834.** The board and panel alone are NT$2,421 (M).
- **V1 board electronics** (LCSC, qty 1–5): about **US$17.5 ≈ NT$580 per board** (E). A finished board, including PCB, stencil, fees and shipping, comes to about NT$1,460 (self-assembled, 2 boards) or NT$1,280 (JLC-assembled, 5 boards) (E).
- **Thin LiPo:** 3.0 mm × 70 × 100 mm 2500 mAh cells sell for about NT$260 (S). Real thin cells weigh about 19–21 g per 1000 mAh. No retail ≤2.5 mm cell at ≥2000 mAh was found, only OEM catalog parts.

---

## Part A — EPDiy V7 (ESP32-S3) dev-kit route

EPDiy V7 is confirmed in our research to drive ED078KC1: it has a 40-pin Hirose FH12-40S-0.5SH connector, 16 data lines, and is listed as "yes, tested" (see `panels.md` and `open-source.md`).

From the netlist in `vroland/epdiy-hardware` `epdiy-v7/` (confirmed):
- The board is 98 × 55 mm, 4 layers, 1.6 mm thick.
- Every SMD part is on the top side, so it qualifies for JLC Economic PCBA.
- Smallest features: 0.4/0.8 mm vias and 0.2 mm tracks.
- 117 parts in 60 BOM lines. Every line has an LCSC number except the pin headers, mounting holes and test pads.

### A1. Every way to get one, ranked by landed order total to Taiwan

Per-board figures include shipping and the assumed tax.

| # | Route | Type | Qty | Price | Shipping to TW | Landed order total | Per board | Evidence | Availability / notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [AliExpress, ICBbuy Shop Store (brand QSZNTEC)](https://www.aliexpress.com/item/1005013650579837.html) "EPDiy V7 Board … ESP32-S3 E-Paper Controller" | Buy ready-made | 1 | NT$1,017.67 (new-shopper deal, max 1); regular NT$2,741.09 | Free | **NT$1,018** | **NT$1,018** | M | 7 sold, no reviews. Before paying, check the photos for a populated FH12 40-pin connector, an N16R8 module and the TPS65185. Under NT$2,000, so no tax |
| 2 | JLCPCB bare PCB + LCSC parts kit + stencil, **self-assembled** | Bare PCB + self-assembly | 2 | See A2 | ≈ US$27 for two parcels (E) | ≈ NT$2,497 | ≈ NT$1,249 | E | Needs a hot plate or hot air for the QFN-48 PMIC (0.4 mm pitch, exposed pad) |
| 3 | [Tindie, Fasani "epdiy V7 8/16 bit"](https://www.tindie.com/products/fasani/epdiy-v7-816-bit-parallel-epaper-controller/) | Buy ready-made | 1 | US$59 (NT$1,951); US$52 each for 2+ | Not shown for TW; US$15–25 from Spain (E) | ≈ NT$2,570–2,920 incl. 5 % tax (E) | same | Q price / E ship | **Sold out since 2026-11-15**; the next batch of 50 was due early Dec 2026. Board by the EPDiy co-maintainer |
| 4 | AliExpress #1 at regular price | Buy ready-made | 1 | NT$2,741.09 | Free | ≈ NT$2,878 incl. 5 % tax (E) | same | M | — |
| 5 | **JLCPCB Economic PCBA**, 2 assembled out of 5 PCBs | Fully assembled PCBA | 2 | See A2 | ≈ US$15 (E) | ≈ NT$3,404 | ≈ NT$1,702 | E | Same BOM as upstream. Leave the 33-pin and 34-pin panel connectors unplaced (see A2) |
| 6 | Self-assembled ×5 | Bare PCB + self-assembly | 5 | See A2 | ≈ US$27 (E) | ≈ NT$4,027 | ≈ NT$805 | E | — |
| 7 | Tindie Fasani ×2 | Buy ready-made | 2 | US$104 | US$20 (E) | ≈ NT$4,306 (E) | ≈ NT$2,153 | Q/E | Sold out |
| 8 | **JLCPCB Economic PCBA**, 5 assembled | Fully assembled PCBA | 5 | See A2 | ≈ US$15 (E) | ≈ NT$4,942 | ≈ NT$988 | E | Cheapest assembled option per board if you want 5 |
| — | [PCBWay shared project "epdiy v7"](https://www.pcbway.com/project/shareproject/epdiy_v7_E_Paper_driver_board_90c56cd0.html) | Bare PCB (PCBA by quote) | — | Not checked | — | — | — | U | Alternative fab |
| — | Lectronz, Elecrow, Taobao / Xianyu | — | — | **No EPDiy V7 listing found** (web search, 2026-12-12) | — | — | — | U | Taobao search is blocked to automated tools. A manual check is still worth doing |

### A2. How the JLCPCB numbers were built (estimated, rerun the instant quote)

**JLC fees** (Q, [JLC PCBA price page](https://jlcpcb.com/help/article/pcb-assembly-price), 2026-12-12). Economic PCBA:

| Fee | US$ |
|---|---|
| Setup | 8.18 |
| Stencil | 1.53 |
| Extended-part feeder loading, per unique part per order | 3.07 |
| SMT, per joint | 0.0016 |
| Hand-solder labour, per order | 3.58 |

- Economic PCBA is single-sided only and covers 2–50 boards.
- Monthly SMT coupons (US$9 / 9 / 6) may cut the setup fee. They are not counted below.

**Assumptions (all E):**

| Input | Value | Basis |
|---|---|---|
| 4-layer 98 × 55 mm PCB, 5 pcs | US$10 | JLC's quote is JavaScript-only, and FR4 prices rose in Jun/Aug 2026 |
| Extended parts | 11 unique: ESP32-S3 module, PMIC, PCA9535, CH340C, RT9080, USBLC6-2P6, FH12-40S, USB-C, 2 inductors, NTC. Comes to US$33.77 | Leave the Omron XF2M-3315 (33-pin) and the 34-pin connector unplaced; ED078KC1 doesn't need them. That avoids 2 more fees |
| Parts per board | ≈ US$14 | ESP32 module 5.5, PMIC 4.5, the rest about 4 |
| Joints | ≈ 480 per board | — |
| JLC → TW shipping | US$15 | — |
| LCSC → TW shipping | US$12 | — |
| JLC stencil bought separately | US$7.5 | — |

**PMIC part number trap.** The upstream BOM uses LCSC **C139292**, which LCSC lists as **TPS65185RSLR**, not -1851. EPDiy says that part is fine for panels ≤9", so it works for ED078KC1. To get the 1851 variant, use C702311. The upstream `part_alternatives.md` has these two numbers swapped.

| Route | Qty | Order (US$) | + tax | NT$ total | NT$ / board |
|---|---|---|---|---|---|
| JLC Economic PCBA | 2 | 10 + 8.18 + 1.53 + 33.77 + 1.54 + 28 + 15 = 98.0 | +5 % | 3,404 | **1,702** |
| JLC Economic PCBA | 5 | 10 + 8.18 + 1.53 + 33.77 + 3.85 + 70 + 15 = 142.3 | +5 % | 4,942 | **988** |
| Self-assembly | 2 | JLC (PCB + stencil + ship) 32.5, plus LCSC (28 + 3 MOQ + 12 ship) 43. Both parcels under NT$2,000 | 0 | 2,497 | **1,249** |
| Self-assembly | 5 | JLC 32.5, plus LCSC (70 + 3 + 12) 85 | +5 % on LCSC | 4,027 | **805** |

### A3. Decision: buy assembled

- **First board:** AliExpress #1 at NT$1,018 beats every alternative. Self-assembly costs NT$805–1,249 per board, so it can't save the ~NT$500 per board the threshold requires.
- **Second and later boards:** at equal quantity, self-assembly saves **≈ NT$453/board at 2** and **≈ NT$183/board at 5**. Both are under the threshold, and the board has a QFN-48 high-voltage PMIC whose failure could damage a panel. Use **JLC Economic PCBA**, or Tindie when it's in stock.

### A4. 40-pin 0.5 mm FPC extension for safe bring-up

This is useful because it lets the panel lie flat away from the board and moves the strain off the panel's own tail.

| Item | Price | Evidence | Notes |
|---|---|---|---|
| [AliExpress 33019478636](https://www.aliexpress.com/item/33019478636.html) "2 Sets 0.5mm Pitch FPC Cable Extension Board Adapter … FFC Cable Same Side" | from NT$148.80 (338 sold) | S, AE search data | Includes the cable. The 40-pin variant may cost more than the "from" price |
| [AliExpress 1005001848723233](https://www.aliexpress.com/item/1005001848723233.html) 1 pc extension board 0.5 mm, 6–50 P, plus [10 pcs 0.5 mm FFC](https://www.aliexpress.com/item/1005005874943950.html) | from NT$37.89 + from NT$67.47 | S | 1K+ sold. Buy **40 P, type A (same-side contacts)**, 0.3 mm thick, 10–15 cm |
| [Adafruit 4523](https://www.adafruit.com/product/4523) 40-pin 0.5 mm FFC/FPC extender | US$0.95 (NT$31) | Q | Stocked by DigiKey TW (1528-4523-ND). Adafruit: "pin 1 of one cable is connected to pin 40 of the other", so use a type A cable |
| Waveshare 7.8" kit adapter + "40-pin FFC, same-side contact" | Only sold in the US$146.99 kit | Q | Shows that the same-side FFC extension path is used on this panel class |

**Rule before power-up:** use a multimeter to confirm that panel pin 1 reaches V7 pin 1 and that the VCOM / VPOS / VNEG / VGH pins land correctly. An extension that mirrors the pins puts ±15 V / +22 V on the wrong pins.

### A5. Other ready-made boards

| Board | MCU / panel | Price | Drives ED078KC1? | Use for JCPInk |
|---|---|---|---|---|
| Fasani "epdiy V7 8bit Kindle 6"" (Tindie) | ESP32-S3, 34-pin 8-bit | US$67.90 (Q) | **No**: wrong connector, 8-bit | — |
| [LilyGo T5 4.7" S3 / E-Paper Basic / S3 Pro](https://lilygo.cc/products/t5-e-paper-s3-pro) | ESP32-S3 16 MB / 8 MB, ED047TC1 960×540 | Basic ≈ US$34 (S); S3 Pro US$76.58, sold out (S) | **No**: panel-specific 8-bit connector | Firmware work: EPDiy has a `lilygo_s3` board file, and CrossPoint has a T5S3 driver |
| [M5Stack M5PaperS3](https://docs.m5stack.com/en/core/papers3) | ESP32-S3R8, 4.7" 960×540, GT911 touch, IMU | US$59 (S); The Pi Hut £56.70 | **No** | Firmware, touch and IMU experiments on EPDiy ≥2.0 |
| M5Stack PaperDIY kit | ESP32-S3, ED047TC1 | not checked | **No** | Same role as M5PaperS3 |
| [Soldered Inkplate 6](https://soldered.com/products/inkplate-6-6-e-paper-board) / [Inkplate 10](https://soldered.com/products/inkplate-10) | ESP32 (not S3), own 6" / 9.7" panels | €109.95 / €189.95 (S); Crowd Supply US$109 / US$169 + US$18 | **No**: integrated panel, 8-bit | Reference design only |
| [Waveshare 7.8" e-Paper HAT](https://www.waveshare.com/7.8inch-e-paper-hat.htm) (IT8951 + 7.8" 1872×1404 panel + adapter + FFC) | IT8951 controller, USB/SPI/I80 | US$146.99 (Q), **out of stock** | **Yes, but through IT8951**, not EPDiy | Known-good "golden" panel tester. Too costly as the main route |
| Fasani "Cinread IT8951 HAT for parallel epapers" (Tindie) | IT8951 | not checked | Unknown | — |

---

## Part B — V1 custom board candidates

Prices are in USD at distributor price breaks. NT$ = USD × 33.07. The first row in each block is the recommended pick (**bold**). "Ext" means JLC extended part (US$3.07 fee per order when JLC assembles it).
- LCSC, Mouser TW and DigiKey TW all ship to Taiwan. DigiKey TW quotes in NT$.
- No Ruten or Shopee stock was found for the EPD PMICs.
- DigiKey (DK) figures are Q from the DigiKey US search page, cut tape. LCSC figures are S.

| Function | MPN | Key spec | Price q1 / q10 (USD) | Source | Notes |
|---|---|---|---|---|---|
| MCU module | **ESP32-S3-WROOM-1-N16R8** | 16 MB flash, 8 MB octal PSRAM, 18 × 25.5 × 3.1 mm | 5.22–6.38 / ~5.04 @30 (S); DK 6.76 (Q); DigiKey TW NT$243 / NT$210.50 @10 (S) | [LCSC C2913202](https://www.lcsc.com/product-detail/C2913202.html) | Ext. Used by EPDiy V7. 8 MB is enough: one 4 bpp 1872×1404 frame is 1.31 MB. Strap: GPIO45 (VDD_SPI select) is used by V7 and must be low at reset |
| MCU module | ESP32-S3-WROOM-1-N16R16VA | 16 MB flash, 16 MB octal PSRAM at **1.8 V** (eFuse-fixed) | n/f; ≈ 6–8 (E) | Espressif datasheet; only the -1U (u.FL) version was seen at JLC (C50033030) | 1.8 V only affects GPIO 26–37, which EPDiy V7 doesn't use, so it should be compatible (E, not tested). No gain for this design |
| MCU bare chip | ESP32-S3R8 + W25Q128JVSIQ + 40 MHz crystal | QFN-56 7×7 with 8 MB PSRAM in the package, plus a SOIC-8 flash | S3R8 3.32–4.23 / 2.91–3.66 (S), DK 2.51 (Q); flash 0.57–2.58 (S); crystal ~0.08 (S) | [C2913194](https://www.lcsc.com/product-detail/C2913194.html), [C97521](https://www.lcsc.com/product-detail/C97521.html), [C9010](https://www.lcsc.com/product-detail/C9010.html) | About the same total as the module (≈ 5–7 incl. antenna match, E). Thinner (~0.9 mm), but you lose the module's RF certification and take on RF layout risk. Not for V1 |
| MCU (rejected) | ESP32-S3-MINI-1-N4R2 | 2 MB quad PSRAM | 4.94–5.20 (S) | [C3013941](https://www.lcsc.com/product-detail/C3013941.html) | Too little PSRAM for 1872×1404 front, back and diff buffers |
| EPD PMIC | **TPS651851RSLR** | VPOS/VNEG ±15 V up to 200 mA, VGH +22 V, VEE −20 V, VCOM 0…−5.11 V. Sleep 3.5 µA / standby 130 µA. VQFN-48 6×6 | 2.79 (S); DK 4.28 / 3.243 (Q) | [LCSC C702311](https://www.lcsc.com/product-detail/C702311.html) | The only PMIC family EPDiy firmware drives (`tps65185.c`). In device standby use sleep, or gate VIN |
| EPD PMIC | TPS65185RSLR | Same rails, 120 mA LDOs | 3.83–5.48 (S), stock ~198; DK 4.69 / 3.566 (Q) | [LCSC C139292](https://www.lcsc.com/product-detail/C139292.html) | EPDiy: OK for panels ≤9". This is the part upstream's BOM number actually buys |
| EPD PMIC | TPS65185RGZR | VQFN-48 7×7 | DK 5.87 / 4.493 (Q) | [C139291](https://www.lcsc.com/product-detail/C139291.html) | Bigger and pricier |
| EPD PMIC (alt) | Fitipower FP9931 | Boost ±, VGH/VGL pumps, VCOM 0…−5 V, TQFN-40 5×5 | ~1.85 (S) | [C6172030](https://www.lcsc.com/product-detail/C6172030.html) | **No EPDiy driver**; you would write one |
| EPD PMIC (alt) | Silergy SY7636A | EPD PMIC with VCOM (used in reMarkable 2 / Kobo) | n/f | — | Datasheet is NDA-only, no distributor stock |
| Charger / power path | **BQ25185DLHR** | Standalone 1 A linear, power path, **4 µA battery-only**, WSON-10 2×2 | 1.71–1.83 (S); DK 2.58 (Q) | [LCSC C19725033](https://www.lcsc.com/product-detail/C19725033.html) | Best fit for standby |
| Charger / power path | BQ25180YBGR | I²C 1 A linear, power path, 3 µA, ship mode, DSBGA-8 | 2.20 (S) | [C3682423](https://www.lcsc.com/product-detail/C3682423.html) | Software-set current; WCSP needs PCBA |
| Charger / power path | BQ24074RGTR | 1.5 A, DPPM, QFN-16 3×3, ~6.5 µA sleep (E) | 1.30–1.59 (S); DK 2.43 (Q) | [C54313](https://www.lcsc.com/product-detail/C54313.html) | Proven in Adafruit designs. element14 TW stocks it |
| Charger / power path | BQ25619RTWR | I²C switching 1.5 A, NVDC, 9.5 µA battery leakage | 1.55 (S); DK 4.05 / 3.057 (Q) | [C2864534](https://www.lcsc.com/product-detail/C2864534.html) | Overkill |
| Charger (baseline) | TP4056 + AO3401A + Schottky | 1 A linear, crude load sharing | ~0.10 set (E) | [C16581](https://www.lcsc.com/product-detail/C16581.html) | What EPDiy V7 uses. IP5306 is a power-bank SoC (wrong topology) and IP2312 has no power path, so both are rejected |
| Fuel gauge | **MAX17048G+T10** | ModelGauge, 23 µA active / **3 µA hibernate**, no sense resistor, TDFN-8 2×2 | 1.19–2.46 (S); DK 4.61 / 3.499 (Q) | [LCSC C2682616](https://www.lcsc.com/product-detail/C2682616.html) | Ext. Many drivers exist |
| Fuel gauge | BQ27441DRZR-G1A | Coulomb counter with 10 mΩ shunt, SON-12 | ~1.40 (S); element14 TW NT$85.44 (S) | [C473397](https://www.lcsc.com/product-detail/C473397.html) | More accurate, more parts. LC709203F is **obsolete** |
| 3V3 regulator | **RT9080-33GJ5** | 600 mA LDO, ~2 µA Iq (E), TSOT-23-5 | 0.10–0.12 (S) | [LCSC C841192](https://www.lcsc.com/product-detail/C841192.html) | What EPDiy V7 uses. Drops out below about 3.5 V cell voltage under Wi-Fi peaks |
| 3V3 regulator | TPS63802DLAR | 2 A buck-boost, ~11 µA (E) | 1.00 (S); DK 3.40 / 2.549 (Q) | [C2845237](https://www.lcsc.com/product-detail/C2845237.html) | Uses the full battery range |
| 3V3 regulator | TPS62840DLCR | 750 mA buck, **60 nA Iq** | 1.11 / 0.94 (S) | [C2071859](https://www.lcsc.com/product-detail/C2071859.html) | Lowest Iq, thin margin for ~500 mA peaks, low LCSC stock |
| Front-light driver ×2 | **RY3730** | SOT-23-6 PWM boost LED driver; 22 µH inductor plus sense resistor | 0.08–0.18 (S) | [LCSC C370887](https://www.lcsc.com/product-detail/C370887.html) + 22 µH [C68434](https://www.lcsc.com/product-detail/C68434.html) | Proven on Fasani's v7-kaleido warm/cold board. Needed when LEDs are in series strings |
| Front-light driver ×2 | TPS61169DCKR / TPS61160DRVR | SC-70-5 / SON-6 boost, PWM dimming | 0.16–0.33 / 0.41 (S) | [C71045](https://www.lcsc.com/product-detail/C71045.html) / [C165143](https://www.lcsc.com/product-detail/C165143.html) | TI second source |
| Front-light switch ×2 | AO3400A + series resistor | Low-side PWM | ~0.02 (E) | [C20917](https://www.lcsc.com/product-detail/C20917.html) | Only if each LED string's Vf is below the lowest battery voltage (parallel LEDs) |
| IMU | **LIS2DW12TR** | See IMU table | 0.45–0.91 (S); DK 1.79 / 1.506 (Q), **DK stock 0** | [LCSC C189624](https://www.lcsc.com/product-detail/C189624.html) | Watch stock. LIS2DH12 is the drop-in fallback |
| IMU | LIS2DH12TR / LIS3DHTR | — | 0.46–0.92 / 0.56–1.20 (S) | [C110926](https://www.lcsc.com/product-detail/C110926.html) / [C15134](https://www.lcsc.com/product-detail/C15134.html) | Ext |
| IMU (6-axis) | BMI270 / ICM-42670-P | — | 1.69–1.82 (S) / DK 3.34 (Q) | [C2836813](https://www.lcsc.com/product-detail/C2836813.html) / [C3288646](https://www.lcsc.com/product-detail/C3288646.html) | Only if gyro gestures prove necessary |
| microSD | **Molex 104031-0811** | Push-pull (not push-push), **1.42 mm** high | 0.64 / 0.51 (S); DK 2.21 / 1.878 (Q) | [LCSC C585350](https://www.lcsc.com/product-detail/C585350.html) | The only socket found under 1.5 mm |
| microSD | Hirose DM3AT-SF-PEJM5 / Hroparts TF-01A | Push-push 1.68 mm / 1.85 mm | DK 3.55 (Q) / 0.145–0.174 (S) | [C114218](https://www.lcsc.com/product-detail/C114218.html) / [C91145](https://www.lcsc.com/product-detail/C91145.html) | TF-01A is the cheap push-push option |
| Panel FPC 40 P 0.5 mm | **Hirose FH34SRJ-40S-0.5SH(50)** | **1.0 mm** high, back-flip, top and bottom contact | 0.433 / 0.346 (S); DK 2.00 / 1.701 (Q) | [LCSC C506798](https://www.lcsc.com/product-detail/C506798.html) | Different footprint from FH12. Check the pin-1 orientation against the ED078KC1 tail |
| Panel FPC 40 P 0.5 mm | Hirose FH12-40S-0.5SH(55) | 2.0 mm, bottom contact | 0.665 (S); DK 3.55 / 3.019 (Q) | [C202114](https://www.lcsc.com/product-detail/C202114.html) | What EPDiy V7 uses, a known-good pinout |
| Panel FPC 40 P 0.5 mm | Yuandi FPC-0.5FX-40PH20 / HCTL HC-FPC-05-10-40RLTAG | ~2.0 mm (E) | 0.17 / 0.12 (S) | [C19077734](https://www.lcsc.com/product-detail/C19077734.html) / [C5213744](https://www.lcsc.com/product-detail/C5213744.html) | Cheap; contact side not confirmed |
| Front-light FPC 6 P | Hirose FH34SRJ-6S-0.5SH(99) | 1.0 mm | ~0.3 (E) | [C224194](https://www.lcsc.com/product-detail/C224194.html) | Used on the v7-kaleido board |
| Keys (side-push) | **Panasonic EVQ-P7 series** (e.g. EVQ-P7C01P) | 3.5 × 2.9 × **1.35 mm**, 220 gf | DK 0.30 / 0.26 (Q) | DigiKey | Thinnest found |
| Keys (side-push) | ALPS SKRTLAE010 / XKB TS-1186E-B-A | 163 gf / 3.55 mm high | DK 0.34 / 0.291 (Q) / 0.12 (S) | DigiKey / [C561513](https://www.lcsc.com/product-detail/C561513.html) | ALPS EOL status conflicts between sources. XKB is cheap at LCSC |
| USB-C (USB 2.0, 16 P) | **HCTL HC-TYPE-C-16P-CB1.0** | Mid-mount ("sinking") for a 1.0 mm PCB, ~1.5–1.8 mm above board (E) | 0.467 / 0.25 (S) | [LCSC C2894901](https://www.lcsc.com/product-detail/C2894901.html) | Confirm the drawing |
| USB-C | HRO TYPE-C-31-M-12 / GCT USB4105-GF-A | Top-mount, ~3.2 mm (E) | 0.175 (S) / DK 0.80 (Q) | [C165948](https://www.lcsc.com/product-detail/C165948.html) | What EPDiy V7 uses. Avoid USB4125: it's power-only, so no native USB |
| ESD | **USBLC6-2SC6** | D+/D−/VBUS, SOT-23-6 | 0.10–0.13 (S) | [LCSC C7519](https://www.lcsc.com/product-detail/C7519.html) | Or TPD2E2U06 ([C1855726](https://www.lcsc.com/product-detail/C1855726.html), 0.105 S). Keys only need TVS if metal parts are exposed |
| Load switch (EPD/SD) ×2 | **SY6280AAC** | SOT-23-5, current-limited | 0.087 (S), 274k stock | [LCSC C55136](https://www.lcsc.com/product-detail/C55136.html) | TPS22916 (C2655476) has ultra-low leakage, but LCSC stock is 35 |
| Battery protection (optional) | DW01A + FS8205A | — | 0.041 + ~0.04 (S/E) | [C351410](https://www.lcsc.com/product-detail/C351410.html) | Skip if the cell has its own PCM |

**IMU comparison** (datasheets; E where marked). Requirement: tap / double-tap and wake at the lowest possible idle current.

| Part | Low-power active @ ODR | Wake-up / motion mode | Power-down | Tap / double-tap | Wake-on-motion | 6D orientation | Package |
|---|---|---|---|---|---|---|---|
| [LIS2DW12](https://www.st.com/resource/en/datasheet/lis2dw12.pdf) | ~1 µA @12.5 Hz, 3 µA @50 Hz (~2 µA @25 Hz, E) | 0.38 µA @1.6 Hz | **50 nA** | yes / yes | yes (+ activity/inactivity) | yes | LGA-12 2×2 |
| [LIS2DH12](https://www.st.com/resource/en/datasheet/lis2dh12.pdf) | 4 µA @25 Hz, 6 µA @50 Hz | 2 µA @1 Hz | ~0.5 µA (E) | click / double-click | yes | yes | LGA-12 2×2×1 |
| [LIS3DH](https://www.st.com/resource/en/datasheet/lis3dh.pdf) | ~4 µA @25 Hz, 6 µA @50 Hz | 2 µA @1 Hz | ~0.5 µA (E) | click / double-click | yes | yes | LGA-16 3×3×1 |
| [BMA400](https://cdn.sparkfun.com/assets/e/9/e/6/0/BMA400-Datasheet.pdf) | 0.8 µA (LP, 25 Hz) | auto-wake ~0.8 µA | 0.16 µA | yes / yes | yes | yes | LGA-12 2×2; LCSC flags it "not recommended for new designs" |
| [BMI270](https://cdn.sparkfun.com/assets/5/c/0/0/d/bst-bmi270-ds000.pdf) | accel LP not found; users report 10–15 µA with features on | n/f | n/f | depends on config file | any/no-motion | not in base set | LGA-14 2.5×3 |
| [ICM-42670-P](https://invensense.tdk.com/products/6-axis/icm-42670-p/) | 4.4 µA @1.56 Hz | WoM (current n/f) | 3.5 µA sleep | not in APEX list (unverified) | yes | tilt only | LGA-14 2.5×3 |

**Pick: LIS2DW12.** It has the lowest currents, all three wake features in hardware, and 2 × 2 mm. LIS2DH12 is a pin-compatible fallback. A 6-axis part only makes sense if gesture tests (requirements gate 4) show the accelerometer alone isn't enough.

**Standby budget with these picks** (E, sum of datasheet typicals):

| Block | Current |
|---|---|
| ESP32-S3 deep sleep | ~8 µA |
| RT9080 | ~2 µA |
| BQ25185 | 4 µA |
| MAX17048 hibernate | 3 µA |
| TPS65185 sleep | 3.5 µA |
| LIS2DW12 | ~1 µA |
| **Total** | **≈ 20–30 µA** |

That is inside the 100–200 µA KPI, provided the SD and EPD rails are switched off. It still has to be measured.

---

## Part C — thin single-cell LiPo

Panel footprint is 127.6 × 173.8 mm. A cell behind the panel must fit within about 120 × 165 mm, leaving room for the PCB and FPC. A grip cell is long and narrow.

**Mass estimate:** measured thin pouches run 180–210 Wh/kg, so mass ≈ 19–21 g per 1000 mAh (E).

**⚠** marks a listing that claims more than about 500 Wh/L; its capacity is probably inflated, and the realistic figure is given.

| Class | Size code | T × W × L (mm) | Claimed mAh (Wh) | Mass | PCM | Leads | Price | Ship to TW | Seller | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| ≤ 3.0 mm | 3070100 | 3.0 × 70 × 100 | 2500 (9.25), plausible | 44–51 g (E) | not stated | not stated | NT$258.74 | not shown | [AE 1005012307776809](https://www.aliexpress.com/item/1005012307776809.html) | S (AE search data) |
| ≤ 3.0 mm | 305080 | 3.0 × 50 × 80 | 1500 (5.55) | 26–31 g (E) | n/s | n/s | US$6.47 ≈ NT$214 | n/s | [AE 32863795323](https://www.aliexpress.com/item/32863795323.html) | S |
| ≤ 3.0 mm | 305080 ⚠ | 3.0 × 50 × 80 | "2000", realistic ~1450 | 26–31 g (E) | n/s | n/s | NT$298; 2-pack NT$460 | n/s | [AE 1005013191598427](https://www.aliexpress.com/item/1005013191598427.html) | S |
| ≤ 3.0 mm | 305585 | 3.0 × 55 × 85 | 1280 (4.74) | 23–26 g (E) | n/s | n/s | NT$247 | n/s | [AE 1005008466448816](https://www.aliexpress.com/item/1005008466448816.html) | S |
| ≤ 3.0 mm | Kindle PW4 spare (MC-266767 / 58-000246) | ~2.6 × 66.6 × 69.9 | 1500 @3.8 V HV (5.7) | 27–32 g (E) | yes (OEM pack) | proprietary FPC | NT$294 (Ruten) / NT$450 (Shopee) | domestic | [Ruten](https://www.ruten.com.tw/item/22638688221480/), [Shopee](https://shopee.tw/product/1143127922/29071934504) | S. 4.35 V cell: about −10 % capacity on a 4.2 V charger |
| ≤ 3.0 mm | 306080 ⚠ | 3.0 × 60 × 80 | "2500", realistic ~1750 | 31–37 g (E) | unknown | 3-wire variant exists | NT$292 / NT$422 | domestic (may be drop-shipped) | [Ruten 品匯好物](https://www.ruten.com.tw/item/22650352016349/) | S |
| ≤ 2.5 mm (OEM) | LiPol LP2558112 / LP2275113 / LP255875 | 2.5 × 58 × 112 / 2.2 × 75 × 113 / 2.5 × 58 × 75 | 2400 / 2180 / 1500 | 42–49 / 38–45 / 26–31 g (E) | PCM, NTC, leads offered | wires / Molex | quote only (MOQ likely) | — | [lipobattery.us](https://www.lipobattery.us/ultrathin-li-poly-battery/) | maker catalog |
| 3–4 mm | 357090 | 3.5 × 70 × 90 | 3000 (11.1), slightly optimistic | 53–62 g (E) | **yes** | 2 wires; plug +NT$20 | **NT$190** (NT$170 each @5) | free, domestic | [Yahoo 軒林數位](https://tw.bid.yahoo.com/item/100188405566) | Q |
| 3–4 mm | 3358133 | 3.3 × 58 × 133 | 3000 (11.1) | 53–62 g (E) | yes | n/s | NT$279 | free, domestic | [Yahoo BUY360](https://tw.bid.yahoo.com/item/100346017589) | Q (3 left) |
| 3–4 mm | 35100100 | 3.5 × 100 × 100 | 4000 (14.8) | **74.5 g listed** | yes | n/s | NT$279 | free, domestic | [Yahoo BUY360](https://tw.bid.yahoo.com/item/100345435246) | Q |
| 3–4 mm | 3283150 | 3.2 × 83 × 150 | 4600 (17.0) | **85 g listed** | not stated | n/s | NT$237 | free, domestic | [Yahoo BUY360](https://tw.bid.yahoo.com/item/100323777341) | Q. Over the mass budget |
| 3–4 mm | 4060100 | 4.0 × 60 × 100 | 3000 (11.1) | 53–62 g (E) | n/s | n/s | US$6.19 ≈ NT$205 | n/s | [AE 32839676274](https://www.aliexpress.com/item/32839676274.html) | S |
| Grip | 603090 ⚠ | 6.0 × 30 × 90 | "2500", realistic ~2000 | 35–41 g (E) | **yes** | n/s | NT$151 | n/s | [AE 32626742383](https://www.aliexpress.com/item/32626742383.html) | S |
| Grip | 4025130 / 4025100 | 4 × 25 × 130 / 4 × 25 × 100 | 1500 / 1000 | 26–31 / 18–21 g (E) | 4025100: yes | 2 wires | NT$427–658 / NT$137 | domestic | [Shopee 臺島嚴選](https://shopee.tw/product/1830911294/52467628541), [Shopee 思思嚴選](https://shopee.tw/product/25989000/47622710925) | S |
| Grip (OEM) | DNK 5830118 / LiPol LP293996 | 5.8 × 30 × 118 / 2.9 × 39 × 96 | 2500 / 1715 | 44–51 / 30–35 g (E) | DNK: "mostly" | JST PH/XH or wires | quote only | — | [DNK](https://www.dnkpower.com/products/3-7v-lipo-battery-2500mah/) | maker catalog |
| Bench | icshop 3.7 V LiPo with protection, JST-PH 2.0 | 5 ± 2 × 50 × 70 | 2000 | ~40 g (E) | **yes**: 4.20 V / 2.7 V / ~3 A | **JST-PH 2.0** | **NT$199** (1000 mAh NT$99) | domestic, free over NT$1,000 | [icshop](https://www.icshop.com.tw/products/368090500106) | Q, in stock |

**How capacity trades against mass and thickness** at a ~70 × 100 mm footprint (E): each extra 500 mAh adds about 1.85 Wh, 9–10 g and 0.6 mm.

| Capacity | Energy | Mass | Thickness |
|---|---|---|---|
| 1500 mAh | 5.6 Wh | 27–31 g | 2.0–3.0 mm |
| 2000 mAh | 7.4 Wh | 35–41 g | 2.5–3.0 mm |
| 2500 mAh | 9.25 Wh | 44–51 g | ~3.0 mm |

**Recommendation for V1:**
- Design a **3.0 mm cell into a 3.3–3.5 mm cavity** (about 10 % swell allowance), with a footprint up to 80 × 120 mm.
- Sample three cells: 3070100 2500 mAh, 305080 (really ~1500 mAh), and the Kindle PW4 spare.
- Weigh each one and run a 0.2C capacity test. A good check is real Wh ≈ grams × 0.19.

**Cautions:**
- Put the PCM strip (often 3–4 mm thick, 4–6 mm long) beside the panel, never under it.
- Put a 0.2–0.3 mm plate between the cell and the e-paper glass.
- Never fit an unprotected unbranded cell inside a sealed thin case.

**Shipping cells to Taiwan:**
- Chunghwa Post bans lithium cells.
- Many Taobao consolidators refuse loose cells; some special-cargo lines take them, mostly by sea.
- AliExpress shows battery listings to Taiwan, but whether they actually ship there and at what cost is unverified.
- **Prefer domestic Taiwanese sellers.**

---

## Prototype phase 1 shopping list

This is the cheapest complete set to bring up ED078KC1 on EPDiy V7.

**Assumed already owned:** USB-C cable, multimeter, PC.

Each line comes from a different seller, so every parcel stays under NT$2,000 and no import tax applies.

| # | Item | Source | NT$ | Evidence |
|---|---|---|---|---|
| 1 | EPDiy V7 board, ESP32-S3 | [AE ICBbuy / QSZNTEC 1005013650579837](https://www.aliexpress.com/item/1005013650579837.html), new-shopper deal, free shipping | 1,018 | M |
| 2 | ED078KC1 7.8" B/W panel, bare | AliExpress, free shipping. Same-day manual check NT$1,403–1,419; quoted listing [1005011751696198](https://www.aliexpress.com/item/1005011751696198.html) NT$1,451 (see `panels.md`) | 1,403 | M |
| 3 | 40 P 0.5 mm FPC extension board + same-side (type A) FFC | [AE 33019478636](https://www.aliexpress.com/item/33019478636.html), 2 sets | 149 | S / E (40 P variant price) |
| 4 | Bench LiPo 2000 mAh with PCM, JST-PH 2.0 | [icshop](https://www.icshop.com.tw/products/368090500106) | 199 | Q |
| 5 | Domestic shipping for #4 | icshop (below the NT$1,000 free-shipping threshold) | 65 | E |
| | **Total** | | **≈ 2,834** | Core (#1 + #2) = **NT$2,421** |

**Notes:**
- **Battery header:** V7's battery input (J5) is a 2-pin 2.54 mm header, not JST-PH. Use a PH2.0-to-Dupont lead and **check polarity**. First light can run from USB alone, so item 4 is only needed for current and runtime measurements.
- **No microSD:** V7 has no microSD socket. For CrossPoint-style firmware work, add an SPI microSD breakout on the extension header (≈ NT$30–50, E), or use flash/LittleFS.
- **If the new-shopper deal isn't available,** replace #1 with either:
  - AE at regular price, ≈ NT$2,878 incl. tax → total ≈ NT$4,694.
  - A **JLC Economic PCBA ×2** order, ≈ NT$3,404 for two boards → total ≈ NT$5,220.
- **Optional firmware platform while waiting** (can't drive ED078KC1): M5PaperS3 (US$59) or LilyGo T5 S3.

---

## V1 custom board BOM estimate

**Scope:** single board, 4 layers, 0.8 mm. Contents:
- ESP32-S3 module
- TPS651851 PMIC
- BQ25185 charger
- MAX17048 fuel gauge
- RT9080 3V3
- 2-channel warm/cold front-light drivers
- LIS2DW12 IMU
- microSD
- 40 P panel FPC and 6 P front-light FPC
- 4 side keys
- mid-mount USB-C, ESD
- 2 load switches

**Not included:** capacitive touch, panel, battery, enclosure.

| Block | Part | Qty | US$ ea | NT$ / board | JLC class |
|---|---|---|---|---|---|
| MCU | ESP32-S3-WROOM-1-N16R8 | 1 | 5.30 | 175 | Ext |
| EPD PMIC | TPS651851RSLR | 1 | 2.79 | 92 | Ext |
| PMIC support | 2 inductors, ~7 Schottky (B5819W, Basic), 50 V caps | set | 1.00 | 33 | 2 Ext |
| Charger | BQ25185DLHR | 1 | 1.80 | 60 | Ext |
| Fuel gauge | MAX17048G+T10 | 1 | 1.50 | 50 | Ext |
| 3V3 | RT9080-33GJ5 | 1 | 0.12 | 4 | Ext |
| Front light | 2× RY3730 + 2× 22 µH + sense resistors | set | 0.50 | 17 | 2 Ext |
| IMU | LIS2DW12TR | 1 | 0.90 | 30 | Ext |
| microSD | Molex 104031-0811 | 1 | 0.64 | 21 | Ext |
| Panel FPC | FH34SRJ-40S-0.5SH(50) | 1 | 0.43 | 14 | Ext |
| Front-light FPC | FH34SRJ-6S-0.5SH(99) | 1 | 0.30 | 10 | Ext |
| Keys | XKB TS-1186E side-push (or EVQ-P7 at 0.30) | 4 | 0.12 | 16 | Ext |
| USB-C | HCTL HC-TYPE-C-16P-CB1.0 | 1 | 0.47 | 16 | Ext |
| ESD | USBLC6-2SC6 | 1 | 0.12 | 4 | Ext |
| Load switch | SY6280AAC | 2 | 0.09 | 6 | Ext |
| RTC crystal | 32.768 kHz 3215 | 1 | 0.08 | 3 | Basic |
| Battery connector | 2-pin SMD | 1 | 0.05 | 2 | — |
| Passives | ~60 × 0402/0603/0805 | — | 0.80 | 26 | Basic |
| **Parts total** | | | **≈ 17.5** | **≈ 580** | **17 unique Ext** |

All prices are E, built from the Part B snapshots. Expect ±25 %.

**Build cost.** Same model as A2, all E.

**Assumptions:**
- 4-layer 0.8 mm PCB, 5 pcs: US$15.
- Extended-part fees with full assembly: 17 × US$3.07 = US$52.2 per order.
- Self-assembly stencil: US$7.5.

| Route | 2 boards: order / per board | 5 boards: order / per board |
|---|---|---|
| Buy ready-made | n/a (custom) | n/a |
| Fully assembled (JLC Economic PCBA, incl. 5 % tax) | NT$4,476 / **NT$2,238** | NT$6,403 / **NT$1,281** |
| Bare PCB + LCSC kit + stencil, self-assembled | NT$2,927 / **NT$1,463** | NT$4,834 / **NT$967** |
| Self-assembly saving | **≈ NT$775 / board** | ≈ NT$314 / board |

**Recommendation for V1:**
- **2-board revision spins (rev A/B):** self-assemble. The saving is clearly above NT$500 per board, the user can hand-solder SMD, and the ~17 extended-part fees (~NT$1,730 per order) are what drives the gap.
- **This assumes a hot plate or hot-air station is already on hand.** One is needed for the QFN-48 PMIC, the WSON-10 charger and the LGA-12 IMU. Buying one (≈ NT$600–1,000, E) wipes out one order's saving.
- **From 5 boards up, or once the design is stable:** buy assembled.
- **Either way:** prefer JLC Basic or "preferred extended" parts where a part is interchangeable, since each one removed cuts US$3.07 per order and narrows the gap. Re-quote with the real BOM before deciding; the estimate error (±NT$300) is the same size as the margin.

**Device-level rough total** (one V1 unit from a 2-board self-assembled spin):

| Item | NT$ |
|---|---|
| Board | ≈ 1,463 |
| ED078KC1 panel | 1,403 |
| 3 mm LiPo | ≈ 260 |
| Enclosure, misc | ≈ 300–600 (E) |
| **Total** | **≈ NT$3,430–3,730** |

**Not included:** front light. ED078KC1 has none, and a 7.8" warm/cold light-guide source is still unknown.

---

## Open items

- **JLCPCB / LCSC:** run real instant quotes with the V7 BOM and a V1 draft BOM (PCB price, shipping to TW, which parts are "preferred extended"). Every LCSC price here is a cached snippet.
- **AliExpress V7 board:** before paying, confirm in the listing photos that it is a full V7: FH12 40-pin populated, N16R8, TPS65185, CH340C.
- **Panel FPC:** check the ED078KC1 tail contact side and pin 1 against the FH34SRJ (V1) and against the extension board (phase 1).
- **Unchecked candidates:** MAX17135, AW99703 and SY7201 alternatives. Exact heights of the USB-C mid-mount part and the ALPS switch were not confirmed.
- **Battery shipping:** confirm the AliExpress battery shipping method to Taiwan before ordering cells there.

## Sources (accessed 2026-12-12)

- EPDiy hardware (V7 KiCad, netlist, `part_alternatives.md`): https://github.com/vroland/epdiy-hardware · https://vroland.github.io/epdiy-hardware/
- Fasani v7-kaleido (RY3730 front light): https://github.com/martinberlin/epdiy-hardware-versions
- Tindie, Fasani EPDiy V7: https://www.tindie.com/products/fasani/epdiy-v7-816-bit-parallel-epaper-controller/
- AliExpress EPDiy V7 (ICBbuy / QSZNTEC): https://www.aliexpress.com/item/1005013650579837.html
- JLCPCB PCBA price page: https://jlcpcb.com/help/article/pcb-assembly-price · coupons: https://jlcpcb.com/blog/free-assembly-for-1-6-layer-pcbs-and-discounts-on-8-20-layer-pcba · FR4 price adjustment Aug 2026: https://jlcpcb.com/news/jlcpcb-fr4-pcb-price-adjustment-august2026
- PCBWay shared EPDiy V7: https://www.pcbway.com/project/shareproject/epdiy_v7_E_Paper_driver_board_90c56cd0.html
- Waveshare 7.8" e-Paper HAT: https://www.waveshare.com/7.8inch-e-paper-hat.htm
- Adafruit 4523 FPC extender: https://www.adafruit.com/product/4523
- LilyGo T5 E-Paper S3 Pro: https://lilygo.cc/products/t5-e-paper-s3-pro · M5PaperS3: https://docs.m5stack.com/en/core/papers3 · Inkplate: https://soldered.com/categories/inkplate/
- Datasheets: TI TPS65185 / BQ25185 / BQ25180 / TPS62840 (ti.com), ADI MAX17048, ST LIS2DW12 / LIS2DH12 / LIS3DH, Bosch BMA400 / BMI270, TDK ICM-42670-P (links in the tables)
- FX: https://open.er-api.com/v6/latest/USD
- Taiwan NT$2,000 de minimis review: https://wantrich.chinatimes.com/news/20250922900017-420101
- Battery listings: see the links in the Part C table. Shipping notes: https://www.cangpro.com/blog/ · https://www.ezfiow.com/
