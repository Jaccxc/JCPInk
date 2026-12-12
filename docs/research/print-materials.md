# Print materials for the enclosure

Status: research. Nothing has been ordered. Prices are a snapshot from **2026-12-12** and will drift. FX: 1 USD = 33.07 NTD (same as `components.md`).

Evidence tags: **Q** = read from the manufacturer's TDS PDF or a live page on 2026-12-12. **S** = search snippet or third-party copy, not opened. **E** = our estimate or calculation.

## Recommendation

| Role | Choice | Price vs PLA |
|---|---|---|
| **Primary** (front frame, grip-cover core, key caps) | **PETG**, matte if you can get it (Bambu PETG HF / PETG Basic / PETG Matte, or any good brand) | **0.9–1.1×** (Bambu Asia MSRP: ~~PETG HF US$13.99, PETG Basic US$16.99~~ [refill vs spool, see "Bambu filaments, printer classes and Taiwan sources"] vs PLA Basic US$15.99; Shopee TW generic PETG NT$179–310 vs PLA NT$249–338) |
| **Stiffness upgrade**, only with a hardened nozzle | **PETG-CF** for parts at least 10 mm from the Wi-Fi antenna | 1.5–2× (Shopee TW NT$448–639; Bambu US$31.99) |
| **Fallback** for more heat margin, only on an enclosed printer | **ASA** | 1.7–2.3× (Shopee TW NT$499–680; Bambu US$29.99) |
| **Stiffener** | ~~Keep the 0.4 mm aluminium back plate~~. **Decided 2026-12-12: all-printed 1.4 mm PETG back** (same stiffness, reading area 6.0 mm, about +16 g) | — |
| **Second material** | TPU on the grip skin (already in enclosure-b); key caps stay rigid PETG | TPU 95A NT$458–639 |

Why PETG:
- It prints on any FDM printer without an enclosure or a hardened nozzle.
- It is tough. Snap fits and self-tapping M2 screws don't crack it.
- It doesn't block RF.
- It costs about the same as PLA.
- It holds its shape to about 70 °C (HDT 69–71 °C at 0.45 MPa, Q). PLA softens at 55–57 °C.

Its weakness is stiffness: the bending modulus is about 2.0 GPa, against 2.75 GPa for PLA and 2.89 GPa for PETG-CF. Geometry fixes that cheaply (next section).

Each enclosure uses very little filament. Concept B prints about 37 g (`mechanical/enclosure-b/README.md`), so the material costs NT$7–24 per set at NT$200–640/kg (E). The cost that matters is buying a whole 1 kg spool, not the price per part.

**Not recommended:**
- **PLA, PLA Tough+ and PLA-CF.** All three soften at 53–57 °C, so they fail the hot-car requirement.
- **ABS.** It has the same flexural modulus as PETG, but needs an enclosure and warps on a 184 mm flat part.
- **PC.** It needs an enclosure, warps, and costs 2.2–3.3× PLA.
- **Nylons (PA6-CF, PA6-GF, PAHT-CF).** They cost 3–5× PLA and need a hardened nozzle, an enclosure and 80 °C drying. In Taiwan's humidity, PA6-GF loses half its stiffness (below).
- **PET-CF.** Excellent, but needs a 45–60 °C chamber and costs 2.8× PLA.
- **PPS-CF.** About 8× PLA.

## Stiffness is mostly thickness, not material

Plate bending stiffness scales with E·t³ (E = modulus, t = thickness). The table shows the wall thickness each material needs to match a **1.2 mm PETG-CF** wall. It uses the XY bending moduli from the TDS. A flat part printed flat bends in XY.

| Material | Bending modulus XY (MPa) | Thickness for equal stiffness (E) |
|---|---|---|
| PETG-CF | 2890 | 1.20 mm |
| PLA Basic | 2750 | 1.22 mm |
| PETG HF | 2050 | 1.35 mm |
| PETG Basic | 1950 | 1.37 mm |
| ASA (Bambu) / ABS | 1920 / 1880 | 1.38 mm |
| PA6-GF after 15 days at 70 % RH | 2232 | 1.31 mm |
| **Aluminium (E ≈ 69 GPa)** | 69000 | **0.42 mm** |

- **PETG only needs to be about 0.15 mm thicker** (1.2 → 1.35 mm) to match PETG-CF. That is less than half a line width. A rib or a taller perimeter lip does more than any filament change.
- **0.4 mm aluminium matches 1.35 mm PETG in bending stiffness.** It weighs 37 % less per area (1.08 vs 1.71 kg/m², E) and is 0.95 mm thinner. It also doesn't creep or soften in a hot car. Keep it in the reading area, bonded to the frame ledge so the two act as one section.
- Insulate the aluminium (PI tape or anodising). Keep it ≥ 10 mm from the antenna (design brief §5).
- 0.4 mm stainless is 2.8× stiffer than aluminium, but 2.9× heavier. Use it only if the plate has to be thinner.

## Material comparison

### Mechanical and thermal (manufacturer data)

Bambu Lab TDS unless noted. Notes on the test conditions:
- Bambu tests 100 % infill specimens that have been dried or annealed. ABS, ASA-CF, PET-CF and PAHT-CF were annealed at 80 °C for 12 h, and PETG HF at 75 °C for 8 h.
- The semi-crystalline grades (PET-CF, PAHT-CF) will show a lower HDT as printed, before annealing.
- Values from different brands aren't strictly comparable. Polymaker's ASA figure is 3206 MPa, Bambu's is 1920 MPa.

| Material | TDS | Bending modulus XY / Z (MPa) | Young's modulus XY (MPa) | HDT at 0.45 / 1.8 MPa (°C) | Notched Charpy XY (kJ/m²) | Tag |
|---|---|---|---|---|---|---|
| PLA Basic | Bambu V2.0 | 2750 / 2370 | 2680 | 57 / 54 | 7.9 | Q |
| PLA Tough | Bambu V3.0 | 2930 / 2720 | 2590 | 55 / 53 | 11.5 | Q |
| PLA-CF | Bambu V2.0 | 3700 / 2260 | 2790 | 55 / 54 | 7.6 | Q |
| PETG HF | Bambu V1.0 | 2050 / 1810 | 1810 | 69 / 62 | 6.2 | Q |
| PETG Basic | Bambu V3.0 | 1950 / 1740 | 2780 | 71 / 68 | — (34.2 unnotched) | Q |
| PETG-CF | Bambu V2.0 | 2890 / 1680 | 2460 | 74 / 68 | 15.7 | Q |
| ABS | Bambu V3.0 | 1880 / 1590 | 2200 | 87 / 84 | 21.5 | Q |
| ASA | Bambu store page and TDS mirror | 1920 XY; 1650 Z | — | 100 / 92 | — | S |
| ASA | Polymaker PolyLite V5.4 | 3206 / — | 2379 | 103 / 100 | — | Q |
| ASA-CF | Bambu V1.0 | 3740 / 1350 | 4200 | 110 / 102 | 6.2 | Q |
| PC | Polymaker PolyMax PC V5.5 | 2050 / — | 2435 | 114 / 99 | — | Q |
| PC | Bambu, store page | 2310 / 1620 | — | 117 (load not stated) | — | S |
| PET-CF | Bambu V3.0 | 5320 / 2210 | 4730 | 205 / 182 | 8.6 | Q |
| PAHT-CF (dry) | Bambu V2.0 | 4120 / 1680 | 3860 | 194 / 170 | 22.8 | Q |
| PA6-GF, dry | Polymaker PolyMide V5.1 | 4637 / — | 4431 | 191 / 157 | — | Q |
| PA6-GF, **70 % RH, 15 days** | Polymaker PolyMide V5.1 | **2232** / — | 2053 | — | — | Q |
| PET-GF15 | Polymaker Fiberon, product page | 4144 (dry) | — | 133.7 / — | — | Q |

The Z values are 10–60 % lower than XY, and for the CF grades they are lower again in strength. Put every load-bearing bend in the XY plane.

### Printability, price, RF

**Taiwan price** is the Shopee TW listing price ("from" price, 1 kg unless noted), seen on 2026-12-12 (Q).

**Bambu Asia MSRP** is the list price on asia.store.bambulab.com on 2026-12-12 (Q). That store ships to Taiwan from China, with free shipping on orders over US$49. Two caveats:
- The store showed one MSRP per product. We did not confirm whether it is the refill or the with-spool price.
- A holiday sale ran at about 55 % of MSRP for 10 or more rolls; PLA Basic was US$8.79.

The **× PLA** ratio is against Bambu PLA Basic's US$15.99.

| Material | Enclosure | Hardened nozzle | Dry before printing (TDS) | Taiwan price, NT$/kg | Bambu Asia MSRP (× PLA) | RF near antenna | Thin-shell verdict |
|---|---|---|---|---|---|---|---|
| PLA / PLA+ | No | No | 55 °C, 8 h | 249–338; Bambu 349–435 | US$15.99 (1.0) | Fine | Stiff, but softens in a hot car |
| PLA Tough+ | No | No | 55 °C, 8 h | — | US$20.99 (1.3) | Fine | Same heat problem |
| PLA-CF | No | Yes | 55 °C, 8 h | 498–639; Bambu 570 | US$31.99 (2.0) | Avoid | Stiffest cheap option. Heat problem, and weak across layers (Z) |
| **PETG** | No | No | 65 °C, 8 h | 179–310; Bambu Basic 330–368, HF 479–575, Matte 368 | US$13.99–16.99 (0.9–1.1) | Fine (detunes slightly) | **Primary** |
| PETG-CF | No | **Yes**. Bambu requires hardened steel and recommends 0.6 mm | 65 °C, 8 h | 448–639 (Siraya, NexLine, BW, eSUN) | US$31.99 (2.0) | Avoid within 10 mm | Best stiffness for the money |
| ABS | Yes (45–60 °C chamber) | No | 80 °C, 8 h | 328–350 | US$15.99 (1.0) | Fine | Warps; styrene fumes |
| ASA | Yes | No | 70–80 °C | 499; Bambu 680 | US$29.99 (1.9) | Fine | **Fallback** for heat; UV-stable and matte |
| ASA-CF | Yes | Yes | 80 °C, 8 h | 458 | US$36.99 (2.3) | Avoid | — |
| PC | Bambu: yes. Polymaker: a heated chamber for large parts | No | 75 °C, 6 h | 669; Bambu 990 | US$39.99 (2.5) | Fine | Warps; more than this part needs |
| PET-CF | Yes (45–60 °C) | Yes | 80 °C, 8–12 h | — | US$44.99 (2.8) | Avoid | More than this part needs |
| PAHT-CF | Yes (45–60 °C) | Yes | 80 °C, 8–12 h | from 1,100 (spool size not shown) | US$49.99 (3.1) | Avoid | More than this part needs |
| PA6-GF | Likely (E) | Yes | 80 °C, 8–12 h | from 1,100 | US$59.99 (3.8) | Fine | Stiffness halves in humid air |
| PETG-GF | No (E) | Yes | — | 599 (one listing, ships from abroad, 7+ days) | — | Fine | RF-safe stiff option, but rare in Taiwan; no PETG-GF bending modulus found |
| PPS-CF | Yes | Yes | — | — | US$129.99 (8.1) | Avoid | Excluded on price |
| TPU 95A | No | No | — | 458–639; Bambu 95A HF 990 | TPU for AMS US$34.99 | Fine | Skin, bumper |

PChome 24h had no relevant filament listings (2026-12-12). Taobao was not checked.

## RF: plastics, carbon fibre and glass fibre

- **Plain plastics** (PLA, PETG, ASA, PC, TPU) are low-loss dielectrics. Near a 2.4 GHz PCB antenna they mostly **shift the tuning**, by tens of MHz. An informal bench study (Aisler community) reports:
  - Walls of 0.8–1.0 mm were close to free space.
  - 1.4–1.8 mm walls detuned the antenna strongly.
  - A 0.9 mm window over the antenna recovered most of the lost efficiency.
  - Target clearance from any wall: 5–8 mm.
  - PETG shifted the tuning more than ABS did.
- **Carbon-fibre fills**: DC data says they are not conductors, but their 2.4 GHz loss is unmeasured:
  - ColorFabb XT-CF20 (PETG + 20 % CF) is quoted at about 10⁹ Ω/sq surface resistivity, which is insulating at DC.
  - Prusa's ESD PETG reaches 10⁵–10⁶ Ω only by adding carbon nanotubes. So chopped CF on its own doesn't make a part conductive at DC.
  - At 2.4 GHz, millimetre-long carbon fibres act as lossy inclusions. One study found XT-CF20's permittivity is anisotropic (S).
  - We found **no measured 2.4 GHz attenuation for PETG-CF or PLA-CF**.
  - Treat CF grades like metal: keep them ≥ 10 mm from the antenna.
  - In concept B the front frame covers the antenna corner (keep-out at x 147.5, y 12). So a PETG-CF frame either needs the antenna moved, or a plain-PETG zone around it. PETG-CF and PETG share a base polymer and fuse in a two-material print.
- **Glass-fibre fills** are insulating and low-loss. The glass raises the permittivity, so expect a little more detuning than unfilled plastic. GF is the stiff option that is safe near the antenna, but in Taiwan only nylon GF is easy to buy, and nylon has the humidity problem.
- **Check:** measure RSSI with the final enclosure on. Removing the enclosure is the quickest A/B test.

## Design and print notes for thin walls

1. **Orientation.**
   - Print the frame front-face down on a textured PEI plate. The plate texture becomes the visible finish, and you avoid ironing and visible top layers.
   - Snap hooks must bend in XY, never across layers.
2. **Walls.**
   - Size walls in whole line widths: 3 × 0.42 mm = 1.26 mm. Then the slicer doesn't add gap fill.
   - Anything under about 2 mm prints solid, so infill settings don't matter for the shell.
   - Where stiffness matters, use 1.4 mm instead of 1.2 mm in PETG.
3. **Ribs over thickness.** A 2–3 mm perimeter lip or one diagonal rib outside the panel footprint stiffens the part more than a stronger filament does. Ribs must not touch the back of the panel (brief §3).
4. **Fasteners.**
   - PETG takes M2 self-tapping screws well. That is what enclosure-b uses.
   - Avoid screw bosses in PLA-CF and PET-CF: they are brittle across layers (Z elongation 2–4 %).
   - Heat-set inserts: M2 inserts are about 3.2–3.6 mm OD. So the brief's "boss OD ≥ 3.5 mm" can only fit the insert itself. Make bosses about 2× the insert OD (rule of thumb, E).
5. **Heat and creep.**
   - PETG starts to creep under screw preload above about 60 °C. Don't rely on clamping force to hold the panel; use adhesive or foam.
   - The battery and the panel are probably the real heat limit: LiPo cells are usually rated for storage well below 70 °C (E). Check the cell's and the EC078KH7's storage ratings when the datasheets arrive. If either is ≤ 70 °C, ASA's extra heat margin buys nothing.
6. **Humidity.**
   - Dry PETG at 65 °C for 8 h (Bambu TDS) and print from a dry box. Taiwan's humidity causes stringing and blobs on thin edges.
   - Do the same for TPU; Bambu's guidance is 70 °C for 8 h.
7. **Fit.** Print one test frame and measure it against the 127.6 × 173.8 mm panel before the final parts. Shrink and elephant-foot vary by printer.
8. **Two materials.**
   - PETG and TPU bond well. Grip skin plus PETG core is the right split.
   - TPU 95A can't be fed through an AMS. A two-material print with soft TPU needs a dual-nozzle printer (for example a Bambu H2D) or a separately printed skin that you glue on.
   - Bambu "TPU for AMS" does go through an AMS, but it is 68D, much harder than 95A and not grippy (S).
   - Key caps: rigid PETG. A TPU cap loses the clear click.
9. **Hand-feel.** PETG Matte, or PETG-CF on non-antenna parts, hides layer lines. Plain PETG is glossy unless the visible face prints on a textured plate.

## Bambu filaments, printer classes and Taiwan sources

Second pass, 2026-12-12. Tags in this section: **R** = read on an official or store page or TDS today (same as Q above). **S** = search snippet only. **E** = our estimate. FX 33.07 NTD/USD.

This pass verifies four items from the first pass's open list: the Bambu ASA and PC data sheets, refill vs spool pricing, and Taiwan prices. The 2.4 GHz loss of PETG-CF is now bounded but still not measured.

### Short answer

| Part | A1 (open, AMS lite, 256 mm bed) | A1 mini | P1S / P2S / X1C / H2S (enclosed, single nozzle, AMS) | H2D (also H2C, X2D: dual nozzle) |
|---|---|---|---|---|
| Front frame | PETG Basic | **Does not fit.** The frame is 162 × 184 mm and the bed is 180 × 180 mm (S). No rotation fits (E). | PETG Basic. Optional: PETG-CF with a plain PETG zone over the antenna, printed as two materials through the AMS. Needs a hardened nozzle: stock on P2S (S), X1C and H2S; swap the nozzle on P1S. | Same as single-nozzle |
| Back plate, 1.4 mm | PETG Basic | PETG Basic (175 mm fits) | PETG Basic, or **PETG-CF at 1.25 mm** if the nozzle is hardened. The plate ends at x 126 and the antenna is at x 147.5 (`enclosure_b.py`), so it is outside the 10 mm keep-out. | Same |
| Grip core + 0.6 mm skin | PETG Basic core. Print the skin separately in TPU 95A HF from the external spool and glue it on (see 2). | Grip is about 184 mm long and the Z axis is 180 mm (E): check the CAD | Same as A1. A co-print with TPU for AMS works in principle, but is impractical (see 2). | **PETG Basic core (left nozzle) + TPU 95A HF skin (right nozzle, external spool), as one object, as designed** |
| Key caps | PETG Basic | PETG Basic | PETG Basic | PETG Basic |

- **H2S is a single-nozzle printer.** Bambu's mixed-filament guide groups it with X1/P/A, not with the H2D (R).
- **Newer models.** Bambu's Dec 2026 line-up also lists X2D and H2C (dual nozzle, grouped with the H2D in the wiki) and P3C, H3C and A2L (R, not evaluated).
- **PETG HF is superseded.** The Asia-store `petg-hf` URL now redirects to PETG Matte, and the Bambu filament guide no longer lists PETG HF (R). Shopee sellers list the 2025 PETG Basic as its replacement (S). Treat **PETG Basic** as the default PETG.

### 1. Bambu specs per filament

Sources:
- Moduli and HDT come from the Bambu TDS (version given) and the bambulab.com filament comparison guide.
- AMS compatibility, nozzle and enclosure requirements come from the "Cautions for Use" on asia.store.bambulab.com.
- Drying conditions come from the guide's blast-oven figures.
- Prices are Asia-store list prices on 2026-12-12, in US$; NT$ conversions are in the Taiwan table. Many grades were on a holiday sale, shown as sale price (MSRP).
- All rows are R unless marked.

| Filament | TDS | Bending modulus XY / Z (MPa) | Young's modulus XY / Z (MPa) | HDT 0.45 / 1.8 MPa (°C) | AMS (AMS, AMS 2 Pro, AMS HT) / AMS lite | Nozzle | Enclosure | Dry | Price: refill / with spool |
|---|---|---|---|---|---|---|---|---|---|
| PETG Basic | V3.0 | 1950 / 1740 | 2780 / — (from the first pass) | 71 / 68 | Yes / Yes | Any | No | 65 °C, 8 h | **US$13.99 / 16.99** |
| PETG HF | V1.0 (table above) | 2050 / 1810 | 1810 / — | 69 / 62 | — | Any | No | 65 °C, 8 h | Store page redirects to PETG Matte |
| PETG Matte | Guide | 1995 / — | — | 72.3 / — | Yes / Yes | Any | No | Dry before use | US$13.99 / 16.99 |
| PETG Translucent | V1.0 | 1610 / 1520 | 1420 / 1230 | 74 / 68 | Yes / Yes | Any | No | 65 °C, 8 h | US$15.99 / 18.99 |
| PETG-CF | V3.0 | **2910** / 1560 | 2460 / 1340 | 74 / 68 | Yes / **No** | **Hardened** 0.4–0.8 mm. Stainless "not recommended", 0.2 mm not compatible | No (TDS: chamber 35–50 °C) | 65 °C, 8 h | US$31.99. Both types listed; the price did not change between them |
| PET-CF | V3.0 | 5320 / 2210 | 4730 / 2160 | 205 / 182 | **No / No** | Hardened, 0.6 mm recommended | Yes | 80 °C, 8–12 h | Spool only, from US$26.99 (MSRP 44.99) |
| TPU 95A HF | V1.0 | N/A | 9.8 / 7.4; Shore 92A (guide) | N/A | **No / No**: external spool only | 0.4–0.8 mm | No (chamber 25–45 °C) | 70 °C, 8 h | Spool only, US$25.19 (MSRP 41.99) |
| TPU for AMS | V1.0 | N/A | 1190 / 600 as printed. The ± is 0.4 MPa, so probably a typo for 119 / 60 (E). 68D (TDS); the guide says 63D | N/A | **Yes / Yes** ("All AMS Series") | 0.4–0.8 mm, not 0.2 | No | 70 °C, 8 h | From US$20.99 (MSRP 34.99). Refill and spool both offered; separate prices not isolated |
| ASA | **V3.0** | 1920 / 1650 | 2450 / 2120 | 100 / 92 | Yes / **No** | Any | **Required** (chamber 45–60 °C) | 80 °C, 8 h | Spool only, US$17.99 (MSRP 29.99) |
| PC | **V2.0** | 2310 / 1620 | 2110 / 1450 | 117 at 0.45 MPa per store page and guide. The TDS prints 112 at 0.45 and 117 at 1.8, apparently swapped | Yes / **No** | Any | **Required** (45–60 °C) | 80 °C, 8 h | Spool only, US$23.99 (MSRP 39.99) |
| PAHT-CF | V3.0 | 4230 / 1820 | 3860 / 2180 | 194 / — | Yes / **No** | Hardened, 0.6 mm recommended | **Required** (45–60 °C) | 80 °C, 8–12 h | From US$29.99 (MSRP 49.99) |
| PPA-CF | V1.0 | 9860 / 3240 | 11800 / 4300 | 227 / 196 (specimens not annealed) | **No / No** | **Hardened, mandatory** | Yes (chamber 50–80 °C) | **100–140 °C**, 8–12 h | US$89.99 (MSRP 149.99) |
| **ABS-GF** (newer stiff grade) | V1.0 | **2860** / 1970 | 3160 / 2250 | 99 / 88 | Yes / **No** | Hardened 0.4 / **0.6** / 0.8 mm (guide) | **Required** (45–60 °C) | 80 °C, 8 h | Spool only, US$17.99 (MSRP 29.99) |

- **Refill vs spool** (closes that open item):
  - On PETG Basic, PETG Matte and PETG Translucent, the store's default selection is **Refill**. "Filament with spool" costs **US$3 more**. "The refill needs to be used with a spool" (store note).
  - So the first pass's "PETG HF US$13.99" was the PETG Matte refill price; the petg-hf URL lands on PETG Matte.
  - ASA, PC, ABS-GF, TPU 95A HF, PAHT-CF, PET-CF and PPA-CF are sold with spool only.
- **Mix & Match discount:** 15 / 25 / 35 / 45 % off for 2 / 4 / 6 / 10 rolls. PETG Basic refill drops to US$7.69 at 10 or more rolls (R, PETG Matte and PETG Basic pages).

### 2. PETG and TPU in one print

**Bonding.** Bambu's measured adhesion table (wiki "Mixed Filament Type Printing Guide") rates **TPU on PETG Basic and PETG Basic on TPU both "Strong"** (R). For a non-support interface, "Strong" means mixed printing is "supported, usually no need to enable beam interlocking". The same table rates:
- PETG Basic and PETG-CF: Strong both ways. This confirms the frame-with-PETG-window idea.
- PETG Basic and ABS-GF: Strong both ways.
- TPU with ASA, PC and ABS-GF: Strong.

**Temperature groups decide what can share a print.**
- Bambu classes ABS, ASA, PC, ABS-GF, ASA-CF, PET-CF, PA-CF and PPA-CF as high-temperature filaments.
- PETG and TPU are low-temperature filaments. "High-temperature and low-temperature filaments must not be printed together. Bambu Studio enforces this restriction" (R).
- X1, P, A series and H2S printers can't mix the groups at all.
- H2D can mix them only through an experimental mode limited to TPU 95A HF (R).
- **So a stiffer high-temperature grip core (ABS-GF, ASA, PC) gives up the co-printed TPU skin.** PETG and PETG-CF keep it.

**Which TPU goes where.**
- **TPU for AMS** (68D) feeds through every AMS, including AMS lite (R). It is hard, not grippy.
- **TPU 95A HF** (92A measured) is "All AMS Series NOT Compatible" (R), so it needs the external spool. On a single-nozzle printer, a filament change only switches between AMS slots. Mixing the external spool with AMS slots in one job is not supported (S, forum).
- On the H2D, TPU goes on the right hotend. Bambu's own soft-plus-hard example is PETG-CF on the left and TPU 95A HF on the right, with beam interlocking (R).

**Why single-nozzle co-printing is impractical for this grip (E).**
- The grip prints upright, about 184 mm tall. That is about 920 layers at 0.2 mm, and almost every layer has both PETG and skin.
- That means about 1,840 AMS filament changes. At 60–90 s and 0.2–0.5 g of purge per change, that adds roughly 30–45 h and 0.4–0.9 kg of waste.
- On a single-nozzle printer, either print the skin as a separate TPU 95A HF part and bond it, or re-orient or split the grip. A dual-nozzle printer switches hotends instead of purging.

**Per class.**
- **A1:** PETG + TPU for AMS both pass the AMS lite, but the swap count above applies.
- **P1S / P2S / X1C / H2S:** the same, with AMS / AMS 2 Pro.
- **H2D / H2C / X2D:** PETG in the left nozzle, TPU 95A HF on the right from the external spool or an AMS HT. Dry the TPU first; Bambu suggests 75 °C for 18 h in an AMS HT for its high/low-temperature mode (R).
- All of these fit the user's two-colour limit.

### 3. Stiffer options within about 2× PETG

Ranked by bending modulus per NT$. Price is the lowest authorised-dealer price in Taiwan for 1 kg (refill if offered). "Thickness" is the thickness that matches the bending stiffness of the 1.4 mm PETG Basic back plate (E·t³ rule, E). "Plate mass" uses TDS densities and assumes about 1.25 g/cm³ for PETG Basic (E).

| Rank | Material | Bending XY (MPa) | NT$/kg (× PETG Basic 300) | MPa per NT$ | Thickness = 1.4 mm PETG | Plate mass vs 39.9 g | Caveats |
|---|---|---|---|---|---|---|---|
| — | PETG Basic | 1950 | 300 (1.0×) | 6.5 | 1.40 mm | 39.9 g | Baseline. Low warp, no enclosure, AMS lite OK |
| 1 | **PETG-CF** | 2910 | 500 refill / 600 spool (1.7–2.0×) | 5.8 | **1.23 mm** | about 35 g (E) | Hardened nozzle. Not AMS lite. CF near the antenna: keep ≥ 10 mm (section 4). Low warp (E). Keeps the TPU co-print |
| 2 | **ABS-GF** | 2860 | 700 (2.0–2.3×) | 4.1 | 1.23 mm | **about 30 g** (density 1.08) (E) | Enclosure, hardened nozzle, glue. ABS-family shrinkage on a 120 × 175 × 1.4 mm plate: risk of curl, though the GF helps (E). Glass is RF-friendly (E). **High-temperature group: no TPU co-print.** Styrene fumes |
| — | PET-CF | 5320 | 750–780 (2.5–2.6×) | 6.8 | 1.00 mm | about 29 g (E) | Over budget. No AMS of any kind. Enclosure required. CF. Brittle bosses (Z elongation 2.4 %) |
| — | ASA | 1920 | 620 (2.1×) | 3.1 | 1.41 mm | — | No stiffer than PETG. Only buys heat (HDT 100 °C) |
| — | PC | 2310 | 900 (3.0×) | 2.6 | 1.32 mm | — | Over budget, warps, enclosure |

**Verdict.**
- **PETG-CF for the back plate** is the stiffer option worth trying on any printer with a hardened nozzle. Options: the same 1.4 mm for about +49 % stiffness, or 1.25 mm for the same stiffness and about 5 g less (E).
- The frame stays PETG unless you print a plain-PETG antenna zone.
- The grip core stays PETG for the antenna and for the TPU co-print.
- ABS-GF is only interesting on an enclosed printer if mass matters more than easy printing.
- Material cost per enclosure stays under NT$30 either way (E).

### 4. PETG-CF at 2.4 GHz (bounded, still not measured for Bambu PETG-CF)

- **XT-CF20 (PETG + 20 % CF) is strongly anisotropic** (R, Harmon et al., Missouri S&T):
  - In the print plane, relative permittivity εr is **22–30** (open-ended waveguide, 8.2–12.4 GHz; capacitive at 10–200 MHz).
  - Across the layers it is 5.3–5.8 (coaxial airline, 0.8–18 GHz).
  - The loss tangent is about 0.03 (S).
- **A PLA-CF (Creality CR-Carbon, PLA base: S)** measured εr 3.54–3.96 and tan δ 0.020 at about 3.3 GHz by cavity perturbation. Plain PETG measured 2.69 / 0.007 and PLA 2.89 / 0.011 (R, Scielo JMOe paper).
- **Plane-wave loss through a flat wall at 2.4 GHz** (E, lossy-slab calculation):

  | Wall | 1.2 mm | 1.4 mm |
  |---|---|---|
  | PETG | 0.02 dB | — |
  | PLA-CF-like | 0.05 dB | — |
  | XT-CF20, field across layers | 0.12 dB | — |
  | **XT-CF20, field in plane** | **1.9 dB** | **2.4 dB** |

  - The high-εr case loses mostly by reflection, not by absorption.
  - A flat wall printed flat, with a PCB antenna parallel to it, sees the in-plane value.
  - Near-field detuning comes on top and is not modelled.
- **Conclusion:** the "≥ 10 mm keep-out for CF" rule stands. Expect about 2 dB plus detuning if a CF wall covers the antenna. Glass fibre (ABS-GF) has no conductive filler, so expect plain-plastic behaviour, with a little more detuning (E).

### 5. Where to buy in Taiwan

**Channels**
- **Bambu does not run a Taiwan store.** The Asia store (asia.store.bambulab.com) ships to Taiwan from a Chinese warehouse in 1–3 business days. Shipping is free on orders over US$49, excluding printers and AMS (R).
- **Authorised resellers.** Bambu's dealer list for Taiwan has 29 entries (R): **3DPBASE 3D列印基地站** (Kaohsiung, Taipei and Taichung stores, plus 3DPBASE x Sunfar 3C and x Straight A branches), **3DMart TW**, and **Kiden design**. Kiden's website sells Raise3D, Polymaker and BASF filament, not Bambu (R).
- **No Bambu-run Shopee Mall shop was found.** 3DPBASE sells on Shopee (shop 13213275) and has a momo store (R).
- **PChome 24h:** no results for 拓竹 PETG (R).

**NT$ per 1 kg, as seen 2026-12-12** (R unless noted). "x/y in stock" counts colour variants in stock.

| Filament | 3DPBASE web, refill / with spool | 3DPBASE Shopee / momo | 3DMart | Other Shopee sellers (lowest seen) | Bambu Asia, converted (sale) |
|---|---|---|---|---|---|
| **PETG Basic** | **300** (9/13 in stock) / 350 (8/13) | Shopee 330–385, in stock; momo from 330 | 350; "PETG series", spool not stated (6/6 in stock) | 320 (萊凡斯), 330, 359 (parallel import) | 463 / 562. At 10+ rolls: 254 |
| PETG Matte | — / 400 (2/8) | momo 440 | — | 311, 368 | 463 / 562 |
| PETG Translucent | 380 / 480 (9/9) | Shopee 415 | 450 (likely; listed as clear/green in the PETG series, E) | 415 | 529 / 628 |
| PETG HF | 380 (0/14) / 480 (1/9) | — | 450 (out of stock) | 575 | Redirects to PETG Matte |
| **PETG-CF** | **500** (0/1) / 600 (1/6) | — | **620** (black, in stock) | — | 1,058 |
| **TPU 95A HF** | — / **900** (5/6) | Shopee 990 | 950 (2/2) | 990 | 833 (sale) |
| **TPU for AMS** | not listed | Shopee 1,320 | not listed | **950** (parallel import), 1,050, 1,180 | from 694 (sale) |
| ABS-GF | — / 700 (6/8) | Shopee 770 | 700 (2/2) | 770 | 595 (sale) |
| ASA | — / 620 (4/6) | — | 650 (2/2) | — | 595 (sale) |
| PC | — / 900 (4/4) | — | 900 (3/3) | — | 793 (sale) |
| PET-CF | — / 750 (out of stock) | — | 780 (in stock) | — | from 893 (sale) |
| PAHT-CF | 1,000–1,900 (variant size not shown) | Shopee 1,100 | 1,090 | — | from 992 (sale) |
| PPA-CF | 2,500 (out of stock) | Shopee 2,750 | 2,500 | — | 2,976 (sale) |

**Shipping**
- **3DMart:** free on orders of NT$4,000 or more (site banner, R).
- **3DPBASE:** convenience-store pickup up to 5 kg per order at FamilyMart / Hi-Life, or 10 kg at 7-ELEVEN. The fee is not shown on the product page (R).
- **3DPBASE on Shopee:** shipping "from NT$0", delivery 15–17 Dec (R).
- **Shopee "other sellers" prices are listing "from" prices.** Spool vs refill was not checked per listing.

**Cheapest source per recommended filament**
- **PETG Basic:** 3DPBASE web **NT$300 refill** (needs a Bambu reusable spool) or **NT$350 with spool**. The Bambu Asia store is dearer per roll unless you buy 10 or more.
- **TPU 95A HF** (separate skin, or the H2D right nozzle):
  - Bambu Asia sale, about NT$833, with free shipping only above US$49.
  - Locally: 3DPBASE web **NT$900**.
- **TPU for AMS** (single-nozzle co-print):
  - Bambu Asia sale, from about NT$694.
  - Locally: a Shopee parallel import at NT$950 (no local warranty), or authorised 3DPBASE Shopee at NT$1,320.
- **PETG-CF** (stiff option): 3DPBASE NT$500 refill (out of stock) or 600 with spool (1 colour), or 3DMart NT$620 (black in stock).

### Still not verified (this pass)

- A measured 2.4 GHz loss for Bambu PETG-CF. Only XT-CF20 and a PLA-CF were found (section 4).
- The PETG-CF refill vs spool price on the Asia store. Both options were listed, but the price stayed at US$31.99.
- Separate refill and spool prices for TPU for AMS. The store showed only a "from" price.
- Whether 3DMart's PETG prices include a spool.
- 3DPBASE's convenience-store shipping fee.
- The real filament-change time and purge mass per swap on the user's printer. The 30–45 h figure is E.
- Whether the grip (about 184 mm) fits the A1 mini's 180 mm Z axis. Check the CAD.

### Sources for this section

- Bambu filament comparison guide (moduli, HDT, AMS, nozzle, drying): https://bambulab.com/en/filament/guide (R)
- Bambu Asia store product pages (price, type, "Cautions for Use"), at `https://asia.store.bambulab.com/en/products/<slug>` (R). Slugs: `petg-basic`, `petg-matte` (`petg-hf` redirects there), `petg-translucent`, `petg-cf`, `pet-cf`, `tpu-95a-hf`, `tpu-for-ams`, `asa-filament`, `pc-filament`, `paht-cf`, `ppa-cf`, `abs-gf`.
- Bambu TDS PDFs (R):
  - ASA V3.0: https://store.bblcdn.com/ad7b08230c164e72856cffbe06bb7dc9.pdf
  - PC V2.0: https://store.bblcdn.com/a52afdccddfd448583d119587122c8c5.pdf
  - PETG Translucent V1.0: https://store.bblcdn.com/s1/default/338c9cd853fd44d9b6ed354a49048e72/Bambu_PETG_Translucent_Technical_Data_Sheet.pdf
  - PETG-CF V3.0: https://store.bblcdn.com/626e4f424bf345ae965ad0ddfcaf2459.pdf
  - PET-CF V3.0: https://store.bblcdn.com/9690d6226f024acab2ba0dd52dabb654.pdf
  - TPU 95A HF V1.0: https://store.bblcdn.com/58df32731eab4c90a7dac9b12e13ba88.pdf
  - TPU for AMS V1.0: https://store.bblcdn.com/s5/default/0a98353dce6d486ca848b21d2b19a207.pdf
  - PAHT-CF V3.0: https://store.bblcdn.com/7166b20bc68f4c87b32c972b856eeb4b.pdf
  - PPA-CF V1.0: https://store.bblcdn.com/05b0e4ca5ee14a4cb378cfa48df24f91.pdf
  - ABS-GF V1.0: https://store.bblcdn.com/69f0758087c943f8a0a87bffa6dc901b.pdf
- Bambu wiki, Mixed Filament Type Printing Guide (adhesion table, temperature groups): https://wiki.bambulab.com/en/filament-acc/filament/h2d-filament-config-limit (R)
- Bambu wiki, H2D Soft and Hard Filament Multi-Material Printing Guide: https://wiki.bambulab.com/en/h2/manual/soft-and-hard-filament-multi-material-printing-guide (R)
- Bambu authorised resellers, Taiwan: https://bambulab.com/en/dealer?region=tw (R)
- 3DPBASE (prices and stock via the site's public store API), for example https://www.3dpbase.com/shop/bambu-petg-basic/ , `/shop/bambu-tpu-95a-hf/` , `/shop/bambu-abs-gf/` (R)
- 3DMart TW product list, for example https://3dmart.com.tw/products/bambu-lab-petg-filament-series , `/products/bambu-lab-tpu-95a-hf-series` , `/products/bambu-lab-petg-cf-filament-black` (R)
- Shopee TW: 3DPBASE PETG Basic https://shopee.tw/product/13213275/57460337134 . Searches for "bambu lab petg", "bambu tpu for ams", "bambu abs-gf" and "bambu petg-cf" at https://shopee.tw/search?keyword=… (R, listing "from" prices)
- momo and PChome 24h searches for 拓竹 PETG (R)
- Harmon, Khilkevich, Donnell, "High Permittivity Anisotropic 3D Printed Material" (XT-CF20): https://par.nsf.gov/servlets/purl/10393341 (R)
- Cavity-perturbation permittivity of printed filaments at about 3.5 GHz: https://scielo.br/j/jmoea/a/LfyhQSc9nZZzpRwtYbKCTNs/?lang=en (R)
- External spool and AMS can't be mixed on a single-nozzle printer: https://forum.bambulab.com/t/printing-tpu-with-ams/5005?page=2 (S)
- P2S hardened stock nozzle: https://wiki.bambulab.com/en/p2s/manual/p2s-faq (S)
- A1 mini 180 mm build volume and stainless nozzle; H2D hardened nozzle: https://bambulab.com/en/a1-mini/tech-specs , https://bambulab.com/en-us/h2d/tech-specs (S)

## What we could not verify

- The Bambu standard ASA and PC TDS PDFs; their values are search snippets or store pages (S).
- Whether the Bambu Asia MSRP is the refill or the with-spool price.
- The spool size behind the Shopee PAHT-CF and PA6-GF "from" prices.
- A measured 2.4 GHz loss for PETG-CF or PLA-CF.
- A PETG-GF filament with a published bending modulus.
- Taobao prices.

## Sources

Manufacturer TDS (Q unless marked):
- Bambu PLA Basic V2.0: https://cdn.shopify.com/s/files/1/0380/5149/files/Bambu_PLA_Basic_Technical_Data_Sheet.pdf
- Bambu PLA Tough V3.0: https://cdn.shopify.com/s/files/1/0645/5876/0155/files/Bambu_PLA_Tough_Technical_Data_Sheet.pdf
- Bambu PLA-CF V2.0: https://cdn.shopify.com/s/files/1/0380/5149/files/Bambu_PLA-CF_Technical_Data_Sheet.pdf
- Bambu PETG HF V1.0: https://cdn.shopify.com/s/files/1/0584/7236/6216/files/Bambu_PETG_HF_Technical_Data_Sheet.pdf
- Bambu PETG Basic V3.0: https://store.bblcdn.com/s7/default/696ec1d873084d049c735f3defc4610c/Bambu_PETG_Basic_Technical_Data_Sheet.pdf
- Bambu PETG-CF V2.0: https://cdn.shopify.com/s/files/1/0380/5149/files/Bambu_PETG-CF_Technical_Data_Sheet.pdf
- Bambu ABS V3.0: https://store.bblcdn.com/s7/default/23b4cf2b83d5470bb96d19970b5f3ae8/Bambu_ABS_Technical_Data_Sheet_V3.pdf
- Bambu ASA-CF V1.0: https://store.bblcdn.com/s7/default/44b0a48ab1d84e819647c980eb179ae9/Bambus_ASA-CF_Technical_Data_Sheet.pdf
- Bambu PET-CF V3.0: https://cdn.shopify.com/s/files/1/0224/5205/files/Bambu_PET-CF_Technical_Data_Sheet.pdf
- Bambu PAHT-CF V2.0: https://cdn.shopify.com/s/files/1/0380/5149/files/Bambu_PAHT-CF_Technical_Data_Sheet.pdf
- Bambu ASA (S): https://eu.store.bambulab.com/en-lu/products/asa-filament and mirror https://polyalkemi.no/wp-content/uploads/2024/01/Bambu_ASA_Technical_Data_Sheet.pdf
- Bambu PC (S): https://asia.store.bambulab.com/en/products/pc-filament
- Polymaker PolyLite ASA V5.4: https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/abs-asa/polylite-tm-asa
- Polymaker PolyMax PC V5.5: https://polymaker.com/wp-content/uploads/TDS_Polymaker_PolyMax-PC_V5.5_2026-01-05_EN.pdf
- Polymaker PolyMide PA6-GF V5.1: https://cdn.shopify.com/s/files/1/0548/7299/7945/files/PolyMide_PA6_GF_TDS_V5.1.pdf
- Polymaker Fiberon PET-GF15: https://fiberon.polymaker.com/product/pet-gf15/

Prices and printing requirements:
- Bambu Lab Asia store, product pages `pla-basic-filament`, `pla-tough-upgrade`, `petg-hf`, `petg-basic`, `petg-cf`, `pla-cf`, `abs-filament`, `asa-filament`, `asa-cf`, `pc-filament`, `pet-cf`, `paht-cf`, `pa6-gf`, `pps-cf`, `tpu-for-ams` under https://asia.store.bambulab.com/products/ (Q, 2026-12-12)
- Shopee TW searches for PLA, PETG, PETG-CF, PLA-CF, ASA, PC, PA-CF, PETG-GF and TPU 95A, at https://shopee.tw/search?keyword=… (Q, 2026-12-12)
- Hardened nozzle for CF: https://asia.store.bambulab.com/en/products/petg-cf (S); A1 stock nozzle "not recommended" for CF/GF: https://forum.bambulab.com/t/a1-with-hardened-steel-nozzle-petg-cf-able/28547 (S)
- TPU for AMS is 68D: https://bambulab.com/fr/filament/tpu-for-ams (S)

RF:
- Aisler community, "Co-design of PCB antennas and 3D-printed enclosures": https://community.aisler.net/t/co-design-of-pcb-antennas-and-3d-printed-enclosures-practical-rf-insights/5518 (informal tests)
- Hackaday, XT-CF20 review (surface resistivity): https://hackaday.com/2016/09/07/3d-printering-xt-cf20-carbon-fiber-filament-review/
- Prusament PETG ESD (CNT-based, resistance values): https://www.prusa3d.com/product/prusament-petg-esd-black-1kg/ (S)
- XT-CF20 anisotropic permittivity: https://par.nsf.gov/servlets/purl/10393341 (S)
