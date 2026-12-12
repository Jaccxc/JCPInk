# JCPInk mainboard V1

The single board for the JCPInk 7.8" e-reader, sized to the grip of enclosure B (interior layout v3).
It drives the panel with the EPDiy V7 circuit (ESP32-S3 + TPS651851), so stock EPDiy firmware with
`epd_board_v7` runs on it unchanged.

> **The panel pinout is not verified.** The 40-pin connector follows ED078KC1 / EPDiy V7. Nobody has
> confirmed that EC078KH7 uses the same map ([panels.md §3](../../docs/research/panels.md), §9).
> Meter the KH7 tail against an ED078KC1 before you power a KH7 from this board.

## Files

| Path | What |
|---|---|
| `mainboard-v1.kicad_pro/.kicad_sch/.kicad_pcb` | KiCad 10 project. ERC and DRC (all severities, with schematic parity) are clean: 0 violations, 0 unconnected. `lib_footprint_mismatch` is off because the build trims footprint silk that crosses the board edge |
| `mainboard-v1.kicad_dru` | One custom rule: the USB-C shell slots sit on the notch edge, as in the HCTL land pattern |
| `JCPInk.pretty`, `JCPInk.kicad_sym` | Project libraries (stock KiCad footprints copied in, five drawn from datasheets) |
| `jlcpcb/` | Gerber + drill zip, `BOM.csv`, `CPL.csv` for JLCPCB PCBA |
| `scripts/` | The generators. Everything above is built from `scripts/design.py` |
| `render.png` | KiCad 3D render, back (top row) and front |

Rebuild everything:

```powershell
cd hardware/mainboard-v1/scripts
python design.py; python make_lib.py; python gen_sch.py
D:/Apps/KiCad/bin/kicad-cli.exe sch erc ../mainboard-v1.kicad_sch
D:/Apps/KiCad/bin/kicad-cli.exe sch export netlist --format kicadxml -o ../mainboard-v1.xml ../mainboard-v1.kicad_sch
D:/Apps/KiCad/bin/python.exe gen_pcb.py place
python route.py                  # about 6 min; if it reports open nets: python route.py --repair NET...
D:/Apps/KiCad/bin/python.exe gen_pcb.py finish
D:/Apps/KiCad/bin/kicad-cli.exe pcb drc --schematic-parity ../mainboard-v1.kicad_pcb
python fab.py
```

`route.py` is a small grid router written for this board (A* on a 0.05 mm grid, F/In2/B for tracks,
In1 a solid GND plane). It enforces clearance by construction; KiCad DRC then checks the result.
Three things are laid out by rule before the search starts:

- **Panel bus.** The module's pin order already matches the FH12 order, so the 19 data and clock lines run
  as fixed lanes (0.15 mm at 0.32 mm pitch) on In2 down a via-free corridor along the left edge
  (x 135.35–141.1), turn in a staircase under the module, and end on staggered vias right of the FH12 pads.
  No front parts sit in the corridor.
- **Fine-pitch escape.** Each 0.4 mm pin of the TPS651851 and BQ25185 leaves on a ray from the IC centre to its
  own via (two alternating radii), so no track can wall a pin in. The module, FH12 and USB-C pins get
  stub-and-via fan-outs too.
- **Escape rings.** Other nets pay extra near fine-pitch ICs and put no vias there.
- **GND vias.** Right after the bus, every GND pad gets its own via into the In1 plane, before any signal is routed.

The search runs on a 0.2 mm coarse map first; its cost-to-goal steers the fine A*, and a net that still fails rips
up the nets lying on its coarse path. Fan-out vias and stubs no route used are pruned before export.

The tracks are functional, not pretty: open the board in KiCad and clean up by hand if you like.

## Board

| Item | Value |
|---|---|
| Outline | x 135–160, y 2–182 (device coordinates, mm), right corners R11.6 about (149, 13) and (149, 171), USB-C notch x 139.38–148.62 from y 176.1 |
| Stackup | 4 layers, 0.8 mm. F.Cu and B.Cu signal + GND pour, In1 solid GND, In2 signal + GND pour |
| Rules | 0.15 mm track / 0.15 mm clearance, via 0.3 / 0.5 mm, 0.2 mm copper to edge |
| Front (F, screen side, z 1.2–3.7) | Everything except the three parts below. Tallest: FH12 2.0 mm, FNR4018 inductors 1.8 mm |
| Back (B, battery side) | ESP32-S3 module (x 135.5–153.5, y 2.3–27.8), USB-C (mid-mount, centred on the board plane), cell lead pads at y 163.5–172.5. No other parts behind the battery |
| Antenna | No copper on any layer above y 9.0 (module antenna end) |

Coordinates are the enclosure's: KiCad X/Y = device X/Y, F.Cu faces the screen.

### Placement against enclosure B (layout v3)

| Part | Where | Source |
|---|---|---|
| ESP32-S3-WROOM-1 (U1), back | centre (144.5, 15.05), antenna at the top | `MODULE` |
| Page keys TS-1187A (SW3, SW4), front | (146, 78), (146, 106). Body top z 2.2, nub tip z 2.0 | `KEY_CX`, `KEY_YS` |
| Power, menu EVQ-P7A side push (SW1, SW2), front | (158.25, 20), (158.25, 92), actuator +x | `POWER_Y`, menu y 92 |
| Panel FH12-40S (J2), front | body x 135–140.5, y 148–173.6, FFC from −x | `fh12` dummy |
| USB-C (J1), back | x 144, front at y 182.65 | `USB_X`, `usb_c` dummy |
| Cell pads (BT1), back | (153, 168): + at y 165.5, − at y 170.5 | strip y 162–174 |

Not in the enclosure model yet (needs a change there, owned by the enclosure work):

- **microSD (J4)** sits on the front at x 146.9–160, y 30.6–44.4, card entry through the **right side wall** at y ≈ 32–43. The wall needs a slot.
- **Front-light connector (J3, FH34SRJ-6S)** at x 135–139.5, y 140.2–145.8, FFC from −x.

## Circuit

| Block | Parts | Notes |
|---|---|---|
| MCU | ESP32-S3-WROOM-1-N16R8 | EPDiy V7 GPIO map. Native USB on IO19/20. No 32 kHz crystal (IO15/16 are panel data) |
| Panel PMIC | TPS651851 + V7 passives | V7 circuit. VGL/VGH feedback 51k/47k (Basic) instead of V7's 52.3k/47.5k: VGL ≈ −20.5 V, VGH ≈ +22.3 V |
| IO expander | PCA9535 at 0x20 | Port 1 = V7 map (OE, MODE, PWRUP, VCOM_CTRL, WAKEUP, PWRGOOD, INT). Port 0 = ours: keys UP/DOWN/MENU, SD_EN, charger STAT1/2, VBUS detect, fuel-gauge alert. EPDiy only drives port 1 |
| Charger | BQ25185, ISET 390 Ω → 0.77 A, ILIM 1.1 A, 4.2 V | Power path: SYS (VSYS) feeds everything. TS fixed 10 kΩ (no NTC in the 4025130 cell) |
| Fuel gauge | MAX17048 at 0x36 | ALRT to PCA9535 IO0_7 |
| 3V3 | RT9080-33 LDO from VSYS | 600 mA, low Iq; dropout limits 3V3 below about VSYS 3.5 V |
| Front light | 2 × RY3730 boost, 22 Ω sense → 11 mA per string | PWM on IO46 (warm) and IO3 (cold), 100 k pull-downs keep them off at boot |
| IMU | LIS2DW12 at 0x19 | INT1 to IO1 (tap / wake) |
| microSD | Molex 104031-0811 + SY6280 load switch | 1-bit SD: CLK IO43, CMD IO44, D0 IO2. D1–D3 pulled up. Switch enable on PCA9535 IO0_3 |
| Keys | POWER on IO0 (BOOT strap), others on the PCA9535 | Holding POWER while resetting enters download mode (that is also the way to flash a bricked board) |
| USB | HCTL mid-mount USB-C, 5.1 k CC, USBLC6-2SC6 | |

I²C (IO39 SDA, IO40 SCL, 4.7 k): PCA9535 0x20, TPS651851 0x68, MAX17048 0x36, LIS2DW12 0x19.

## Risks and open points

Ranked, most serious first.

1. **KH7 panel pinout is unverified.** The FH12 follows the ED078KC1 / EPDiy V7 map (VGL 1, VGH 3, VDD 5/11/34,
   MODE 6, CKV 7, SPV 8, VSS 9/12/22, VCOM 10, XCL 13, D0–D15 14–21/23–30, XSTL 31, XLE 32, XOE 33, VPOS 36,
   VNEG 38). If the KH7 differs, the board can put ±15–22 V on logic pins. Do [panels.md §9](../../docs/research/panels.md)
   (continuity and diode tables against an ED078KC1) before the first power-on with a KH7. Use an ED078KC1 for bring-up.
2. **Front-light pinout is a guess.** J3 is a 6-pin FH34SRJ wired like v7-kaleido (1, 2 warm anode; 3 cold anode;
   4 cold cathode; 5, 6 warm cathode). The KH7 front-light tail is unknown (other Kaleido panels use 8 pins).
   Test pads TP10–TP13 carry the four string nodes so a jumper FFC or wires can adapt it.
3. **Gate rails.** VGH ≈ +22.3 V / VGL ≈ −20.5 V as on V7. KC2 asks for +25 / −23 V; the KH7 value is unknown.
   Change R37/R38 and R34/R35 once the datasheet value is known.
4. **USB-C notch.** The mid-mount needs the notch milled exactly: 9.24 mm wide, inner edge at y 176.1, with 0.5 mm
   T-bone reliefs in the inner corners for the 1 mm router bit. The shell's rear slot pads touch the notch wall, as in
   the HCTL land pattern (custom DRC rule). Check the JLC preview of the outline before paying.
5. **POWER key on GPIO0.** Holding POWER while the chip resets selects download mode. Normal wake from deep sleep is
   not affected (straps are sampled only at reset). Keep a firmware long-press reset in mind.
6. **SD clock on GPIO43 (U0TXD).** The ROM prints a boot log on it. The card is unpowered then (SY6280 off by its
   100 k pull-down), and 10 k pull-ups go to the switched SD rail, so nothing back-powers the card.
7. **No EPD load switch.** The TPS651851 stays on VSYS and sleeps at about 3.5 µA. Cutting its supply would clamp
   the shared I²C bus.
8. **Charger heat.** 0.77 A charge from 5 V drops about 1 W in the BQ25185 at low cell voltage. The part folds back
   thermally; it sits on the GND plane with a stub via per GND pin.
9. **Antenna.** The module's antenna end sits inside a plastic grip with no copper below it on any layer, but there
   is no ground clearance beyond the board edge. Expect reduced Wi-Fi range; BLE should be fine.
10. **microSD slot** needs a cut in the enclosure side wall (see Placement).
11. **TPS651851 layout is looser than V7.** The 0.4 mm pins escape through a via each, so the passives sit in a ring
    4–15 mm out (feedback dividers closest). Charge-pump and gate-rail loops are longer than on V7; check VGH/VGL
    ripple at bring-up.
12. **Tracks are machine-routed** on a grid: functional, DRC-clean, not tuned for EMI. The panel bus runs on In2
    between the In1 GND plane and the B.Cu GND pour. The TPS651851 switching nodes (VB_SW, VN_SW) go through one
    via each on the way to their inductors; V7 keeps them on the top layer.

## Licence and credit

The panel and PMIC section is derived from EPDiy V7 by Valentin Roland and contributors
(`vendor/epdiy-hardware-versions/epdiy-v7`, CC-BY-SA-4.0), including the TPS651851 footprint.
This board is released under the same licence.
