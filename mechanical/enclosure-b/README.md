# Concept B enclosure: v0.1 fit prototype

Parametric build123d model of concept B, the asymmetric right-hand grip. It follows the design canvas "JCPInk 外觀概念 v0.1": the B drawings, the stack-up and the parts split.

**Change from the canvas:** the page keys are Kobo-style raised bars: 7 × 22 mm, 1.2 mm proud of the front face, with a rounded top edge. They stay at mid-height, centred on y 92, with key centres at y 78 and 106 and a 6 mm gap between them. The IMU flips the UI for left-hand use, so the device stays the same after a 180° turn. (A version with the keys 1/3 from the bottom was tried and dropped on 2026-12-12.)

**Second change:** the back is printed, not aluminium (user decision, 2026-12-12). It is a 1.4 mm PETG plate with about the bending stiffness of the canvas's 0.4 mm aluminium. The reading area is 6.0 mm thick instead of 5.0, and the enclosure weighs about 16 g more.

**Third change:** the grip is 12.5 mm thick instead of 11 (user decision, 2026-12-12), so it takes a real 4.0 × 25 × 130 mm cell. The TPU skin is printed flat and glued on, because the user's printer has a single nozzle with an AMS.

```
python enclosure_b.py      # writes out/, prints interference check and mass
```

Axes follow the drawing:
- X runs right from the front-left edge.
- Y runs down from the top edge.
- Z runs into the device; the front face is z = 0.

## Parts

| File | Qty | Material | Print orientation | Mass |
|---|---|---|---|---|
| `front_frame.stl` | 1 | PETG Basic (matte if possible). PETG-CF is stiffer but must stay ≥ 10 mm from the antenna, which sits under this frame in concept B ([print-materials](../../docs/research/print-materials.md)) | Front face down on a smooth or textured PEI plate. No supports: the 0.8 mm lip is the first layers. | 22.8 g |
| `grip_cover_petg.stl` | 1 | PETG Basic | Upright, long edge along Z. The top end wall bridges about 25 mm. | ≈ 13 g |
| `grip_skin_tpu_flat.stl` | 1 | TPU 95A HF from the external spool (it can't go through the AMS) | Flat on the bed, 0.6 mm thick (3 layers). Glue it into the 0.6 mm recess of the core, starting at the tongue edge (X = 0 in the file) and wrapping around to the outer side. Use flexible CA or contact cement (not tested). The grip surface is a straight extrusion along Y, so the strip unrolls exactly | ≈ 1 g |
| `key_cap.stl` | 2 | PETG | Flange on the bed, rounded bar up. The same cap fits both keys. | <1 g |
| `small_cap.stl` | 2 | PETG | Face up | <1 g |
| `back_plate.stl` | 1 | PETG, 100 % solid (1.4 mm is all perimeters and top/bottom layers) | Outer face down on a textured PEI plate. Glue it to the frame ledge all round so the two act as one stiff section. | 39.9 g |

**Mass:** about 78 g, all printed (frame 22.8, grip cover with skin 14.3, back 39.9). The canvas estimated 60 g with an aluminium back.

**Other outputs:**
- `assembly.step` has everything in place.
- The `_dummy_*.stl` files are the panel, board, battery and back plate, used for checks and renders.

**Hardware:** 2 × M2 × 6 self-tapping screws, one through each grip end face into the front frame. Use a nylon screw at the top end: it sits about 8 mm from the ESP32 antenna.

## Interior (layout v2, 2026-12-12)

Drawing: `renders/interior.png` (`python interior_drawing.py`). All parts below are dummies in `enclosure_b.py` and pass the interference check.

| Part | Where | Notes |
|---|---|---|
| Mainboard | x 135–160, y 2–182, z 3.7–4.5 (0.8 mm) | Corners follow the R13 outline. Cutout for the mid-mount USB-C |
| Front-side parts | z 1.2–3.7 | At most **2.5 mm** tall: page-key switches (1.7 mm, under the bars at y 78 / 106), side switches, PMIC, FH12 |
| ESP32-S3-WROOM-1 | Back side, x 135.5–153.5, y 2.3–27.8 | 3.1 mm tall. Antenna end at the board's top edge. Shifted left so it clears the R13 corner |
| Battery | Back side, x 133.9–158.9, y 30–160, z 4.8–8.8 | **4025130 LiPo**: 4.0 × 25 × 130 mm, 1500 mAh listed (`docs/research/battery.md`). 0.87 mm clearance to the cover. 14 mm of spare length in case the 130 mm excludes the protection board |
| Power key | Outer side, y 20 | Side-push switch on the board edge. Moved from the top end: the module and antenna now sit there |
| Menu key | Outer side, y 92 | Side-push switch |
| USB-C | Bottom end, x 144, centred on the board plane (z 4.1) | Mid-mount receptacle |
| 40P panel connector (FH12-40S) | Front side, x 135–140.5, y 148–173.6 | The FFC enters from the panel side (−x) |
| Screw bosses | End under the board (z ≤ 3.6) | |

**Why the module sits at the top end:** the WROOM module is 3.1 mm tall. It fits on neither side of the board where the battery is: the front side has 2.5 mm, the back side 0.3 mm. So the battery starts below the module.

## Checked

- **Outline:** 162 × 184 mm. Reading area 6.0 mm thick, grip 12.5 mm (asserted in the script).
- **Interference:** none between the printed parts, the panel envelope (3.5 mm reserved), the back plate, the board and the battery.

Renders are in `renders/`.

## Differences from the canvas, and why

1. **Raised bar keys:** user request, Kobo style. They replace the canvas's 10 × 16 near-flush keys and their end ridges. Each bar has one switch under its centre, so pressing an end tilts it a little inside the 0.15 mm clearance.
2. **Grip 12.5 mm and a reshaped back:** at the canvas's 11 mm the widest cell that fits is about 22 mm, but long retail cells are 25 mm wide (`docs/research/battery.md`). The user chose a thicker grip. Thickness alone left only 0.15 mm around a 25 mm cell. So the ramp top also moves 2 mm toward the screen and the back's outer corner is a little squarer. The outline stays 162 × 184.
3. **Locating mark between the keys:** a 0.4 mm groove instead of a raised ridge. The frame prints face down, so a raised ridge on the front face can't be printed.
4. **End screws at x 152, not 156:** the R13 corner starts at x 149, so at x 156 the screw head would sit on the curve.
5. **Cover tabs only locate:** the 1.0 mm tabs sit in slots in the 1.4 mm back plate and stop the cover sliding. The two end screws and tape on the tongue hold the cover on.
6. **Printed back, reading area 6.0 mm:** user decision, see the top of this file. Stack: lip 0.8 + panel 3.5 + gap 0.3 + back 1.4. Its ramp starts 1 mm higher.
7. **Power key on the outer side (y 20), not the top end:** see Interior.
8. **TPU skin printed flat and glued:** the user's printer is single-nozzle with an AMS, and TPU 95A HF can't go through the AMS. The skin covers the outer face only, so the tongue tip and the bottom 0.6 mm of the outer side are PETG.

## Open until parts arrive

- **Panel stack thickness:** 3.5 mm is reserved. Measure the EC078KH7 and update `PANEL_STACK`.
- **FPC tail positions:** the notch is at x 28–102 on the bottom edge. The KH7 has three tails: main, front light and touch. A jumper FFC from the tail to the board connector has to pass behind the panel, where the gap is 0.3 mm, then drop about 2 mm into the FH12 at x 133–135. Measure the tail length and stiffener before routing the board.
- **Battery:** check the real 4025130: whether 130 mm includes the protection board, and its lead exit. Pouch cells swell with age, and there is about 2 mm above it.
- **Key switch:** height and actuator position (EVQ-P7 class) set the flange and nub dimensions.
