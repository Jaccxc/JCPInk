"""Build mainboard-v1.kicad_pcb (run with KiCad's Python: D:/Apps/KiCad/bin/python.exe gen_pcb.py place|finish).

place : outline, stackup rules, footprints + nets from the schematic netlist (mainboard-v1.xml), placement,
        then build/geom.json for route.py.
finish: tracks/vias from build/routes.json, GND planes and pours, antenna keep-out, zone fill.
Board coordinates are the device coordinates of mechanical/enclosure-b (mm, Y down); F.Cu faces the screen.
"""
import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pcbnew

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from design import PARTS  # noqa: E402

NAME = "mainboard-v1"
PCB = ROOT / f"{NAME}.kicad_pcb"
BUILD = ROOT / "build"
LIB = ROOT / "JCPInk.pretty"
MM = pcbnew.FromMM


def V(x, y):
    return pcbnew.VECTOR2I(MM(x), MM(y))


def mm(v):
    return pcbnew.ToMM(v)


# ---------------- outline (enclosure_b interior layout v3) ----------------
RC = 11.6                       # right corners: device outline inset 1.4 mm, centres (149, 13) and (149, 171)
NOTCH = (139.38, 148.62, 176.1)  # mid-mount USB-C cut-out: x0, x1, inner edge y (connector front at y 182.65)
TB = 0.5                         # T-bone relief at the notch's inner corners, for a 1 mm router bit
ANTENNA_Y = 9.0                  # no copper on any layer above this line (module antenna, Espressif keep-out)


def outline_items():
    d, s = math.sqrt(RC ** 2 - 11 ** 2), RC * math.sqrt(0.5)
    x0, x1, yn = NOTCH
    return [("L", (135, 2), (149 + d, 2)),
            ("A", (149 + d, 2), (149 + s, 13 - s), (160, 13 - d)),
            ("L", (160, 13 - d), (160, 171 + d)),
            ("A", (160, 171 + d), (149 + s, 171 + s), (149 + d, 182)),
            ("L", (149 + d, 182), (x1, 182)), ("L", (x1, 182), (x1, yn)),
            ("A", (x1, yn), (x1 - TB, yn - TB), (x1 - 2 * TB, yn)),
            ("L", (x1 - 2 * TB, yn), (x0 + 2 * TB, yn)),
            ("A", (x0 + 2 * TB, yn), (x0 + TB, yn - TB), (x0, yn)),
            ("L", (x0, yn), (x0, 182)), ("L", (x0, 182), (135, 182)), ("L", (135, 182), (135, 2))]


def add_outline(board):
    for it in outline_items():
        s = pcbnew.PCB_SHAPE(board)
        if it[0] == "L":
            s.SetShape(pcbnew.SHAPE_T_SEGMENT)
            s.SetStart(V(*it[1]))
            s.SetEnd(V(*it[2]))
        else:
            s.SetShape(pcbnew.SHAPE_T_ARC)
            s.SetArcGeometry(V(*it[1]), V(*it[2]), V(*it[3]))
        s.SetLayer(pcbnew.Edge_Cuts)
        s.SetWidth(MM(0.05))
        board.Add(s)


# ---------------- placement ----------------
# Fixed: (x, y, rotation, side). Positions from enclosure_b.py constants and dummies().
FIXED = {
    "U1": (144.5, 15.05, 0, "B"),      # MODULE (135.5, 2.3, 18 x 25.5), antenna end at the top
    "J1": (144.0, 182.65, 0, "B"),     # USB_X 144; front at the enclosure dummy's y 182.65, centred on the board plane
    "BT1": (153.0, 168.0, 0, "B"),     # cell lead pads in the y 162-174 strip
    "SW1": (158.25, 20.0, 90, "F"),    # power, side push +x, POWER_Y 20
    "SW2": (158.25, 92.0, 90, "F"),    # menu
    "SW3": (146.0, 78.0, 0, "F"),      # page keys KEY_CX 146, KEY_YS (78, 106)
    "SW4": (146.0, 106.0, 0, "F"),
    "J2": (139.9, 160.8, 270, "F"),    # FH12-40S: body x 135-140.5, y 148-173.6, FFC from -x
    "J4": (153.4, 37.5, 90, "F"),      # microSD, card entry at the +x edge
    "J3": (137.1, 143.0, 270, "F"),    # front-light FH34SRJ, FFC from -x
    "U2": (148.5, 127.0, 0, "F"),      # TPS651851
}
# Placed by search: nearest free spot to the target (x, y), fixed rotation.
IC_TARGET = {
    "U5": (139.5, 12.5, 0), "U8": (144.5, 36.0, 0), "U3": (147.0, 56.0, 0), "U7": (154.5, 56.0, 0),
    "U10": (146.0, 92.0, 0), "U11": (152.5, 92.0, 0), "U4": (153.0, 158.0, 0), "U9": (145.5, 171.0, 0),
    "U6": (157.0, 150.0, 0), "D3": (155.5, 130.5, 0), "D4": (155.5, 123.5, 0),
}
TP_TARGET = {"TP8": (157.0, 172.0)}
# F-side keep-outs for placement: the In2 panel-bus corridor along the left edge (no vias may go there, so no parts)
# and the staggered FH12 fan-out vias right of J2 (route.py route_bus)
KEEP_F = [(135.0, 26.5, 141.6, 167.5), (142.2, 156.6, 145.4, 167.0)]
GAP = {"ic": 1.0, "pas": 0.6}
FANOUT_GAP = {"U2": 5.4, "U4": 4.4, "U6": 3.6, "U7": 1.6, "U3": 3.0}   # room to fan out fine-pitch pins

RES = 0.1
X0, Y0, NX, NY = 134.0, 0.0, 280, 1860


def board_mask(side):
    xs = X0 + (np.arange(NX) + 0.5) * RES
    ys = Y0 + (np.arange(NY) + 0.5) * RES
    X, Y = np.meshgrid(xs, ys)
    m = 0.1
    ok = (X > 135 + m) & (X < 160 - m) & (Y > 2 + m) & (Y < 182 - m)
    for cy in (13, 171):
        corner = (X > 149) & ((Y < cy) if cy == 13 else (Y > cy))
        ok &= ~(corner & (np.hypot(X - 149, Y - cy) > RC - m))
    x0, x1, yn = NOTCH
    ok &= ~((X > x0 - m) & (X < x1 + m) & (Y > yn - TB - m))
    if side == "F":
        ok &= Y > ANTENNA_Y + 0.5
        ok &= ~((X > 149) & (X < 155) & ((Y < 7.5) | (Y > 176.5)))   # screw bosses under the board, z <= 3.6
        for x0, y0, x1, y1 in KEEP_F:
            ok &= ~((X > x0) & (X < x1) & (Y > y0) & (Y < y1))
    return ~ok


def rect_cells(x0, y0, x1, y1):
    return (max(0, int(math.floor((y0 - Y0) / RES))), min(NY, int(math.ceil((y1 - Y0) / RES))),
            max(0, int(math.floor((x0 - X0) / RES))), min(NX, int(math.ceil((x1 - X0) / RES))))


def courtyard(fp, side):
    cy = fp.GetCourtyard(pcbnew.F_CrtYd if side == "F" else pcbnew.B_CrtYd)
    bb = cy.BBox() if cy.OutlineCount() else fp.GetBoundingBox(False)
    return mm(bb.GetLeft()), mm(bb.GetTop()), mm(bb.GetRight()), mm(bb.GetBottom())


def set_pose(fp, x, y, rot, side):
    """rot as seen from the front; a B-side part is the F placement mirrored left-right."""
    if fp.IsFlipped():
        fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    fp.SetOrientationDegrees(rot)
    fp.SetPosition(V(x, y))
    if side == "B":
        fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)


class Placer:
    def __init__(self):
        self.occ = {s: board_mask(s) for s in "FB"}

    def mark(self, fp, side, gap):
        x0, y0, x1, y1 = courtyard(fp, side)
        a, b, c, d = rect_cells(x0 - gap / 2, y0 - gap / 2, x1 + gap / 2, y1 + gap / 2)
        self.occ[side][a:b, c:d] = True

    def place(self, fp, side, target, rots, gap, pad=None):
        """Put fp at the free spot nearest target; pad: measure from this pad instead of the origin."""
        occ = self.occ[side]
        integ = np.zeros((NY + 1, NX + 1), np.int32)
        integ[1:, 1:] = occ.cumsum(0).cumsum(1)
        best = None
        for rot in rots:
            set_pose(fp, 0, 0, rot, side)
            x0, y0, x1, y1 = courtyard(fp, side)
            x0, y0, x1, y1 = x0 - gap / 2, y0 - gap / 2, x1 + gap / 2, y1 + gap / 2
            w, h = int(math.ceil((x1 - x0) / RES)), int(math.ceil((y1 - y0) / RES))
            s = integ[h:, w:] - integ[:-h, w:] - integ[h:, :-w] + integ[:-h, :-w]
            ii, jj = np.nonzero(s == 0)
            if not len(ii):
                continue
            ox = X0 + jj * RES - x0
            oy = Y0 + ii * RES - y0
            px, py = (mm(pad.GetPosition().x), mm(pad.GetPosition().y)) if pad else (0.0, 0.0)
            dist = np.hypot(ox + px - target[0], oy + py - target[1])
            k = int(np.argmin(dist))
            if best is None or dist[k] < best[0]:
                best = (dist[k], float(ox[k]), float(oy[k]), rot)
        assert best, f"no room for {fp.GetReference()}"
        _, x, y, rot = best
        set_pose(fp, round(x, 2), round(y, 2), rot, side)
        self.mark(fp, side, gap)
        return best[0]


def load_netlist():
    x = ET.parse(ROOT / f"{NAME}.xml").getroot()
    pin_net = {}
    for n in x.find("nets"):
        for node in n:
            pin_net[(node.get("ref"), node.get("pin"))] = n.get("name")
    stamps = {c.get("ref"): c.find("tstamps").text for c in x.find("components")}
    return pin_net, stamps


DRU = """(version 1)
(rule "USB-C shell slots sit on the notch edge, as in the HCTL land pattern"
  (constraint edge_clearance (min 0mm))
  (condition "A.Type == 'Pad' && A.memberOfFootprint('J1') && A.Pad_Type == 'Through-hole'"))
"""


def place():
    (ROOT / f"{NAME}.kicad_dru").write_text(DRU, encoding="utf-8")
    pin_net, stamps = load_netlist()
    board = pcbnew.NewBoard(str(PCB))
    board.SetCopperLayerCount(4)
    ds = board.GetDesignSettings()
    ds.SetBoardThickness(MM(0.8))
    ds.m_MinClearance = MM(0.15)
    ds.m_TrackMinWidth = MM(0.15)
    ds.m_ViasMinSize = MM(0.5)
    ds.m_MinThroughDrill = MM(0.3)
    ds.m_ViasMinAnnularWidth = MM(0.1)
    ds.m_HoleClearance = MM(0.25)
    ds.m_HoleToHoleMin = MM(0.25)
    ds.m_CopperEdgeClearance = MM(0.2)
    nc = ds.m_NetSettings.GetDefaultNetclass()
    nc.SetClearance(MM(0.15))
    nc.SetTrackWidth(MM(0.15))
    nc.SetViaDiameter(MM(0.5))
    nc.SetViaDrill(MM(0.3))
    add_outline(board)

    nets = {}
    for name in sorted(set(pin_net.values())):
        ni = pcbnew.NETINFO_ITEM(board, name)
        board.Add(ni)
        nets[name] = ni

    fps, side_of = {}, {}
    for p in PARTS:
        ref = p["ref"]
        fp = pcbnew.FootprintLoad(str(LIB), p["fp"])
        fp.SetFPID(pcbnew.LIB_ID("JCPInk", p["fp"]))
        fp.SetReference(ref)
        fp.SetValue(p["value"])
        fp.SetPath(pcbnew.KIID_PATH("/" + stamps[ref]))
        if p["lcsc"]:
            f = pcbnew.PCB_FIELD(fp, fp.GetNextFieldOrdinal(), "LCSC")
            f.SetText(p["lcsc"])
            f.SetVisible(False)
            f.SetLayer(pcbnew.F_Fab)
            fp.Add(f)
        else:
            fp.SetAttributes(fp.GetAttributes() | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
        for pad in fp.Pads():
            net = pin_net.get((ref, pad.GetNumber()))
            if net:
                pad.SetNet(nets[net])
        board.Add(fp)
        fps[ref] = fp
        side_of[ref] = "B" if p["side"] == "B" else "F"

    pl = Placer()
    head, cur = {}, None
    for p in PARTS:
        if p["sym"] in ("R", "C", "L", "D_Schottky"):
            head[p["ref"]] = cur
        else:
            cur = p["ref"]
    # fixed parts block both sides where they have through-holes (module EP vias, USB-C shell slots)
    for ref, (x, y, rot, side) in FIXED.items():
        set_pose(fps[ref], x, y, rot, side)
        pl.mark(fps[ref], side, FANOUT_GAP.get(ref, 0.4))
    a, b, c, d = rect_cells(*courtyard(fps["J1"], "B"))
    pl.occ["F"][a:b, c:d] = True
    ep = [pd for pd in fps["U1"].Pads() if pd.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    exs, eys = [mm(pd.GetPosition().x) for pd in ep], [mm(pd.GetPosition().y) for pd in ep]
    a, b, c, d = rect_cells(min(exs) - 0.8, min(eys) - 0.8, max(exs) + 0.8, max(eys) + 0.8)
    pl.occ["F"][a:b, c:d] = True
    for ref, (x, y, rot) in IC_TARGET.items():
        pl.place(fps[ref], "F", (x, y), [rot], FANOUT_GAP.get(ref, GAP["ic"]))

    placed = set(FIXED) | set(IC_TARGET)
    count = {}
    for (r, n), net in pin_net.items():
        count[net.lstrip("/")] = count.get(net.lstrip("/"), 0) + 1
    passive = [p for p in PARTS if p["ref"] not in placed and not p["ref"].startswith("TP")]
    size = {"L": 0, "D": 1}
    first = ("R37", "R38", "R34", "R35")          # TPS651851 gate-rail feedback dividers sit at their pins
    passive.sort(key=lambda p: (p["ref"] not in first, size.get(p["ref"][0], 2), -("0805" in p["fp"]),
                                -("0603" in p["fp"])))
    tps = [p for p in PARTS if p["ref"].startswith("TP")]
    for p in passive + tps:
        ref = p["ref"]
        fp = fps[ref]
        sig = [(count[net], net, n) for n, _, _, net, _ in p["pins"] if net and net != "GND"]
        if ref in TP_TARGET:
            pl.place(fp, "F", TP_TARGET[ref], [0], GAP["pas"])
            placed.add(ref)
            continue
        assert sig, ref
        _, net, mypin = min(sig)
        cands = [(r, pd) for r in placed for pd in fps[r].Pads() if pd.GetNetname().lstrip("/") == net]
        h = head.get(ref)
        pick = ([c for c in cands if c[0] == h] or [c for c in cands if not fps[c[0]].GetReference()[0] in "RCL"]
                or cands)
        assert pick, (ref, net)
        tgt = pick[0][1].GetPosition()
        mypad = fp.FindPadByNumber(mypin)
        pl.place(fp, "F", (mm(tgt.x), mm(tgt.y)), [0, 90, 180, 270], GAP["pas"], pad=mypad)
        placed.add(ref)

    for fp in fps.values():
        for f in fp.GetFields():
            if f.GetName() == "Reference":
                f.SetTextSize(V(0.6, 0.6))
                f.SetTextThickness(MM(0.1))
                f.SetVisible(False)           # silkscreen refs off: the board is too dense; fab layer keeps them
    pcbnew.SaveBoard(str(PCB), board)
    export_geom(board)
    print("placed", len(fps), "footprints")


def poly_points(ps):
    out = []
    for i in range(ps.OutlineCount()):
        o = ps.Outline(i)
        out.append([(mm(o.CPoint(k).x), mm(o.CPoint(k).y)) for k in range(o.PointCount())])
    return out


def export_geom(board):
    BUILD.mkdir(exist_ok=True)
    pads = []
    for fp in board.GetFootprints():
        for pd in fp.Pads():
            th = pd.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH)
            layers = ["F", "In2", "B"] if th else (["F"] if pd.IsOnLayer(pcbnew.F_Cu) else ["B"])
            if not th and not (pd.IsOnLayer(pcbnew.F_Cu) or pd.IsOnLayer(pcbnew.B_Cu)):
                continue                                   # paste-only apertures
            lay = pcbnew.F_Cu if "F" in layers else pcbnew.B_Cu
            ps = pcbnew.SHAPE_POLY_SET()
            pd.TransformShapeToPolygon(ps, lay, 0, MM(0.005), pcbnew.ERROR_OUTSIDE)
            pads.append(dict(ref=fp.GetReference(), num=pd.GetNumber(), net=pd.GetNetname(), layers=layers,
                             fx=mm(fp.GetPosition().x), fy=mm(fp.GetPosition().y),
                             smd=not th, x=mm(pd.GetPosition().x), y=mm(pd.GetPosition().y), poly=poly_points(ps)))
    edge = pcbnew.SHAPE_POLY_SET()
    board.GetBoardPolygonOutlines(edge, True)
    json.dump(dict(pads=pads, edge=poly_points(edge), antenna_y=ANTENNA_Y), open(BUILD / "geom.json", "w"))


# ---------------- finish ----------------
LAYER = {"F": pcbnew.F_Cu, "In1": pcbnew.In1_Cu, "In2": pcbnew.In2_Cu, "B": pcbnew.B_Cu}


def zone(board, layer, net, pts, prio=0, rule=False):
    z = pcbnew.ZONE(board)
    z.SetLayer(layer)
    if rule:
        z.SetIsRuleArea(True)
        z.SetLayerSet(pcbnew.LSET.AllCuMask())
        z.SetDoNotAllowTracks(True)
        z.SetDoNotAllowVias(True)
        z.SetDoNotAllowZoneFills(True)
        z.SetDoNotAllowPads(False)
        z.SetDoNotAllowFootprints(False)
    else:
        z.SetNet(board.FindNet(net))
        assert z.GetNetname() == net, net
        z.SetAssignedPriority(prio)
        z.SetLocalClearance(MM(0.2))
        z.SetMinThickness(MM(0.15))
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
        z.SetThermalReliefGap(MM(0.2))
        z.SetThermalReliefSpokeWidth(MM(0.25))
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    ol = z.Outline()
    ol.NewOutline()
    for x, y in pts:
        ol.Append(MM(x), MM(y))
    board.Add(z)
    return z


def clean_silk(board):
    """Drop footprint silk that crosses the board edge (USB-C body over the notch, module outline at the corner arc)
    and duplicate silk texts (the V7 TPS footprint has two pin-1 stars)."""
    outl = pcbnew.SHAPE_POLY_SET()
    board.GetBoardPolygonOutlines(outl, False)
    n = 0
    for fp in board.GetFootprints():
        seen = set()
        for it in list(fp.GraphicalItems()):
            if it.GetLayer() not in (pcbnew.F_SilkS, pcbnew.B_SilkS):
                continue
            bb = it.GetBoundingBox()
            corners = [(bb.GetLeft(), bb.GetTop()), (bb.GetRight(), bb.GetTop()),
                       (bb.GetLeft(), bb.GetBottom()), (bb.GetRight(), bb.GetBottom())]
            key = (it.GetClass(), it.GetText() if hasattr(it, "GetText") else "", tuple(corners))
            if key in seen or not all(outl.Contains(pcbnew.VECTOR2I(x, y)) for x, y in corners):
                fp.RemoveNative(it)        # RemoveNative: see finish()
                n += 1
            seen.add(key)
    return n


def finish():
    board = pcbnew.LoadBoard(str(PCB))
    # RemoveNative: Remove() hands ownership to Python, whose GC then corrupts the SWIG type table
    old = list(board.GetTracks()) + list(board.Zones())
    for item in old:
        board.RemoveNative(item)
    r = json.load(open(BUILD / "routes.json"))
    for t in r["tracks"]:
        net = board.FindNet(t["net"])
        for (x1, y1), (x2, y2) in zip(t["pts"], t["pts"][1:]):
            s = pcbnew.PCB_TRACK(board)
            s.SetStart(V(x1, y1))
            s.SetEnd(V(x2, y2))
            s.SetWidth(MM(t["w"]))
            s.SetLayer(LAYER[t["layer"]])
            s.SetNet(net)
            board.Add(s)
    for v in r["vias"]:
        via = pcbnew.PCB_VIA(board)
        via.SetPosition(V(v["x"], v["y"]))
        via.SetWidth(MM(0.5))
        via.SetDrill(MM(0.3))
        via.SetNet(board.FindNet(v["net"]))
        board.Add(via)
    full = [(134.5, 1.5), (160.5, 1.5), (160.5, 182.5), (134.5, 182.5)]
    for lay in ("F", "In1", "In2", "B"):
        zone(board, LAYER[lay], "/GND", full, prio=0)
    tps = [(144.2, 122.7), (152.8, 122.7), (152.8, 131.3), (144.2, 131.3)]   # VNEG_IN under the TPS651851 pad
    zone(board, pcbnew.B_Cu, "/VNEG_IN", tps, prio=5)
    zone(board, pcbnew.F_Cu, None, [(134.5, 1.5), (160.5, 1.5), (160.5, ANTENNA_Y), (134.5, ANTENNA_Y)], rule=True)
    board.BuildConnectivity()
    print("silk items dropped", clean_silk(board))
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    pcbnew.SaveBoard(str(PCB), board)
    print("tracks", len(r["tracks"]), "vias", len(r["vias"]))


if __name__ == "__main__":
    {"place": place, "finish": finish}[sys.argv[1]]()
