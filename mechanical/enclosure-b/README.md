# Concept B enclosure: v0.1 fit prototype

Parametric build123d model of concept B, the asymmetric right-hand grip. It follows the design canvas "JCPInk 外觀概念 v0.1": the B drawings, the stack-up and the parts split.

**Change from the canvas:** the page keys moved down. The user holds the reader from the bottom-right corner and turns pages with the right thumb, so the centre of the key pair is now 1/3 of the height up from the bottom, at y = 122.7 mm from the top edge. The canvas had it at mid-height, y = 92. Key centres are now y 109.7 and 135.7.

**Second change:** the back is printed, not aluminium (user decision, 2026-12-12). It is a 1.4 mm PETG plate with about the bending stiffness of the canvas's 0.4 mm aluminium. The reading area is 6.0 mm thick instead of 5.0, and the enclosure weighs about 16 g more.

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
| `front_frame.stl` | 1 | PETG, matte if possible. PETG-CF is stiffer but must stay ≥ 10 mm from the antenna, which sits under this frame in concept B ([print-materials](../../docs/research/print-materials.md)) | Front face down on a smooth or textured PEI plate. No supports: the 0.8 mm lip is the first layers. | 22.8 g |
| `grip_cover_petg.stl` + `grip_cover_tpu.stl` | 1 | Dual material: PETG core plus 0.6 mm TPU skin. Load both STLs as one object with two parts. | Upright, long edge along Z. The top end wall bridges about 25 mm. | 13.8 g |
| `key_cap.stl` | 2 | PETG | Ridge face up, flange on the bed. Fit the lower key turned 180°. | <1 g |
| `small_cap.stl` | 2 | PETG | Face up | <1 g |
| `back_plate.stl` | 1 | PETG, 100 % solid (1.4 mm is all perimeters and top/bottom layers) | Outer face down on a textured PEI plate. Glue it to the frame ledge all round so the two act as one stiff section. | 39.9 g |

**Mass:** about 78 g, all printed. The canvas estimated 60 g with an aluminium back.

**Other outputs:**
- `assembly.step` has everything in place.
- The `_dummy_*.stl` files are the panel, board, battery and back plate, used for checks and renders.

**Hardware:** 2 × M2 × 6 self-tapping screws, one through each grip end face into the front frame. Use nylon at the top end if the antenna needs it (keep-out r = 10 mm around x 147.5, y 12).

## Checked

- **Outline:** 162 × 184 mm. Reading area 6.0 mm thick, grip 11.0 mm (asserted in the script).
- **Interference:** none between the printed parts, the panel envelope (3.5 mm reserved), the back plate, the board and the battery.

Renders are in `renders/`.

## Differences from the canvas, and why

1. **Keys at 1/3 height:** user request.
   - The device is no longer the same after a 180° turn. In left-hand mode the keys sit 1/3 from the top.
   - The board has to reach y ≈ 153 to carry the key switches. The canvas's board is 25 × 120 and ends at y 128, so the board model is now 25 × 145. The alternative is to put the switches on a small flex.
2. **Battery at most 21 mm wide:** the canvas's 25 × 140 × 4.0 cell runs into the rounded grip back, about 230 mm³ of overlap. The widest 4 mm cell that fits is 21 mm. That is 84 % of the canvas volume and about 73 % of the original 3 × 60 × 90 cell. Either source a 21 mm cell or make the grip back flatter.
3. **Locating mark between the keys:** a 0.4 mm groove instead of a raised ridge. The frame prints face down, so a raised ridge on the front face can't be printed.
4. **End screws at x 152, not 156:** the R13 corner starts at x 149, so at x 156 the screw head would sit on the curve.
5. **Cover tabs only locate:** the 1.0 mm tabs sit in slots in the 1.4 mm back plate and stop the cover sliding. The two end screws and tape on the tongue hold the cover on.
6. **Printed back, reading area 6.0 mm:** user decision, see the top of this file. Stack: lip 0.8 + panel 3.5 + gap 0.3 + back 1.4. The grip stays 11.0 mm; its ramp starts 1 mm higher.

## Open until parts arrive

- **Panel stack thickness:** 3.5 mm is reserved. Measure the EC078KH7 and update `PANEL_STACK`.
- **FPC tail positions:** the notch is at x 28–102 on the bottom edge. The KH7 has three tails: main, front light and touch.
- **Key switch:** height and actuator position (EVQ-P7 class) set the flange and nub dimensions.
