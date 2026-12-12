# Competitor scan: off-the-shelf 7–8" e-readers vs. JCPInk

Snapshot date: **2026-12-12**. Buyer region: Taiwan, with Taobao/JD (China) as an option.
Requirements baseline: [`../requirements.md`](../requirements.md). JCPInk wants a ~7.8" panel (Kaleido 3 preferred, ED078KC1 B/W 300 PPI as fallback), physical Prev/Next keys, warm/cold front light, no pen, no Android, as light and thin as possible (KPI: flat ≤ 200 g).
DIY parts-only estimate being compared: **B/W NT$3,700–5,750, color NT$5,000–7,800**.

Evidence labels follow `requirements.md`: **R** = reported (retailer, review, or spec aggregator), **E** = estimated (my conversion or inference), **L** = marketplace listing seen 2026-12-12, condition not verified (may be used, refurbished, or clearance), **?** = unknown or unverified.

FX used for every NT$ conversion (E): 1 CNY = NT$4.95, 1 USD = NT$33.07, 1 EUR = NT$35.70, 1 HKD = NT$4.22 ([open.er-api.com](https://open.er-api.com/v6/latest/TWD), 2026-12-12 00:02 UTC). Converted prices **do not include** shipping, forwarding, or Taiwan import tax (see "Import notes").

Abbreviations: K3 = E Ink Kaleido 3 (300 PPI B/W, 150 PPI color). Keys = dedicated physical page-turn keys on the device body. Warm = adjustable colour temperature front light. KOReader: "native" = runs on the stock Linux firmware; "APK" = Android, installs as an app; "jb" = needs a jailbreak or root.

## Comparison table (sorted by closeness to JCPInk requirements)

Grouping: (A) 7.8" + keys → (B) 7" color + keys → (C) 7" B/W + keys → (D) 7.8" without keys → (E) 7" without keys / out of scope. Inside each group, rows are ordered by openness (KOReader/Linux first), then weight.

| # | Model (year) | Screen | Keys | Warm | Touch | Mass g | Thick mm | OS / KOReader | CN price (CNY) | TW price (NT$) | Used | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **A** | **7.8" with keys** | | | | | | | | | | | |
| A1 | PocketBook InkPad Color 3 (2023) | 7.8" K3 | Y (4 bottom keys) | Y | Y | 267 R | 7.95 R | Linux; KOReader native (official PocketBook build) | not sold in CN | Not sold in TW. EU €274–301 R ≈ 9,780–10,750 E; HK$2,239 R ≈ 9,450 E | ? | [1][2][3][4] |
| A2 | PocketBook InkPad 4 (2023, B/W) | 7.8" Carta 1200, 300 PPI | Y | Y | Y | 265 R | 7.95 R | Linux; KOReader native | not sold in CN | Not sold in TW. EU €229–259 R ≈ 8,175–9,245 E | ? | [5][6][4] |
| A3 | HyRead Gaze Pro Note C (2024) | 7.8" K3 | Y (side keys) R | Y | Y | 280 R | 6.0 R | Android 14, open; KOReader APK. Has pen digitizer | — | 15,990 (PChome 2026-12-12); 13,599 promo (2026-06) R | ? | [7][8][9] |
| A4 | Books.com.tw BooksPad (2025) | 7.8" K3 | Y (2 + 2 on front) | Y (multi colour temp) R | Y | 277 R | ~5 R (from 19.5×14.7×0.5 cm) | Closed (store-bound), Android version ?; KOReader ?. EMR pen included | ¥2,999 L (Taobao reseller) ≈ 14,845 E | **7,299** (PChome 2026-12-12); 6,999 pre-order (2025) | ? | [10][11][12][T] |
| A5 | Readmoo mooInk Plus 2C (2023) | 7.8" K3 | Y (2 + 2 on front) | ? | Y | 280 R | 8.8 R | Closed (Readmoo); KOReader ? | — | 10,999 launch (2023) R; not listed on PChome 2026-12-12 | ? | [13] |
| A6 | HyRead Gaze Pro Note (B/W) | 7.8" Carta 1300 | ? (same family as A3, unverified) | ? | Y | ? | ? | Android, open (R) | — | 10,778 (PChome 2026-12-12) | ? | [7][14] |
| A7 | inkBOOK Focus Color (2025, EU only) | 7.8" K3 | Y | Y | Y | 251 R | 9.0 R | inkBOOK OS (Android-based); APK ? | — | €309 MSRP ≈ 11,030 E (import only) | ? | [15] |
| A8 | Bigme S6 Color+ Lite (2023) | 7.8" K3 | Only on the magnetic cover | Y | Y | ? | 7.0 R | Android 11, Google Play; KOReader APK | ? | US$369 MSRP ≈ 12,200 E | ? | [16] |
| **B** | **7" color with keys** | | | | | | | | | | | |
| B1 | Kobo Libra Colour (2024) | 7" K3 | Y | Y | Y | 199.5 R | 8.3 R | Kobo Linux; KOReader native (user-installed, R) | not sold officially in CN | **8,499** (PChome 2026-12-12, list 8,799); US$259.99 R | ? | [17][18][19][20] |
| B2 | Tolino Vision Color (2024) | 7" K3 | Y | Y | Y | 200 R | 8.3 R | Linux (Kobo-built hardware); KOReader ? (MobileRead users convert to Kobo mode, risky) | — | €199 MSRP ≈ 7,105 E (import) | ? | [21][22] |
| B3 | PocketBook Era Color (2024) | 7" K3 | Y | Y | Y | 235 R | 7.6 R | Linux; KOReader native (owner reports, KOReader 2025.10) | — | US$269 R ≈ 8,895 E (import) | ? | [23][18][4] |
| B4 | BOOX Go Color 7 Gen II (2025) | 7" K3 | Y | Y | Y | 195 R | 6.4 R | Android 13 + Google Play; KOReader APK | ≈ ¥2,000 "anchor", not a transaction price (R) | **7,979** (PChome 2026-12-12, list 8,580) | ? | [24][25][26] |
| B5 | Hanvon 汉王 Clear7C (2026) | 7" K3 | Y (3 side keys) | ? | Y | 175 R | 3.9 R (thinnest point) | Android 14; APK sideload ? | ¥1,949 list (2026-06); ¥1,474 reported deal (2026-09) | ≈ 7,300–9,650 E | ? | [27][28][29] |
| B6 | BOOX 文石 Leaf5C (2025, China only) | 7" K3 | Y | Y | Y | ~175 R (Leaf5 B/W figure) | 4–8.5 R (Leaf5 B/W figure) | BOOX OS 4.1 (Android), open; KOReader APK | ¥1,799 launch (2025-05); ¥1,452–1,629 (2026-09) R | ≈ 7,190–8,905 E | ? | [30][29][31] |
| B7 | Moaan 墨案 Pantone 7 (2024) | 7" K3 | Y (2 front keys) | Y (32 levels) | Y | 216 R | 3.2–8.7 R (wedge) | Android 11, open; KOReader APK | ¥1,699 list / ¥1,539 launch (2024-08) | ≈ 7,620–8,410 E | ? | [32] |
| B8 | Bigme 大我 B751C / B751C S / B7 / B7 Pro (2024–26) | 7" K3 | Y | Y | Y | 212 / 212 / 215 R | 7.0 / 7.0 / 5.8 R | Android 11 / 14 / 14; KOReader APK. All have pen support | B751C ¥1,549–1,849 R, 60-day low ¥1,242.65 R; B7 ¥2,199 list / ¥1,759 pre-sale R; B7 Pro 8+128 ¥2,299–2,399 (2026-07) | ≈ 6,150–10,885 E | ? | [33][34][35][36] |
| B9 | iReader 掌阅 Ocean 5C (2025) | 7" K3 | Y (2 keys, right bezel) R | Y (30 levels) | Y | 198 R | ~7 R | Android-based; third-party apps unverified for 5C (reported open on Ocean 5 Pro) | ¥1,799 list (2025-10); ¥1,617 reported deal (2026-09) | ≈ 8,005–8,905 E | ? | [37][29][38] |
| B10 | Readmoo mooInk Nana (2025) | 7" K3 | Y (+ shortcut key; gravity sensor remaps keys) | ? | Y | ? | ? | Closed (Readmoo); KOReader ? | — | 8,369 (PChome 2026-12-12, list 8,999) | ? | [39][40] |
| B11 | momoBOOK Color (2025) | 7" K3 | Y | Y (24 levels) | Y | 216 R | 3.2 R (thinnest) | Closed (momo store); KOReader ?. Same mass, thickness, battery and resolution as Moaan Pantone 7, so possibly the same OEM design (E) | — | 6,999 pre-order (2025-01); list 7,299, **5,099** time-limited 12/01–12/31 (2026-12-12 R) | ? | [41][42] |
| B12 | iReader Ocean 4C (2024) | 7" K3 | Y R | Y | Y | ? | ? | Android-based; openness ? | ¥1,699 launch R | ≈ 8,410 E | ? | [43] |
| **C** | **7" B/W with keys** | | | | | | | | | | | |
| C1 | Kobo Libra 2 (2021, discontinued 2024) | 7" Carta 1200, 300 PPI | Y | Y | Y | 215 R | 9.0 R | Kobo Linux; KOReader native | — | New: none | **US$80–210 R ≈ 2,650–6,945 E** (eBay/Swappa; Taiwan used not checked) | [44][45] |
| C2 | PocketBook Era Lite (2026) | 7" Carta 1300, 300 PPI | Y | Y | Y | 204.5 R | 7.8 R | Linux; KOReader native | — | €199 MSRP ≈ 7,105 E (import) | — | [46][4] |
| C3 | BOOX Go 7 (2025) | 7" Carta 1300, 300 PPI | Y | Y | Y | 195 R | 6.4 R | Android 13 + Google Play; KOReader APK | ? | **7,421** (PChome 2026-12-12, list 7,980) | ? | [47][48] |
| C4 | BOOX Leaf5+ (2026) | 7" Carta 1300, 300 PPI | Y | Y | Y | 192 R | ? | Android (13 per snippets), open; pen support | ¥1,899 list; ¥1,709–1,749 deals R | ≈ 8,460–9,400 E | ? | [49][50] |
| C5 | iReader Ocean 6 Pro (2026-10) | 7" Carta 1300, 300 PPI | Y | Y (30 levels) | Y | 196 R | ~7 R | Android-based; openness ? | ¥1,799 | ≈ 8,905 E | ? | [51] |
| C6 | momoBOOK B/W (2025) | 7", 300 PPI | Y | Y (24 levels) | Y | 216 R | 3.2 R (thinnest) | Closed | — | 5,999 pre-order (2025-01); list 6,299, **3,999** time-limited 12/01–12/31, limit 1 per person, plus a 30-day 樂讀包 subscription (2026-12-12 R). The user reports about **2,500** after stacking coupons and rebates (not reproduced logged out) | ? | [41][42] |
| C7 | Meebook M7 (2023) | 6.8" Carta 1200, 300 PPI | Y (remappable) | Y | Y | 236 R | 7.4 R | Android 11; KOReader APK | ? | US$199 MSRP ≈ 6,580 E (import) | ? | [52][53] |
| C8 | Kobo Sage (2021, 8") | 8" Carta 1200, 300 PPI | Y | Y | Y | 240.4 R | 7.6 R | Kobo Linux; KOReader native | — | — | US$132–200 R ≈ 4,365–6,615 E | [54][55] |
| C9 | Kindle Oasis 3 (2019, discontinued) | 7" Carta, 300 PPI | Y | Y | Y | 188 R | 8.4 R | Kindle firmware; KOReader jb, depends on firmware version | — | — | ? (not checked) | [56] |
| **D** | **7.8" without keys** (would need a Bluetooth remote or case) | | | | | | | | | | | |
| D1 | Kobo Aura One (2016) | 7.8" Carta HD, 300 PPI | **N** (power only; no Bluetooth either) | Y | Y | 252 R | 6.9 R | Kobo Linux; KOReader native | **¥618 L** (Taobao, 31 sold; likely refurbished) ≈ 3,060 E | — | see CN | [57][T] |
| D2 | Xiaomi 小米多看电纸书 Pro II (2022) | 7.8", 300 PPI | N R (Gen 1 had only power + Home) | Y (24 levels) | Y | 205 R | ? | Android 11; APK sideload via MTP (R) | ¥1,299 list; ¥743 (JD 618 deal, 2025) R; ¥899 L | ≈ 3,680–4,450 E | ? | [58][59][60][T] |
| D3 | BOOX Tab Mini C / Tab8C (2023) | 7.8" K3 | N | Y | Y + pen | 310 R (Tab Mini C); 280 R (Tab8C) | 8.3 R | Android 11; KOReader APK | ¥2,699 promo / ¥3,299 L; ¥1,580 L (likely used) | ≈ 7,820–16,330 E | ¥1,580 L | [61][62][T] |
| D4 | BOOX Tab8 (B/W) | 7.8" B/W | N ? | ? | Y + pen | ? | ? | Android | ¥1,780 L | ≈ 8,810 E | ? | [T] |
| D5 | BOOX Nova Air C (2022) | 7.8" Kaleido Plus (100 PPI color) | N (keys only on a US$60 case) | Y | Y + pen | 235 R | 6.3 R | Android 11 | ¥2,499 promo / ¥2,988 L | ≈ 12,370–14,790 E | ? | [63][64][T] |
| D6 | BOOX Nova3 Color (2021) | 7.8" Kaleido Plus | N ? (no keys reported; aggregator says Y) | Y | Y + pen | 265 R | 7.7 R | Android 10 | ¥1,580 L (likely used) | ≈ 7,820 E | ¥1,580 L | [65][66][T] |
| D7 | Meebook M8C / M8 (2024) | 7.8" K3 / Carta HD | N | Y | Y + pen | 304 / 265 R | 7.0 R | Android 14; KOReader APK | M8C ¥1,999 launch R | M8: 8,090 (PChome 2026-12-12) | ? | [67][68][69] |
| D8 | Meebook P78 Pro (2022) | 7.8" Carta HD | N | Y | Y + pen | 267 R | 8.0 R | Android 11 | ? | ? | ? | [70] |
| D9 | Bigme S3 Color (2021) | 7.8" Kaleido Plus/2 | ? (page turn reported via stylus buttons) | ? | Y + pen | 222 R | ? | Android | ¥2,899 L | ≈ 14,350 E | ? | [71][T] |
| D10 | Guoyue 国悦 V6 Color / V5 Color | 7.8" K3 (V6) | N (V6) R; V5 ? | Y | Y + pen | 316 R (V6) | 6.9 R | Android 11 | V6 ¥2,799 L; V5 ¥2,999 L | ≈ 13,855–14,845 E | ? | [72][T] |
| D11 | Boyue 博阅 Likebook P78 / Ares (2020–21) | 7.8" Carta, 300 PPI | N (Home/power only) | Y | Y + pen | 267 R | 8 R | Android 8.1 (legacy) | ? (US$239 launch 2021) | ? | ? | [73][74] |
| **E** | **7" without keys / out of scope** | | | | | | | | | | | |
| E1 | Kindle Colorsoft (2024–25) | 7" colour (Kaleido-class) | N | Y | Y | 215 R | 7.8 R | Kindle firmware; KOReader jb only | — | 10,229 (PChome third-party seller 2026-12-12); US$289.99 after the Aug-2026 price rise | ? | [75][76][77] |
| E2 | Kindle Paperwhite (2024) | 7" Carta 1300, 300 PPI | N (page-turn cover only for Signature models, US$80) | Y (Signature) | Y | ~211 R | 7.8 R | Kindle firmware; jb | — | 10,313 (PChome third-party seller, 32 GB); US$199.99 (16 GB) after the price rise | ? | [76][78][79] |
| E3 | Hanvon Clear7 锦鲤 (2026) | 7.1" Carta 1300, 300 PPI | N (front Home key + touch key only) | ? | Y | 198 R | 6.5 R | Android 14 | ? | ? | ? | [80] |
| E4 | Xiaomi 小米电纸书 7" (2024) | 7" Carta 1200, 300 PPI | ? | ? | Y | ? | ? | Android-based | ¥1,399–1,469 list; ¥1,199 deal R | ≈ 5,935–7,270 E | ? | [81][82] |
| E5 | Hisense 海信 Hi Reader (2022 / 2026 re-release) | 6.7" phone form, 300 PPI | — | — | Y | 177 R | 7.5 R | Android phone | ¥1,799 (2022); 2026 price not announced | — | ? | [83] |
| E6 | Small readers (iReader Neo3 6", Moaan Mini Plus 2 5.84", PocketBook Verta Color 6", mooInk Chill 6.13") | < 7" | various | Y | Y | 140–? | — | — | Neo3 ¥789–1,409 R; Mini Plus 2 ¥1,299–1,399 R | mooInk Chill 7,439 (PChome) | Neo3 ¥850 R | [38][84][39] |

Not found or not checked: Hanvon N10 mini 2 (7.8", pen-first, page keys ?), HyRead Gaze Note Plus CC (7.8" K3, Android 11, keys ?), Vivlio (French PocketBook rebrand; same hardware as A1–A2 and B3), and most Xianyu (闲鱼) or Taiwan used prices. Xianyu needs a login, and Taobao rate-limits automated access.

## Price verdict

**(a) 7.8" color + keys, cheapest ready-made: Books.com.tw BooksPad, NT$7,299** (PChome, 2026-12-12; NT$6,999 pre-order in 2025). DIY color (NT$5,000–7,800, parts only) is at best NT$2,300 cheaper and at worst NT$500 more expensive. That is before PCB respins, print iterations, and labour, so **DIY does not win on price here**. BooksPad's costs are a closed store-bound OS (KOReader unknown), an EMR pen layer JCPInk does not want, and 277 g. The cheapest *open* 7.8" color + keys device is the PocketBook InkPad Color 3: Linux, KOReader native, 267 g, about NT$9,800–10,750 before import costs (E). Against that, DIY saves NT$2,000–5,700. Buying the 7.8" color models in China gives no saving: every 7.8" color unit seen on Taobao on 2026-12-12 was ¥2,499–3,299 (NT$12,000+ E), and none of them have body keys.
If 7" is acceptable, Taiwan retail already offers Kaleido 3 + keys + warm light for NT$7,000–8,500 (momoBOOK Color, BOOX Go Color 7 Gen II, Kobo Libra Colour). China offers the same class for ¥1,450–1,620 (≈ NT$7,200–8,000 E), so after the 2026 CNY/TWD move China is no cheaper than Taiwan.

**(b) 7–7.8" B/W 300 PPI + keys + warm light, cheapest:**
- At 7", the cheapest new unit is momoBOOK B/W at NT$3,999 (Dec 2026 promo, about 2,500 with coupons and rebates), but it is closed. The cheapest open new unit is BOOX Go 7 at NT$7,421 (Android 13). The cheapest overall is a used Kobo Libra 2 at about US$80–210 (≈ NT$2,650–6,950 E). DIY B/W (NT$3,700–5,750) now loses to the momoBOOK promo as well as to a used Libra 2.
- **Why momoBOOK is that cheap (2026-12-12, E):** it is a store-locked device: books come only from momo, and every unit ships with a 樂讀包 subscription trial. So momo can sell the hardware near or below cost and earn on books (the Kindle model). The hardware looks like a shared OEM design (see B11), with a commodity 7" panel and a quad-core A55. The 6,299 / 7,299 list prices are anchors for steady promos. Nearly two years after launch, a Christmas clearance is plausible but unconfirmed.
- At 7.8", the only keyed option is the PocketBook InkPad 4 at €229–259 (≈ NT$8,200–9,250 E, plus import). Here **DIY B/W wins by roughly NT$2,500–5,500**, because no Taiwan- or China-retail 7.8" B/W reader with body keys was found.

**(c) Hackable / KOReader-capable reader with keys, cheapest:**
- Used **Kobo Libra 2** (7" B/W, KOReader native, warm light, keys, 215 g), about NT$2,650+ E.
- New, buyable locally: **Kobo Libra Colour at NT$8,499** (7" color, KOReader native).
- Android-open alternatives: Bigme B751C (60-day low ¥1,242 ≈ NT$6,150 E) or BOOX Leaf5C (¥1,452 ≈ NT$7,190 E).
- "Mod an existing device" benchmark: **Kobo Aura One at ¥618 L (≈ NT$3,060 E)**. It already has the JCPInk B/W screen class (7.8", 300 PPI, warm/cold light, KOReader native, 252 g, 6.9 mm). It has **no page keys and no Bluetooth**, so adding keys means a hardware mod.

**Where DIY must win, since it cannot win clearly on price:**
1. **Mass.** No retail 7.8" reader with body keys weighs under 265 g (InkPad 4: 265, InkPad Color 3: 267, BooksPad: 277, mooInk Plus 2C and Gaze Pro Note C: 280). Keyless 7.8" devices reach 205 g (Xiaomi Pro II). A 7.8" reader with keys at ≤ 200 g would be unique.
2. **Thickness.** Keyed 7.8" retail is 5–9 mm. Keyed 7" retail already reaches 3.2–3.9 mm at the thinnest point (momoBOOK, Moaan Pantone 7, Hanvon Clear7C) with wedge grips up to about 8.7 mm. So DIY has to measure reading-area thickness against those wedges, not against flat slabs.
3. **No pen layer.** Most 7.8" color devices (BooksPad, Gaze Pro Note C, Tab Mini C, Meebook M8C, Bigme) carry an EMR or active-pen stack. JCPInk can drop it.
4. **Openness beyond KOReader.** Kobo and PocketBook already give "Linux + KOReader + keys" for NT$8,500–10,750. The DIY edge has to be full control (own refresh/waveform policy, key mapping, offline-first server sync, repairable parts, choice of battery size), not just "it runs KOReader".
5. **IMU gestures and no Android.** No retail reader offers gestures beyond auto-rotate (mooInk Nana uses its gravity sensor only to remap keys). This is a differentiator, but a small one.

Implication for go/no-go gate 5 in `requirements.md`: for **7.8" color**, DIY cost ≈ retail (BooksPad), so the build is justified only if it hits the mass and thickness targets above. For **7.8" B/W with keys**, DIY still has a real price gap of about NT$2,500–5,500.

## Import notes (Taiwan buyer, E — check before ordering)
- China-to-Taiwan parcels: budget about NT$150–400 for forwarding. Taiwan charges 5% business tax (plus any duty) on parcels above NT$2,000. Overall, add about 7–10% to converted CNY prices.
- Wi-Fi/Bluetooth devices imported for personal use are limited by NCC rules (small quantities, self-use only). Check the current rule.
- Taobao "used / clearance" shops (marked L) often list refurbished units. Check the battery and front-light condition before using an L price as a benchmark.

## Sources (all accessed 2026-12-12 unless a date is given)
- [T] Taobao search "7.8寸彩色墨水屏阅读器", sorted by sales, listing prices observed 2026-12-12 (no stable URL; condition not verified).
- [1] https://comparisontabl.es/e-readers/pocketbook-inkpad-color-3/
- [2] https://preisvergleich.heise.de/pocketbook-inkpad-color-3-pb743k3-1-ww-b-a3090814.html (€274–331.90, snapshot undated); https://www.coolblue.de/produkt/946519/pocketbook-inkpad-color-3.html (€300.90)
- [3] https://fortress.com.hk/en/product/inkpad-color-3-e-reader/p/BP_13377350 (HK$2,239)
- [4] https://github.com/koreader/koreader/wiki/Installation-on-PocketBook-devices
- [5] https://comparisontabl.es/e-readers/pocketbook-inkpad-4/
- [6] https://www.billiger.de/baseproducts/117634-pocketbook-inkpad-4 (from €229); https://preisvergleich.heise.de/pocketbook-inkpad-4-pb743g-u-ww-b-a2973508.html (from €259)
- [7] PChome 24h search API, 2026-12-12: https://24h.pchome.com.tw/prod/DSBE23-A900K0KOC (Gaze Pro Note C 15,990), https://24h.pchome.com.tw/prod/DCBR0N-A900JA3I2 (Gaze Pro Note 10,778)
- [8] https://comparisontabl.es/e-readers/hyread-gaze-pro-note-c/
- [9] https://www.cool3c.com/article/249638 (2026-06, NT$13,599 promo, side keys, Android 14)
- [10] https://technews.tw/?p=1338617 (2025-02-04: 277 g, 19.5×14.7×0.5 cm, 2+2 keys, EMR pen)
- [11] https://www.bnext.com.tw/article/82170/bookspad-newlaunch (2025-03-19: closed system, NT$6,999 pre-order)
- [12] https://24h.pchome.com.tw/prod/DCBR1Y-A900J1Z5M (NT$7,299, 2026-12-12)
- [13] https://www.techbang.com/posts/107107-mooink-plus-2c-a-color-reader-equipped-with-the-third (2023: NT$10,999, 280 g, 14.8×19.6×0.88 cm, 4 keys)
- [14] https://tw.eink.com/showcase?cate=ereader (Gaze Pro Note 7.8" Carta 1300)
- [15] https://comparisontabl.es/e-readers/inkbook-focus-color/
- [16] https://comparisontabl.es/e-readers/bigme-s6-color-lite/ ("page-turn on magnetic cover")
- [17] https://comparisontabl.es/e-readers/kobo-libra-colour/
- [18] https://blog.the-ebook-reader.com/2026/08/27/kindle-colorsoft-too-pricey-compared-to-other-color-ereaders-now/ (2026-08-27: Libra Colour $259.99, Era Color $269, Go Color 7 $289.99)
- [19] https://24h.pchome.com.tw/prod/DCBR0F-A900HCLMS (NT$8,499, list 8,799, 2026-12-12)
- [20] https://www.mobileread.com/forums/showthread.php?p=4428112 (KOReader on Libra Colour, 2024)
- [21] https://comparisontabl.es/e-readers/tolino-vision-color/
- [22] https://gist.github.com/hasezoey/d16ba0f980f00cd2193132afe4714c7c (KOReader on Tolino via debug menu, Vision 5) and MobileRead Tolino threads (Vision Color Kobo-mode conversion boot-loop report, 2026)
- [23] https://comparisontabl.es/e-readers/pocketbook-era-color/
- [24] https://comparisontabl.es/e-readers/boox-go-color-7-gen-ii/
- [25] https://24h.pchome.com.tw/prod/DCBR00-A900IRFRX (NT$7,979, list 8,580, 2026-12-12)
- [26] https://post.smzdm.com/p/ak8kwzor/ (2026-09-24: ≈¥2,000 anchor from US$279.99; Android 13; side keys)
- [27] https://www.itbear.com.cn/html/2026-06/1401167.html (2026-06: ¥1,949)
- [28] https://www.zhihu.com/tardis/jm/art/2033227951274189502 (Clear7C: 175 g, 3.9 mm, 3 side keys, Android 14)
- [29] https://post.smzdm.com/p/a4qpg8ll/ (2026-09-24: Clear7C ¥1,474, Leaf5C ¥1,452–1,789, Ocean 5C ¥1,617)
- [30] https://www.ithome.com/0/853/511.htm (Leaf5C launch 2025-05, ¥1,799, keys, BOOX OS 4.1)
- [31] https://goodereader.com/blog/?p=396444 (Leaf 5: 175 g, 4–8.5 mm)
- [32] https://zhongce.sina.com.cn/interface/article/view/184922/ (2024-08-16: Pantone 7 specs and price)
- [33] https://comparisontabl.es/e-readers/bigme-b751c/ and https://comparisontabl.es/e-readers/bigme-b751c-s/
- [34] https://comparisontabl.es/e-readers/bigme-b7/
- [35] https://www.smzdm.com/p/138715274/ (B751C ¥1,549); https://www.smzdm.com/p/140698736/ (60-day low ¥1,242.65)
- [36] https://www.ithome.com/0/852/706.htm (Bigme B7 ¥2,199 list / ¥1,759 pre-sale, via search snippet); https://www.ithome.com/0/981/810.htm (2026-07-26: B7 Pro 8+128 GB ¥2,399 / ¥2,299, 215 g, 5.8 mm)
- [37] https://www.ithome.com/0/890/098.htm (2025-10-17: Ocean 5C ¥1,799, 30-level colour temperature)
- [38] https://post.smzdm.com/p/axko0vzd/ (2026-10: iReader lineup and price levels; Neo3 ¥789–1,409, used ¥850)
- [39] PChome 2026-12-12: https://24h.pchome.com.tw/prod/DCBR0O-A900J944W (mooInk Nana 8,369), https://24h.pchome.com.tw/prod/DCBR0O-A900JVXUJ (mooInk Chill 7,439)
- [40] https://technews.tw/?p=1285822 (mooInk Nana: keys, gravity-sensor key remap, NT$9,299 MSRP)
- [41] https://technews.tw/2025/01/17/momobook-ereader/ (2025-01-17: 216 g, 3.2 mm, 24-level warm/cool light, closed, NT$5,999 / 6,999)
- [42] https://www.momoshop.com.tw/product/14604027 and https://www.momoshop.com.tw/product/13635230 (promo prices from search snippets, undated; page blocked automated fetch). 2026-12-12 in browser: https://www.momoshop.com.tw/product/13635231 (B/W, 3,999 limited to 12/31, gift: 好書隨我讀 30-day 樂讀包) and https://www.momoshop.com.tw/categories/4003900005 (colour 5,099)
- [43] https://www.ithome.com/0/784/966.htm (Ocean 4C ¥1,699, via search snippet)
- [44] https://comparisontabl.es/e-readers/kobo-libra-2/
- [45] https://swappa.com/sell/product/kobo-libra-2 and eBay listings found via search (US$80–210 used)
- [46] https://comparisontabl.es/e-readers/pocketbook-era-lite/
- [47] https://comparisontabl.es/e-readers/boox-go-7/
- [48] https://24h.pchome.com.tw/prod/DCBR00-A900INNKT (NT$7,421, list 7,980, 2026-12-12)
- [49] https://tech.ifeng.com/c/8vF6gIC6x37 (Leaf5+ ¥1,899)
- [50] https://www.ithome.com/0/985/760.htm (2026-08-05: Leaf5+ ¥1,899, about ¥1,709 after subsidy, 192 g, physical page keys); Android 13 and ¥1,749 come from search snippets only
- [51] https://tech.ifeng.com/c/8xNnglR4cdX (2026-10: Ocean 6 Pro ¥1,799, 196 g, ~7 mm, keys)
- [52] https://comparisontabl.es/e-readers/meebook-m7/
- [53] https://blog.the-ebook-reader.com/2023/08/25/new-meebook-m7-ereader-with-6-8-screen-page-buttons-and-android-11/
- [54] https://comparisontabl.es/e-readers/kobo-sage/
- [55] https://swappa.com/guide/kobo-sage (used US$132–200)
- [56] https://comparisontabl.es/e-readers/kindle-oasis-3/
- [57] https://comparisontabl.es/e-readers/kobo-aura-one/
- [58] https://www.ithome.com/0/857/789.htm (2025-06-02: Pro II 205 g, 24-level dual colour temperature, ¥1,299 / ¥743)
- [59] https://sspai.com/post/66975 (Pro Gen 1: only power and Home keys)
- [60] https://www.bilibili.com/read/cv16326702/ (Pro II APK sideload)
- [61] https://comparisontabl.es/e-readers/boox-tab-mini-c/
- [62] https://livewriters.com/?p=45353 (Tab8C: 280 g, 8.3 mm)
- [63] https://comparisontabl.es/e-readers/boox-nova-air-c/
- [64] https://www.androidpolice.com/boox-nova-air-c-review (keys only on a US$60 case)
- [65] https://comparisontabl.es/e-readers/boox-nova-3-color/
- [66] https://www.techradar.com/reviews/onyx-boox-nova-3-color-review
- [67] https://comparisontabl.es/e-readers/meebook-m8c/
- [68] https://comparisontabl.es/e-readers/meebook-m8/
- [69] https://24h.pchome.com.tw/prod/DCBR17-A900J1DK1 (M8 NT$8,090, 2026-12-12)
- [70] https://comparisontabl.es/e-readers/meebook-p78-pro/
- [71] https://liliputing.com/2021/02/the-first-ereader-with-a-7-8-inch-color-e-ink-display.html and https://sspai.com/post/64736 (222 g)
- [72] https://comparisontabl.es/e-readers/bigme-guoyue-v6-color/
- [73] https://www.makeuseof.com/boyue-likebook-p78-review/
- [74] https://blog.the-ebook-reader.com/2021/05/11/new-7-8-likebook-p78-released-for-239-likebook-mars-upgrade/
- [75] https://comparisontabl.es/e-readers/kindle-colorsoft/
- [76] https://blog.the-ebook-reader.com/2026/08/21/amazon-has-just-raised-the-price-of-kindles-by-40-50-each/ and https://fortune.com/2026/08/21/exclusive-amazon-quietly-hiked-prices-echo-fire-tv-kindle-eero-significant-increases-memory-costs/
- [77] https://24h.pchome.com.tw/prod/DCBR0R-A900KM3KQ (Colorsoft NT$10,229, third-party seller)
- [78] https://24h.pchome.com.tw/prod/DCBR0R-A900IY3RE (Paperwhite NT$10,313, third-party seller)
- [79] https://www.technobezz.com/news/kindle-paperwhite-buttons-extra-cost (page-turn cover)
- [80] https://news.qq.com/rain/a/20260410A05ZWD00 and https://www.zhihu.com/tardis/jm/art/2025155241113330262 (Clear7 锦鲤: 198 g, 6.5 mm, no page keys)
- [81] https://sspai.com/post/86667 (Xiaomi 7": 2024-01, ¥1,399 / 1,469)
- [82] https://www.smzdm.com/p/179551502/ (¥1,199 JD deal)
- [83] https://www.ithome.com/0/978/764.htm and https://tech.ifeng.com/c/8rAGFlO7ACF (Hisense Hi Reader)
- [84] https://www.ithome.com/0/884/672.htm (Moaan Mini Plus 2: 5.84", 140 g, ¥1,399 / 1,299)
