"""Build the project libraries JCPInk.pretty and JCPInk.kicad_sym from design.py.

Stock KiCad footprints are copied (so the project is self-contained); five are drawn here from datasheets.
Run with any Python 3:  python make_lib.py
"""
import re
from pathlib import Path

from design import PARTS

ROOT = Path(__file__).resolve().parents[1]
KI = Path("D:/Apps/KiCad/share/kicad/footprints")
PRETTY = ROOT / "JCPInk.pretty"
V7 = ROOT.parents[1] / "vendor/epdiy-hardware-versions/epdiy-v7/epdiy-v7.pretty/TPS651851RSLR.kicad_mod"

STOCK = {
    "R_0402_1005Metric": "Resistor_SMD", "R_0603_1608Metric": "Resistor_SMD", "C_0402_1005Metric": "Capacitor_SMD",
    "C_0603_1608Metric": "Capacitor_SMD", "C_0805_2012Metric": "Capacitor_SMD", "D_SOD-123": "Diode_SMD",
    "SOT-23": "Package_TO_SOT_SMD", "SOT-23-5": "Package_TO_SOT_SMD", "SOT-23-6": "Package_TO_SOT_SMD",
    "TSOT-23-5": "Package_TO_SOT_SMD", "L_Changjiang_FNR4018S": "Inductor_SMD", "L_Changjiang_FNR4012S": "Inductor_SMD",
    "LGA-12_2x2mm_P0.5mm": "Package_LGA", "DFN-8-1EP_2x2mm_P0.5mm_EP0.9x1.3mm": "Package_DFN_QFN",
    "TSSOP-24_4.4x7.8mm_P0.65mm": "Package_SO", "microSD_HC_Molex_104031-0811": "Connector_Card",
    "Hirose_FH12-40S-0.5SH_1x40-1MP_P0.50mm_Horizontal": "Connector_FFC-FPC",
    "SW_SPST_EVQP7A": "Button_Switch_SMD", "SW_Push_1P1T_XKB_TS-1187A": "Button_Switch_SMD",
    "TestPoint_Pad_D1.0mm": "TestPoint", "ESP32-S3-WROOM-1": "RF_Module",
}


def fp(name, descr, body, attr="smd"):
    return (f'(footprint "{name}"\n\t(version 20241229)\n\t(generator "jcpink_make_lib")\n\t(layer "F.Cu")\n'
            f'\t(descr "{descr}")\n\t(property "Reference" "REF**" (at 0 -2 0) (layer "F.SilkS") '
            f'(effects (font (size 0.8 0.8) (thickness 0.12))))\n'
            f'\t(property "Value" "{name}" (at 0 2 0) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))\n'
            f'\t(attr {attr})\n{body})\n')


def pad(num, x, y, w, h, kind="smd", shape="rect", layers='"F.Cu" "F.Paste" "F.Mask"', extra=""):
    return f'\t(pad "{num}" {kind} {shape} (at {x:g} {y:g}) (size {w:g} {h:g}) {extra}(layers {layers}))\n'


def rect(layer, x1, y1, x2, y2, w=0.05):
    return (f'\t(fp_rect (start {x1:g} {y1:g}) (end {x2:g} {y2:g}) (stroke (width {w}) (type solid)) '
            f'(fill no) (layer "{layer}"))\n')


def line(layer, x1, y1, x2, y2, w=0.12):
    return f'\t(fp_line (start {x1:g} {y1:g}) (end {x2:g} {y2:g}) (stroke (width {w}) (type solid)) (layer "{layer}"))\n'


def custom():
    out = {}
    # BQ25185 DLH0010A (TI land pattern example, SLUSF65B p.30): pad rows 2.1 apart (centres), 0.4 mm pitch,
    # pads 0.5 x 0.2, EP 0.9 x 1.5
    b = "".join(pad(i + 1, -1.05, -0.8 + 0.4 * i, 0.5, 0.2) for i in range(5))
    b += "".join(pad(10 - i, 1.05, -0.8 + 0.4 * i, 0.5, 0.2) for i in range(5))
    b += pad(11, 0, 0, 0.9, 1.5, layers='"F.Cu" "F.Mask"') + pad(11, 0, 0, 0.7, 1.2, layers='"F.Paste"')
    b += rect("F.Fab", -1, -1, 1, 1, 0.1) + rect("F.CrtYd", -1.6, -1.3, 1.6, 1.3)
    b += line("F.SilkS", -1.55, -1.15, -1.2, -1.15)
    out["TI_WSON-10_DLH_2x2mm_P0.4mm"] = fp("TI_WSON-10_DLH_2x2mm_P0.4mm", "TI DLH0010A WSON-10 2x2 mm", b)

    # HCTL HC-TYPE-C-16P-CB1.6 mid-mount (LCSC C2894902 drawing). Origin = receptacle front, board inward = -y.
    # Board notch +-4.62 wide, from y=0 back to y=-6.55; signal pads 0.3 mm behind the notch.
    # Pads trimmed to 6.85..7.85 (drawing: 6.70..7.80) and A1/B1 to 0.55 wide: 0.3 mm copper to the notch.
    xs = [(-3.175, "A1", 0.55), (-2.4, "A4", 0.6), (-1.75, "B8", 0.3), (-1.25, "A5", 0.3), (-0.75, "B7", 0.3),
          (-0.25, "A6", 0.3), (0.25, "A7", 0.3), (0.75, "B6", 0.3), (1.25, "A8", 0.3), (1.75, "B5", 0.3),
          (2.4, "B4", 0.6), (3.175, "B1", 0.55)]
    b = "".join(pad(n, x, -7.35, w, 1.0) for x, n, w in xs)
    for y, hole, size in ((-2.1, 1.8, 2.2), (-6.1, 1.4, 1.8)):
        for x in (-5.12, 5.12):
            b += (f'\t(pad "SH" thru_hole oval (at {x:g} {y:g}) (size 1.0 {size:g}) (drill oval 0.6 {hole:g}) '
                  f'(layers "*.Cu" "*.Mask"))\n')
    b += rect("F.Fab", -4.47, -6.5, 4.47, 0, 0.1)
    b += rect("F.CrtYd", -5.9, -8.1, 5.9, 0.3)
    b += line("F.SilkS", -4.62, -7.0, -3.9, -7.0) + line("F.SilkS", 3.9, -7.0, 4.62, -7.0)
    out["USB_C_HCTL_HC-TYPE-C-16P-CB1.6"] = fp("USB_C_HCTL_HC-TYPE-C-16P-CB1.6",
                                               "HCTL HC-TYPE-C-16P-CB1.6 mid-mount, needs board notch 9.24 x 6.55", b)

    # Hirose FH34SRJ-6S-0.5SH (catalog p.4: B=2.5, E=4.1, F=4.9). FFC enters from +y.
    b = "".join(pad(i + 1, -1.25 + 0.5 * i, -1.6, 0.3, 0.8) for i in range(6))
    b += pad("MP", -2.25, 0.9, 0.4, 0.8) + pad("MP", 2.25, 0.9, 0.4, 0.8)
    b += rect("F.Fab", -2.65, -1.15, 2.65, 1.8, 0.1) + rect("F.CrtYd", -2.75, -2.3, 2.75, 1.95)
    b += line("F.SilkS", -1.6, -2.2, -1.9, -2.2)
    out["Hirose_FH34SRJ-6S-0.5SH_1x06-1MP_P0.50mm_Horizontal"] = fp(
        "Hirose_FH34SRJ-6S-0.5SH_1x06-1MP_P0.50mm_Horizontal", "Hirose FH34SRJ-6S-0.5SH back-flip FPC", b)

    # Battery lead pads (back side in use; drawn on F like any footprint and flipped on placement)
    b = pad(1, 0, -2.5, 3, 4, layers='"F.Cu" "F.Mask"') + pad(2, 0, 2.5, 3, 4, layers='"F.Cu" "F.Mask"')
    b += '\t(fp_text user "+" (at -2.4 -2.5 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))\n'
    b += '\t(fp_text user "-" (at -2.4 2.5 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))\n'
    b += rect("F.CrtYd", -3.2, -4.7, 1.7, 4.7)
    out["BAT_PADS_2x4mm"] = fp("BAT_PADS_2x4mm", "Solder pads for 1S cell leads", b, attr="smd exclude_from_pos_files exclude_from_bom")
    return out


def children(s):
    """Spans (start, end) of the top-level child blocks of a footprint s-expression."""
    out, depth, start = [], 0, None
    for i, ch in enumerate(s):
        if ch == "(":
            depth += 1
            if depth == 2:
                start = i
        elif ch == ")":
            if depth == 2:
                out.append((start, i + 1))
            depth -= 1
    return out


def patch_wroom(s):
    s = s.replace("(drill 0.2)", "(drill 0.3)")
    # side pads end 0.25 mm inside the module outline (stock: 0.5 outside), so they keep 0.25 mm from the board edge
    s = re.sub(r'(\(at -?)8\.75( [-\d.]+(?: \d+)?\)\s*\(size )1\.5 0\.9', r'\g<1>8.625\g<2>1.25 0.9', s)
    keep, last = [], 0
    for a, b in children(s):     # drop Espressif's 48 x 41 mm antenna-clearance courtyard
        blk = s[a:b]
        if blk.startswith("(fp_") and 'layer "F.CrtYd"' in blk:
            keep.append(s[last:a])
            last = b
    keep.append(s[last:])
    s = "".join(keep)
    end = s.rstrip().rfind(")")
    return s[:end] + rect("F.CrtYd", -9.25, -13.0, 9.25, 13.45) + ")\n"


def patch_tps(s):
    s = s.replace("(size 0.508 0.508) (drill 0.254)", "(size 0.5 0.5) (drill 0.3)")
    return re.sub(r'\(footprint "[^"]*"', '(footprint "TPS651851RSLR"', s, count=1)


def build_footprints():
    PRETTY.mkdir(exist_ok=True)
    for f in PRETTY.glob("*.kicad_mod"):
        f.unlink()
    used = {p["fp"] for p in PARTS}
    made = custom()
    for name in sorted(used):
        if name in made:
            text = made[name]
        elif name == "TPS651851RSLR":
            text = patch_tps(V7.read_text(encoding="utf-8"))
        else:
            text = (KI / f"{STOCK[name]}.pretty" / f"{name}.kicad_mod").read_text(encoding="utf-8")
            if name == "ESP32-S3-WROOM-1":
                text = patch_wroom(text)
        (PRETTY / f"{name}.kicad_mod").write_text(text, encoding="utf-8")
    return used


# ---------------- symbols ----------------
def font(sz=1.27):
    return f"(effects (font (size {sz} {sz})))"


def prop(name, val, x, y, hide=False, ang=0):
    return f'\t\t(property "{name}" "{val}" (at {x:g} {y:g} {ang}) {"(hide yes) " if hide else ""}{font()})\n'


def pin(typ, x, y, ang, name, num, length=2.54):
    return (f'\t\t\t(pin {typ} line (at {x:g} {y:g} {ang}) (length {length}) (name "{name}" {font()}) '
            f'(number "{num}" {font()}))\n')


GRID = 2.54


def box_symbol(name, pins, ref):
    left = [p for p in pins if p[4] in "LT"]
    right = [p for p in pins if p[4] in "RB"]
    rows = max(len(left), len(right), 1)
    lw = max([len(p[1]) for p in left] + [0])
    rw = max([len(p[1]) for p in right] + [0])
    w = max(10.16, round(((lw + rw) * 1.0 + 4) / GRID + 0.5) * GRID)
    h = rows * GRID
    top = h / 2 // GRID * GRID
    g = f'\t\t(symbol "{name}_0_1"\n\t\t\t(rectangle (start {-w / 2:g} {top + GRID / 2:g}) (end {w / 2:g} {top - h + GRID / 2:g}) ' \
        f'(stroke (width 0.254) (type default)) (fill (type background)))\n\t\t)\n'
    ps = ""
    for i, p in enumerate(left):
        ps += pin(p[2], -w / 2 - GRID, top - i * GRID, 0, p[1], p[0])
    for i, p in enumerate(right):
        ps += pin(p[2], w / 2 + GRID, top - i * GRID, 180, p[1], p[0])
    return sym_wrap(name, ref, g, ps, top + GRID * 1.5, top - h - GRID / 2)


def two_symbol(name, ref, art):
    ps = pin("passive", 0, 3.81, 270, "~", "1", 1.27) + pin("passive", 0, -3.81, 90, "~", "2", 1.27)
    return sym_wrap(name, ref, f'\t\t(symbol "{name}_0_1"\n{art}\t\t)\n', ps, 0, 0, side=True, names=False)


def sym_wrap(name, ref, graphics, pins, ytop, ybot, side=False, names=True, power=False):
    rx, ry, vx, vy = (2.54, 1.27, 2.54, -1.27) if side else (0, ytop, 0, ybot)
    hide_names = "" if names else "\t\t(pin_names (hide yes))\n"
    return (f'\t(symbol "{name}"\n{"		(power)" + chr(10) if power else ""}\t\t(pin_numbers (hide {"no" if names else "yes"}))\n'
            f'{hide_names}\t\t(exclude_from_sim no) (in_bom yes) (on_board yes)\n'
            + prop("Reference", ref, rx, ry) + prop("Value", name, vx, vy)
            + prop("Footprint", "", 0, 0, True) + prop("Datasheet", "", 0, 0, True) + prop("Description", "", 0, 0, True)
            + graphics + f'\t\t(symbol "{name}_1_1"\n{pins}\t\t)\n\t)\n')


def poly(*pts, w=0.254, fill="none"):
    xy = " ".join(f"(xy {x:g} {y:g})" for x, y in pts)
    return f'\t\t\t(polyline (pts {xy}) (stroke (width {w}) (type default)) (fill (type {fill})))\n'


ARTS = {
    "R": ('R', '\t\t\t(rectangle (start -1.016 2.54) (end 1.016 -2.54) (stroke (width 0.254) (type default)) (fill (type none)))\n'),
    "C": ('C', poly((-2.032, 0.762), (2.032, 0.762)) + poly((-2.032, -0.762), (2.032, -0.762))
          + poly((0, 2.54), (0, 0.762)) + poly((0, -0.762), (0, -2.54))),
    "L": ('L', '\t\t\t(rectangle (start -0.762 2.54) (end 0.762 -2.54) (stroke (width 0.254) (type default)) (fill (type outline)))\n'),
    "D_Schottky": ('D', poly((-1.27, -1.016), (1.27, -1.016), (0, 1.016), (-1.27, -1.016), fill="outline")
                   + poly((-1.27, 1.016), (1.27, 1.016)) + poly((0, 2.54), (0, -2.54))),
}


def build_symbols():
    syms, done = [], set()
    for p in PARTS:
        s = p["sym"]
        if s in done:
            continue
        done.add(s)
        if s in ARTS:
            ref, art = ARTS[s]
            syms.append(two_symbol(s, ref, art))
        else:
            ref = re.match(r"[A-Z]+", p["ref"]).group(0)
            syms.append(box_symbol(s, p["pins"], ref))
    flag = sym_wrap("PWR_FLAG", "#FLG", '\t\t(symbol "PWR_FLAG_0_1"\n' + poly((0, 0), (0, 1.27), (-1.016, 1.905),
                                                                               (0, 2.54), (1.016, 1.905), (0, 1.27)) + "\t\t)\n",
                    pin("power_out", 0, 0, 90, "~", "1", 0), 3.2, -1.3, names=False, power=True)
    syms.append(flag.replace('(property "Reference" "#FLG" (at 0 3.2 0) ',
                             '(property "Reference" "#FLG" (at 0 3.2 0) (hide yes) '))
    text = '(kicad_symbol_lib\n\t(version 20241209)\n\t(generator "jcpink_make_lib")\n' + "".join(syms) + ")\n"
    (ROOT / "JCPInk.kicad_sym").write_text(text, encoding="utf-8")
    return text


if __name__ == "__main__":
    used = build_footprints()
    build_symbols()
    (ROOT / "fp-lib-table").write_text(
        '(fp_lib_table\n\t(version 7)\n\t(lib (name "JCPInk") (type "KiCad") (uri "${KIPRJMOD}/JCPInk.pretty") (options "") (descr ""))\n)\n')
    (ROOT / "sym-lib-table").write_text(
        '(sym_lib_table\n\t(version 7)\n\t(lib (name "JCPInk") (type "KiCad") (uri "${KIPRJMOD}/JCPInk.kicad_sym") (options "") (descr ""))\n)\n')
    print(len(used), "footprints,", "symbols written")
