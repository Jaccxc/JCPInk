# Print materials for the enclosure

Status: research. Nothing has been ordered. Prices are a snapshot from **2026-12-12** and will drift. FX: 1 USD = 33.07 NTD (same as `components.md`).

Evidence tags: **Q** = read from the manufacturer's TDS PDF or a live page on 2026-12-12. **S** = search snippet or third-party copy, not opened. **E** = our estimate or calculation.

## Recommendation

| Role | Choice | Price vs PLA |
|---|---|---|
| **Primary** (front frame, grip-cover core, key caps) | **PETG**, matte if you can get it (Bambu PETG HF / PETG Basic / PETG Matte, or any good brand) | **0.9–1.1×** (Bambu Asia MSRP: PETG HF US$13.99, PETG Basic US$16.99 vs PLA Basic US$15.99; Shopee TW generic PETG NT$179–310 vs PLA NT$249–338) |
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
