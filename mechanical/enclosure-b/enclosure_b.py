"""Concept B (asymmetric right-hand grip) enclosure, v0.1 fit prototype.

Geometry follows the design canvas "JCPInk 外觀概念 v0.1" (B drawings, stack-up,
parts), with changes from the user (2026-12-12): Kobo-style raised bar keys at
mid-height (the IMU flips the UI for left-hand use, so the device stays
180-degree symmetric), and a printed PETG back instead of aluminium.

Axes are the drawing's: X right from the front-left edge, Y down from the top
edge, Z into the device (front face z = 0). Right-handed, so nothing is mirrored.

Run:  python enclosure_b.py   -> out/*.stl, out/*.step
"""
from pathlib import Path

from build123d import (Align, Bezier, Box, BuildSketch, Cylinder,
                       Line, Pos, Rectangle, RectangleRounded, Rot,
                       Axis, export_step, export_stl, extrude, fillet,
                       make_face, offset)

OUT = Path(__file__).parent / "out"

W, H = 162.0, 184.0
R_LEFT, R_RIGHT = 8.0, 13.0
PANEL = (5.4, 4.0, 127.6, 173.8)       # x, y, w, h  (EC078KH7 / ED078KC1 outline)
WINDOW = (9.5, 8.6, 119.4, 159.0)      # visible opening = active area + ~0.4/side
LIP, SKIN, T_READ, T_GRIP = 0.8, 1.2, 6.0, 11.0   # 6.0 = lip 0.8 + panel 3.5 + gap 0.3 + back 1.4
PANEL_STACK = 3.5                      # reserved until the KH7 stack is measured
BACK, BACK_X1 = 1.4, 126.0             # printed PETG back plate (user, 2026-12-12: no aluminium);
                                       # 1.4 mm PETG ~ bending stiffness of 0.4 mm Al
GRIP_X0 = 121.0                        # grip cover starts here (tongue over the plate)
CLR = 0.2                              # panel pocket clearance per side
FPC_X = (28.0, 102.0)                  # panel tails fold to the back here (unconfirmed)

KEY_CY = H / 2                         # key pair centre at mid-height: symmetric under a 180° turn
KEY_CX, KEY_PITCH = 146.0, 28.0
KEY_W, KEY_H, KEY_R, KEY_CLR = 7.0, 22.0, 3.4, 0.15   # Kobo-style bar, 6 mm gap between the two
KEY_PROUD = 1.2                        # bar stands this far proud of the front face
SMALL = (7.8, 2.4)                     # power / menu cap face
SCREW_X, SCREW_Z = 152.0, 2.2          # M2 self-tapping along Y, one per grip end; x 152 keeps the
                                       # head on the flat end face (R13 corner starts at x 149)
HOOK_YS = (26.0, 88.0, 150.0)          # cover tabs that locate in back-plate slots

PETG, TPU = 1.27, 1.21                 # g/cm3


def rect(x, y, w, h):
    return Pos(x + w / 2, y + h / 2) * Rectangle(w, h)


def rrect(x, y, w, h, r):
    return Pos(x + w / 2, y + h / 2) * RectangleRounded(w, h, r)


def slab(face, z0, z1):
    return Pos(0, 0, z0) * extrude(face, amount=z1 - z0)


def ybar(x, z, d, y0, y1):
    """Cylinder of diameter d along Y from y0 to y1, axis at (x, z)."""
    return Pos(x, (y0 + y1) / 2, z) * Rot(90, 0, 0) * Cylinder(d / 2, y1 - y0)


def outline():
    with BuildSketch() as s:
        Rectangle(W, H, align=(Align.MIN, Align.MIN))
        fillet(s.vertices().group_by(Axis.X)[0], R_LEFT)
        fillet(s.vertices().group_by(Axis.X)[-1], R_RIGHT)
    return s.sketch


O = outline()
PRISM = slab(O, -2, T_GRIP + 2)
KEY_YS = (KEY_CY - KEY_PITCH / 2, KEY_CY + KEY_PITCH / 2)
BACK_PLATE = offset(O, -(SKIN + 0.4)) & rect(-1, -1, BACK_X1 + 1, H + 2)
for hy in HOOK_YS:
    BACK_PLATE -= rect(121.4, hy, 1.2, 8.0)


def front_frame():
    inner = offset(O, -SKIN)
    read = rect(-1, -1, GRIP_X0 + 1, H + 2)
    plate_zone = rect(-1, -1, BACK_X1 + 1, H + 2)
    px, py, pw, ph = PANEL
    pocket = rect(px - CLR, py - CLR, pw + 2 * CLR, ph + 2 * CLR)
    part = slab(O, 0, SKIN)                                   # front skin
    part += slab((O - inner) & read, 0, T_READ)               # perimeter wall
    ledge = (inner & plate_zone) - pocket - rect(FPC_X[0], py + ph, FPC_X[1] - FPC_X[0], 10)
    part += slab(ledge, SKIN, T_READ - BACK)                    # glue land for the back plate
    part -= slab(pocket, LIP, T_GRIP + 1)
    part -= slab(rrect(*WINDOW, 1.2), -1, SKIN + 1)
    for ky in KEY_YS:
        part -= slab(rrect(KEY_CX - KEY_W / 2 - KEY_CLR, ky - KEY_H / 2 - KEY_CLR,
                           KEY_W + 2 * KEY_CLR, KEY_H + 2 * KEY_CLR, KEY_R + KEY_CLR), -1, SKIN + 1)
    # locating mark between the keys: a groove, since the face prints flat on the bed
    part -= slab(rect(KEY_CX - 3, KEY_CY - 0.6, 6, 1.2), -1, 0.4)
    for y0, y1 in ((SKIN, 7.5), (176.5, H - SKIN)):           # M2 screw blocks, under the USB board
        part += (Pos(SCREW_X, (y0 + y1) / 2, (SKIN + 3.9) / 2) * Box(6, y1 - y0, 3.9 - SKIN)) & slab(inner, 0, T_GRIP)
        part -= ybar(SCREW_X, SCREW_Z, 1.6, y0 - 0.1, y1 + 0.1)
    return part & PRISM


def P(x, z):
    return (x, 0, z)


OUTER = [Line(P(121, T_READ), P(122, T_READ + 0.8)), Line(P(122, T_READ + 0.8), P(124, T_READ + 0.8)),
         Bezier(P(124, T_READ + 0.8), P(130.5, T_READ + 0.8), P(134, 11), P(140, 11)),
         Line(P(140, 11), P(151, 11)),
         Bezier(P(151, 11), P(158, 11), P(162, 9.8), P(162, 4.5)),
         Line(P(162, 4.5), P(162, SKIN))]
INNER = [Line(P(162, SKIN), P(160.8, SKIN)), Line(P(160.8, SKIN), P(160.8, 4.5)),
         Bezier(P(160.8, 4.5), P(160.8, 8.6), P(157.6, 9.8), P(151, 9.8)),
         Line(P(151, 9.8), P(140.4, 9.8)),
         Bezier(P(140.4, 9.8), P(135.6, 9.8), P(132.6, T_READ), P(126, T_READ)),
         Line(P(126, T_READ), P(121, T_READ))]
SHELL = make_face(OUTER + INNER)                              # 1.2 mm cover section (XZ)
REGION = make_face([Line(P(121, SKIN), P(121, T_READ))] + OUTER + [Line(P(162, SKIN), P(121, SKIN))])
CORE = offset(REGION, -0.6)                                   # everything deeper than the TPU skin


def along_y(face, y0, y1):
    return Pos(0, y0, 0) * extrude(face, amount=y1 - y0, dir=(0, 1, 0))


def grip_cover():
    """Returns (petg_core, tpu_skin): two bodies printed together, upright."""
    skin = along_y(SHELL, 0, H) - along_y(CORE, -1, H + 1)
    core = along_y(SHELL, 0, H) & along_y(CORE, -1, H + 1)
    # end walls: a 1.2 mm band that follows the outline, so the R13 corners stay closed
    ends = rect(GRIP_X0 - 1, -1, W - GRIP_X0 + 2, 20) + rect(GRIP_X0 - 1, H - 19, W - GRIP_X0 + 2, 20)
    band = (O - offset(O, -SKIN)) & ends
    core += (along_y(REGION, -1, H + 1) & slab(band, -1, T_GRIP + 1)) - skin
    for hy in HOOK_YS:
        core += Pos(122.0, hy + 4.0, T_READ - 0.5) * Box(1.0, 7.6, 1.0)   # 1.0 deep into the 1.4 mm plate
    cuts = [Pos(143.0, 0.5, 5.5) * Box(SMALL[0] + 0.3, 3, SMALL[1] + 0.3),        # power, top end
            Pos(161.5, 92.0, 3.7) * Box(4, SMALL[0] + 0.3, SMALL[1] + 0.3),       # menu, outer side
            ybar(SCREW_X, SCREW_Z, 2.2, -1, 3), ybar(SCREW_X, SCREW_Z, 2.2, H - 3, H + 1)]
    usb = Box(9.2, 4, 3.4)
    cuts.append(Pos(144.0, H - 0.5, 6.1) * fillet(usb.edges().filter_by(Axis.Y), 1.4))
    for c in cuts:
        core -= c
        skin -= c
    return core & PRISM, skin & PRISM


def key_cap():
    """Kobo-style raised bar page key, local origin at the cap centre. Same cap for both keys."""
    cap = slab(RectangleRounded(KEY_W, KEY_H, KEY_R), -KEY_PROUD, SKIN)
    cap = fillet(cap.edges().group_by(Axis.Z)[0], 0.8)       # rounded top edge
    cap += slab(RectangleRounded(KEY_W + 1.6, KEY_H + 1.6, KEY_R + 0.8), SKIN, SKIN + 0.5)
    cap += Pos(0, 0, SKIN + 0.5) * Cylinder(1.0, 0.3, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return cap


def small_cap():
    """Power / menu cap: 1.6 mm plunger face plus a 0.5 mm retaining flange."""
    cap = slab(RectangleRounded(*SMALL, 0.8), 0, 1.6)
    cap += slab(RectangleRounded(SMALL[0] + 1.6, SMALL[1] + 1.2, 1.2), 1.6, 2.1)
    return cap


def dummies():
    """Non-printed parts, for interference checks and renders only."""
    px, py, pw, ph = PANEL
    return {
        "panel": Pos(px + pw / 2, py + ph / 2, LIP + PANEL_STACK / 2) * Box(pw, ph, PANEL_STACK),
        "back_plate": slab(BACK_PLATE, T_READ - BACK, T_READ),
        "board": Pos(147.5, (8 + 128) / 2, 4.1) * Box(25, 120, 0.8),
        # the drawn 25 mm cell clashes with the rounded grip back; 21 mm is the widest 4 mm cell that fits
        "battery": Pos(147.0, 97, 6.8) * Box(21, 140, 4.0),
    }


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    frame = front_frame()
    core, skin = grip_cover()
    caps = [Pos(KEY_CX, ky, 0) * key_cap() for ky in KEY_YS]
    d = dummies()

    bb = (frame + core + skin).bounding_box()
    assert abs(bb.size.X - W) < 0.01 and abs(bb.size.Y - H) < 0.01, bb
    assert abs(bb.max.Z - T_GRIP) < 0.01, bb
    assert KEY_CY == 92.0 and KEY_YS == (78.0, 106.0)
    printed = {"frame": frame, "cover_core": core, "cover_skin": skin, "key_0": caps[0], "key_1": caps[1]}
    clashes = {}
    names = list(printed) + list(d)
    solids = {**printed, **d}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if a.startswith("cover") and b.startswith("cover"):
                continue
            v = (solids[a] & solids[b]).volume
            if v > 0.5:
                clashes[(a, b)] = round(v, 1)
    print("interference > 0.5 mm3:", clashes or "none")

    for name, part in {"front_frame": frame, "grip_cover_petg": core, "grip_cover_tpu": skin,
                       "key_cap": key_cap(), "small_cap": small_cap()}.items():
        export_stl(part, str(OUT / f"{name}.stl"), tolerance=0.01, angular_tolerance=0.05)
        export_step(part, str(OUT / f"{name}.step"))
    export_stl(slab(BACK_PLATE, 0, BACK), str(OUT / "back_plate.stl"))
    export_step(slab(BACK_PLATE, 0, BACK), str(OUT / "back_plate.step"))
    export_step(frame + core + skin + caps[0] + caps[1] + d["back_plate"], str(OUT / "assembly.step"))
    for name, part in {**d, "caps": caps[0] + caps[1]}.items():
        export_stl(part, str(OUT / f"_dummy_{name}.stl"))

    back = BACK_PLATE.area * BACK * PETG / 1000
    g = (frame.volume * PETG + core.volume * PETG + skin.volume * TPU
         + 2 * key_cap().volume * PETG + 2 * small_cap().volume * PETG) / 1000 + back
    print(f"size {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.max.Z:.1f} mm; keys at y {KEY_YS[0]:.1f} / {KEY_YS[1]:.1f}")
    print(f"printed {g:.1f} g (frame {frame.volume*PETG/1000:.1f}, cover {(core.volume*PETG+skin.volume*TPU)/1000:.1f}); "
          f"back {back:.1f} g; enclosure total {g:.1f} g")
