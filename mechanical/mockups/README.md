# Ergonomic A/B mockups

Two dummies with the same 7.8" panel footprint, to decide **flat slab vs. asymmetric grip** by holding them, before any real enclosure work.

| | Flat slab (`out/flat.stl`) | Grip (`out/grip.stl`) |
|---|---|---|
| Outline | 151.6 × 183.8 mm | 161.6 × 183.8 mm |
| Thickness | 7.0 mm uniform | 4.5 mm reading area → 10 mm grip |
| Keys | 2 bumps on a 20 mm right strip | 2 bumps on a 30 mm right grip |
| Ballast pockets (back) | battery 60×80 mm behind lower panel, PCB 12×60 mm in key strip | battery 90 mm + PCB 50 mm, both inside the grip |

Regenerate / tweak: `python mockups.py` (needs `pip install build123d`). Parameters (thickness, grip width, ramp) are function arguments in `mockups.py`.

## Print

PLA/PETG, 0.2 mm layers, 3 walls, 4 top/bottom layers, 15 % infill, **screen face down** (flat on the bed, no supports needed). Expect ~65–75 g per body (estimated).

## Weight them the same

Target **190 g** total (estimate for a 7.8" B/W build with front light, 2000 mAh cell). Body mass stands in for panel + frame.

1. Weigh the printed body → `m0`.
2. Battery pocket: **40 g** ballast (coins, steel nuts, fishing weights). PCB pocket: **15 g**.
3. Remaining `190 − m0 − 55` g: tape flat ballast (coins) evenly over the back — this stands in for the panel/glass.
4. Tape over the pockets so nothing rattles. Re-weigh both; they should match within ±3 g.

## Test (both dummies, same day)

- Find the centre of gravity: balance on a pencil along X; record distance from the right edge.
- Grip torque estimate: τ = m · g · d, with d = distance from where your palm/fingers sit to the CG (e.g. 190 g at 70 mm ≈ 0.13 N·m; at 35 mm ≈ 0.065 N·m).
- Read one-handed for 30 min each (right hand, then flipped for left hand), lying down and sitting. Note fatigue, where your thumb lands vs. the key bumps, pocketability.
- Record results in `docs/research/mechanical.md` (create it), including both masses and CG positions.
