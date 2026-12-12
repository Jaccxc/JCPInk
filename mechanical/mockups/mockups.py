"""Ergonomic A/B dummies for the 7.8" reader: flat slab vs. asymmetric grip.

Not real enclosures: solid printed bodies with ballast pockets, so both can be
weighted to the same target mass and compared in hand (see README.md).

Run:  python mockups.py   -> out/flat.stl, out/grip.stl, out/*.step
Axes: X = width (left->right, keys/grip on the right), Y = height, Z = thickness.
Front (screen) face is z = 0, back is +z.
"""
from pathlib import Path

from build123d import (Box, Polyline, Pos, RectangleRounded, export_step,
                       export_stl, extrude, make_face)

# Panel: ED078KC1 127.6 x 173.8 mm outline, 118.6 x 158.2 mm active area (ENLCD datasheet copy)
PANEL_W, PANEL_H = 127.6, 173.8
ACTIVE_W, ACTIVE_H = 118.6, 158.2
MARGIN_L, MARGIN_TB = 4.0, 5.0
H = PANEL_H + 2 * MARGIN_TB
CORNER_R = 8.0
FRONT_SKIN = 1.6          # solid material kept in front of ballast pockets
KEY = (8.0, 22.0, 0.8)    # page-turn key bump (w, h, height)
OUT = Path(__file__).parent / "out"


def body(profile_xz, width, thickness):
    """Extrude an XZ cross-section along Y, then round the outline corners."""
    slab = extrude(make_face(Polyline(*[(x, 0, z) for x, z in profile_xz], close=True)), amount=H, dir=(0, 1, 0))
    outline = extrude(Pos(width / 2, H / 2) * RectangleRounded(width, H, CORNER_R), amount=thickness)
    return slab & outline


def finish(part, width, keys_x, pockets, back_z):
    # shallow recess marking the active area
    panel_cx = MARGIN_L + PANEL_W / 2
    part -= Pos(panel_cx, H / 2, 0.2) * Box(ACTIVE_W, ACTIVE_H, 0.4)
    # Prev / Next key bumps on the front face
    for dy in (-18, 18):
        part += Pos(keys_x, H / 2 + dy, -KEY[2] / 2) * Box(*KEY)
    # ballast pockets open on the back: (cx, cy, w, h)
    depth = back_z - FRONT_SKIN
    for cx, cy, w, h in pockets:
        part -= Pos(cx, cy, FRONT_SKIN + depth / 2 + 0.01) * Box(w, h, depth + 0.02)
    return part


def flat(t=7.0, key_strip=20.0):
    w = MARGIN_L + PANEL_W + key_strip
    part = body([(0, 0), (w, 0), (w, t), (0, t)], w, t)
    pockets = [
        (MARGIN_L + PANEL_W / 2, 70, 60, 80),     # battery behind the lower panel half
        (w - key_strip / 2, H / 2, 12, 60),       # PCB / keys strip
    ]
    return finish(part, w, w - key_strip / 2, pockets, t), w


def grip(t_thin=4.5, t_grip=10.0, grip_w=30.0, ramp=8.0):
    w = MARGIN_L + PANEL_W + grip_w
    x0 = w - grip_w                                # where the grip starts
    prof = [(0, 0), (w, 0), (w, t_grip - 3), (w - 3, t_grip),   # chamfered outer back edge
            (x0 + ramp, t_grip), (x0, t_thin), (0, t_thin)]
    part = body(prof, w, t_grip)
    gx = x0 + ramp + (grip_w - ramp - 3) / 2       # centre of the full-thickness grip
    gw = grip_w - ramp - 3 - 3                     # pocket width, 1.5 mm walls
    pockets = [(gx, 115, gw, 90), (gx, 40, gw, 50)]   # battery (upper), PCB (lower)
    # pockets only in the thick grip: cut depth relative to the grip back face
    return finish(part, w, gx, pockets, t_grip), w


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, (part, w) in {"flat": flat(), "grip": grip()}.items():
        bb = part.bounding_box()
        vol_cm3 = part.volume / 1000
        assert abs(bb.size.X - w) < 0.01 and abs(bb.size.Y - H) < 0.01, bb
        export_stl(part, str(OUT / f"{name}.stl"))
        export_step(part, str(OUT / f"{name}.step"))
        print(f"{name}: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm, solid volume {vol_cm3:.0f} cm3")
