"""Grid router for mainboard-v1: reads build/geom.json (gen_pcb.py place), writes build/routes.json.

Layers: F, In2, B carry tracks; In1 is a solid GND plane, so every GND SMD pad gets a short stub to its own via.
A* on a 0.05 mm grid, 8 directions, with turn and via costs. Clearance is enforced by dilating other nets' copper
by (half width + clearance + raster margin), so the result is DRC-clean by construction; KiCad DRC checks it again.
Run with system Python (numpy, scipy, matplotlib):  python route.py
"""
import heapq
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from matplotlib.path import Path as MPath
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"

G = 0.05
X0, Y0 = 134.0, 0.0
NX, NY = 540, 3700
LAYERS = ["F", "In2", "B"]
CLR, EDGE, MARGIN = 0.15, 0.2, 0.05
VIA_R, VIA_SPACING = 0.25, 0.6
SIGNAL_W = 0.15
POWER_W = {"VSYS": 0.5, "VBUS": 0.5, "VBAT": 0.5, "3V3": 0.4, "VB_SW": 0.5, "VN_SW": 0.5, "VB": 0.4,
           "VNEG_IN": 0.4, "FLW_SW": 0.4, "FLC_SW": 0.4, "FLW_A": 0.3, "FLC_A": 0.3, "SD_VDD": 0.3,
           "EPD_VDD": 0.3, "GND": 0.3}
NARROW_COST = 2.5
HALO_ICS, HALO_R = ("U2", "U4", "U6", "U7", "U3", "U8"), 1.0
SUNBURST = {"U2": (1.6, 2.6), "U4": (1.0, 1.8), "U6": (0.9, 1.5)}     # IC: the two via distances past the pad ends (mm)                # a power track may neck down to 0.15 anywhere, at this cost multiplier
LAYER_COST = [1.6, 1.0, 1.6]     # F is crowded with pads; In2 carries the long runs
BUS_LAYER_COST = [3.0, 3.0, 1.0]  # the 21-line panel bus keeps to B (free behind the battery)
BUS = set()                       # filled by run_pass: nets between the module and the panel connector
VIA_COST = 40.0                  # in grid steps (2 mm)
H_WEIGHT = 1.8                   # weighted A*: far fewer nodes, paths a little less than optimal
TURN_COST = {0: 0.0, 1: 0.4, 2: 3.0}
DIRS = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]


def disk(r_mm):
    r = r_mm / G
    n = int(math.floor(r))
    yy, xx = np.mgrid[-n:n + 1, -n:n + 1]
    return (xx * xx + yy * yy) <= r * r


def dilate(mask, r_mm):
    return ndimage.binary_dilation(mask, structure=disk(r_mm)) if mask.any() else mask.copy()


def to_cell(x, y):
    return int(round((y - Y0) / G)), int(round((x - X0) / G))


def to_mm(y, x):
    return round(X0 + x * G, 4), round(Y0 + y * G, 4)


def raster_poly(poly, out, val=True):
    pts = np.array(poly)
    x0, y0 = pts.min(0)
    x1, y1 = pts.max(0)
    i0, j0 = max(0, int(math.floor((y0 - Y0) / G))), max(0, int(math.floor((x0 - X0) / G)))
    i1, j1 = min(NY - 1, int(math.ceil((y1 - Y0) / G))), min(NX - 1, int(math.ceil((x1 - X0) / G)))
    yy, xx = np.mgrid[i0:i1 + 1, j0:j1 + 1]
    inside = MPath(pts).contains_points(np.c_[X0 + xx.ravel() * G, Y0 + yy.ravel() * G]).reshape(yy.shape)
    out[i0:i1 + 1, j0:j1 + 1] |= inside
    return inside, (i0, j0)


def capsule(mask, a, b, r):
    """Mark grid points within r mm of segment a-b (mm)."""
    (xa, ya), (xb, yb) = a, b
    i0, i1 = int(math.floor((min(ya, yb) - r - Y0) / G)), int(math.ceil((max(ya, yb) + r - Y0) / G))
    j0, j1 = int(math.floor((min(xa, xb) - r - X0) / G)), int(math.ceil((max(xa, xb) + r - X0) / G))
    i0, j0, i1, j1 = max(i0, 0), max(j0, 0), min(i1, NY - 1), min(j1, NX - 1)
    yy, xx = np.mgrid[i0:i1 + 1, j0:j1 + 1]
    px, py = X0 + xx * G, Y0 + yy * G
    dx, dy = xb - xa, yb - ya
    L2 = dx * dx + dy * dy
    t = np.clip(((px - xa) * dx + (py - ya) * dy) / L2, 0, 1) if L2 > 0 else 0
    d = np.hypot(px - (xa + t * dx), py - (ya + t * dy))
    mask[i0:i1 + 1, j0:j1 + 1] |= d <= r


class Board:
    def __init__(self, geom):
        self.nets = sorted({p["net"] for p in geom["pads"] if p["net"]})
        self.nid = {n: i for i, n in enumerate(self.nets)}
        self.owner = [np.full((NY, NX), -1, np.int32) for _ in LAYERS]
        edge = np.ones((NY, NX), bool)
        for poly in geom["edge"]:
            inside = np.zeros((NY, NX), bool)
            raster_poly(poly, inside)
            edge &= ~inside
        edge[: int(math.ceil((geom["antenna_y"] - Y0) / G)) + 1, :] = True
        self.edge = edge
        self.smd = np.zeros((NY, NX), bool)        # any SMD pad, either side: no vias in pads
        self.pads = []
        for p in geom["pads"]:
            cells = np.zeros((NY, NX), bool)
            for poly in p["poly"]:
                raster_poly(poly, cells)
            ii, jj = np.nonzero(cells)
            if not len(ii):
                ii, jj = np.array([to_cell(p["x"], p["y"])[0]]), np.array([to_cell(p["x"], p["y"])[1]])
            p["cells"] = (ii, jj)
            p["li"] = [LAYERS.index(l) for l in p["layers"]]
            val = self.nid.get(p["net"], -3)          # -3: pad without a net, still an obstacle
            for li in p["li"]:
                self.owner[li][ii, jj] = val
            if p["smd"]:
                self.smd[ii, jj] = True
            self.pads.append(p)
        self.vias = np.zeros((NY, NX), bool)
        self.tracks, self.via_list = [], []
        self._edge_cache = {}
        for p in self.pads:
            p["extra"] = []
        self.via_fanouts()
        self.fanout()
        self.base = [o.copy() for o in self.owner]
        self.base_vias = self.vias.copy()
        self.make_halos()

    def make_halos(self):
        """Escape room around fine-pitch ICs: other nets pay NARROW_COST there on the pad layer and may not
        put vias there, so a passing track or via cannot wall the pins in."""
        self.halo, self.ic_nets = {}, {}
        for ref in HALO_ICS:
            ps = [p for p in self.pads if p["ref"] == ref]
            m = np.zeros((NY, NX), bool)
            for p in ps:
                m[p["cells"]] = True
            self.halo[ref] = (ps[0]["li"][0], dilate(m, HALO_R))
            self.ic_nets[ref] = {p["net"] for p in ps}

    def halo_for(self, net, win):
        y0, x0, y1, x1 = win
        out = [np.zeros((y1 - y0, x1 - x0), bool) for _ in LAYERS]
        for ref, (li, m) in self.halo.items():
            if net not in self.ic_nets[ref]:
                out[li] |= m[y0:y1, x0:x1]
        return out

    def via_fanouts(self):
        """Pins of the module, the panel bus at the FH12 and the USB-C signals get a stub and a via up front,
        staggered where the pitch is 0.5 mm, so no early track can wall them in."""
        bus = None
        nets_u1 = {p["net"] for p in self.pads if p["ref"] == "U1"}
        bus = {p["net"] for p in self.pads if p["ref"] == "J2"} & nets_u1
        u1 = [p for p in self.pads if p["ref"] == "U1" and p["smd"] and p["num"] not in ("41", "")]

        def inward(p):
            dx, dy = p["x"] - p["fx"], p["y"] - p["fy"]
            return (-np.sign(dx), 0.0) if abs(abs(dx) - 8.625) < 0.1 else (0.0, -np.sign(dy))
        n = self._fan(u1, inward, base=1.35, rows=1)
        j2 = [p for p in self.pads if p["ref"] == "J2" and p["num"].isdigit() and (p["net"] in bus or p["net"] == "/GND")]
        n += self._fan(j2, lambda p: (1.0, 0.0), base=1.2, rows=3, key=lambda p: int(p["num"]))
        for ref, ts in SUNBURST.items():
            n += self._sunburst(ref, ts)
        u3 = [p for p in self.pads if p["ref"] == "U3" and p["smd"]]     # TSSOP-24, 0.65 mm: staggered dog-bones
        n += self._fan(u3, lambda p: (float(np.sign(p["x"] - p["fx"])), 0.0), base=1.1, rows=2, key=lambda p: int(p["num"]))
        j1 = [p for p in self.pads if p["ref"] == "J1" and p["smd"] and p["net"] not in ("/GND", "/VBUS")]
        n += self._fan(j1, lambda p: (0.0, -1.0), base=1.05, rows=3, key=lambda p: p["x"])
        print("via fan-outs", n)

    def _sunburst(self, ref, ts):
        """0.4 mm QFN/WSON: every pin leaves straight past its pad, then along the ray from the IC centre to a via.
        The rays diverge, so neighbouring lanes open to >= 0.48 mm and vias alternate between two radii."""
        ps = [p for p in self.pads if p["ref"] == ref and p["smd"] and p["net"] and not p["net"].startswith("unconnected")]
        n = 0
        for p in ps:
            pts = np.array(p["poly"][0])
            w, h = np.ptp(pts[:, 0]), np.ptp(pts[:, 1])
            if min(w, h) > 0.42:            # exposed pad
                continue
            if w > h:
                nx, ny, ln, u = np.sign(p["x"] - p["fx"]), 0.0, w, p["y"] - p["fy"]
            else:
                nx, ny, ln, u = 0.0, np.sign(p["y"] - p["fy"]), h, p["x"] - p["fx"]
            p["_sb"] = (nx, ny, ln, u)
        ps = [p for p in ps if "_sb" in p]
        ps.sort(key=lambda p: (p["_sb"][0], p["_sb"][1], p["_sb"][3]))
        for k, p in enumerate(ps):
            nx, ny, ln, u = p["_sb"]
            nid, li = self.nid[p["net"]], p["li"][0]
            a = (p["x"], p["y"])
            e = (p["x"] + nx * (ln / 2 + 0.15), p["y"] + ny * (ln / 2 + 0.15))
            dx, dy = e[0] - p["fx"], e[1] - p["fy"]
            dl = math.hypot(dx, dy)
            pref = ts[k % 2]
            for t in sorted((0.8 + 0.2 * i for i in range(14)), key=lambda t: abs(t - pref)):
                v = to_mm(*to_cell(e[0] + dx / dl * t, e[1] + dy / dl * t))
                m = np.zeros((NY, NX), bool)
                capsule(m, v, v, VIA_R + CLR + 0.01)      # exact geometry here, no router margin
                bad = any(((o[m] != nid) & (o[m] != -1)).any() for o in self.owner) or self.edge[m].any() \
                    or self.vias[m].any()
                m2 = np.zeros((NY, NX), bool)
                capsule(m2, v, v, VIA_R + 0.05)
                bad = bad or self.smd[m2].any()
                m3 = np.zeros((NY, NX), bool)
                capsule(m3, a, e, SIGNAL_W / 2 + CLR + 0.01)
                capsule(m3, e, v, SIGNAL_W / 2 + CLR + 0.01)
                o = self.owner[li][m3]
                bad = bad or ((o != nid) & (o != -1)).any()
                if not bad:
                    break
            else:
                print("   sunburst: no room for", ref, p["num"], p["net"])
                continue
            self.add_track(p["net"], li, [a, e, v], SIGNAL_W, fixed=True)
            vy, vx = to_cell(*v)
            self.add_via(p["net"], vy, vx, fixed=True)
            line = np.zeros((NY, NX), bool)
            capsule(line, a, e, 0.03)
            capsule(line, e, v, 0.03)
            ii, jj = np.nonzero(line)
            p["extra"] += [(li, y, x) for y, x in zip(ii.tolist(), jj.tolist())] + [(l2, vy, vx) for l2 in range(3)]
            p["has_via"] = True
            n += 1
        return n

    def _fan(self, pads, direction, base, rows, key=None, step=0.75):
        pads = [p for p in pads if p["net"] and not p["net"].startswith("unconnected")]
        pads.sort(key=key or (lambda p: (p["x"], p["y"])))
        placed, n = [], 0
        for k, p in enumerate(pads):
            dx, dy = direction(p)
            nid = self.nid[p["net"]]
            li = p["li"][0]
            start = to_mm(*to_cell(p["x"], p["y"]))
            ds = [base + ((k % rows) + er * rows) * step for er in range(3)]
            for d in ds + [base + j * step for j in range(3 * rows) if base + j * step not in ds]:   # own row first
                tip = to_mm(*to_cell(start[0] + dx * d, start[1] + dy * d))
                if any(math.dist(tip, q) < VIA_R * 2 + CLR + 0.1 for q in placed):
                    continue
                m = np.zeros((NY, NX), bool)
                capsule(m, tip, tip, VIA_R + CLR + 0.01)       # exact: a 0.5 mm pitch dog-bone row passes at 0.175
                bad = any(((o[m] != nid) & (o[m] != -1)).any() for o in self.owner) or self.edge[m].any() \
                    or self.vias[m].any()
                m = np.zeros((NY, NX), bool)
                capsule(m, start, tip, SIGNAL_W / 2 + CLR)     # owner cells already carry +0.01
                bad = bad or (((self.owner[li][m] != nid) & (self.owner[li][m] != -1)).any())
                if not bad:
                    break
            else:
                continue
            placed.append(tip)
            self.add_track(p["net"], li, [start, tip], SIGNAL_W, fixed=True)
            ty, tx = to_cell(*tip)
            self.add_via(p["net"], ty, tx, fixed=True)
            line = np.zeros((NY, NX), bool)
            capsule(line, start, tip, 0.03)
            ii, jj = np.nonzero(line)
            p["extra"] += [(li, y, x) for y, x in zip(ii.tolist(), jj.tolist())]
            p["extra"] += [(l2, ty, tx) for l2 in range(3)]
            p["has_via"] = True
            n += 1
        return n

    def gnd_vias(self):
        """Every GND SMD pad gets its own via to the In1 plane before any routing: the nearest free spot in
        eight directions. Pads with no room (exposed pads under an IC) are left to route_gnd."""
        n, gid = 0, self.nid["/GND"]
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1), (0.7071, 0.7071), (-0.7071, 0.7071), (0.7071, -0.7071), (-0.7071, -0.7071)]
        for p in self.pads:
            if p["net"] != "/GND" or not p["smd"] or p.get("has_via"):
                continue
            li = p["li"][0]
            start = to_mm(*to_cell(p["x"], p["y"]))
            found = None
            for w, d, (dx, dy) in [(w, d, dr) for w in (POWER_W["GND"], SIGNAL_W)      # 0.15 fits between 0.5 mm pins
                                   for d in np.arange(0.5, 2.01, 0.1) for dr in dirs]:
                tip = to_mm(*to_cell(start[0] + dx * d, start[1] + dy * d))
                m = np.zeros((NY, NX), bool)
                capsule(m, tip, tip, VIA_R + CLR + MARGIN)
                if any(((o[m] != gid) & (o[m] != -1)).any() for o in self.owner) or self.edge[m].any():
                    continue
                m = np.zeros((NY, NX), bool)
                capsule(m, tip, tip, VIA_R + 0.05)
                if self.smd[m].any():
                    continue
                m = np.zeros((NY, NX), bool)
                capsule(m, tip, tip, VIA_SPACING)
                if self.vias[m].any():
                    continue
                m = np.zeros((NY, NX), bool)
                capsule(m, start, tip, w / 2 + CLR + MARGIN)
                if ((self.owner[li][m] != gid) & (self.owner[li][m] != -1)).any():
                    continue
                found = tip
                break
            if not found:
                continue
            self.add_track("/GND", li, [start, found], w, fixed=True)
            ty, tx = to_cell(*found)
            self.add_via("/GND", ty, tx, fixed=True)
            p["has_via"] = True
            n += 1
        print("GND vias", n)

    def fanout(self):
        """Fine-pitch pads get a 0.15 mm stub straight out of the package first, so every pin keeps its escape."""
        n = 0
        for p in self.pads:
            if not p["smd"] or not p["net"] or p["net"].startswith("unconnected") or p.get("has_via"):
                continue
            pts = np.array(p["poly"][0])
            wx, wy = np.ptp(pts[:, 0]), np.ptp(pts[:, 1])
            if min(wx, wy) > 0.42:
                continue
            dx, dy = p["x"] - p["fx"], p["y"] - p["fy"]
            if max(wx, wy) / min(wx, wy) > 1.5:
                axis = 0 if wx > wy else 1
            else:
                axis = 0 if abs(dx) > abs(dy) else 1
            sgn = 1 if (dx if axis == 0 else dy) >= 0 else -1
            half = (wx if axis == 0 else wy) / 2
            li, nid = p["li"][0], self.nid[p["net"]]
            start = to_mm(*to_cell(p["x"], p["y"]))
            for ext in (0.45, 0.3, 0.15):
                L = half + ext
                tip = (start[0] + sgn * L, start[1]) if axis == 0 else (start[0], start[1] + sgn * L)
                tip = to_mm(*to_cell(*tip))
                m = np.zeros((NY, NX), bool)
                capsule(m, start, tip, SIGNAL_W / 2 + CLR + MARGIN)
                o = self.owner[li][m]
                if not ((o != nid) & (o != -1)).any() and not self.edge[m].any():
                    break
            else:
                continue
            self.add_track(p["net"], li, [start, tip], SIGNAL_W, fixed=True)
            line = np.zeros((NY, NX), bool)
            capsule(line, start, tip, 0.03)
            ii, jj = np.nonzero(line)
            p["cells"] = (np.r_[p["cells"][0], ii], np.r_[p["cells"][1], jj])
            n += 1
        print("fan-out stubs", n)

    def edge_block(self, r):
        if r not in self._edge_cache:
            self._edge_cache[r] = dilate(self.edge, r)
        return self._edge_cache[r]

    def dil(self, arr, win, r):
        """dilate(arr, r) cropped to win, computed on a padded window so copper just outside still counts."""
        y0, x0, y1, x1 = win
        pad = int(math.ceil(r / G)) + 1
        Y0, X0 = max(0, y0 - pad), max(0, x0 - pad)
        d = dilate(arr[Y0:min(NY, y1 + pad), X0:min(NX, x1 + pad)], r)
        return d[y0 - Y0:y0 - Y0 + y1 - y0, x0 - X0:x0 - X0 + x1 - x0]

    def legal(self, net, w, win):
        """Per layer: grid points where a track of width w of net may run (inside window)."""
        n = self.nid[net]
        y0, x0, y1, x1 = win
        out = []
        for li in range(3):
            o = self.owner[li]
            out.append(~self.dil((o != n) & (o != -1), win, w / 2 + CLR + MARGIN)
                       & ~self.edge_block(w / 2 + EDGE + MARGIN)[y0:y1, x0:x1])
        return out

    def via_ok(self, net, win):
        n = self.nid[net]
        y0, x0, y1, x1 = win
        ok = ~self.edge_block(VIA_R + EDGE + MARGIN)[y0:y1, x0:x1]
        for li in range(3):
            o = self.owner[li]
            ok &= ~self.dil((o != n) & (o != -1), win, VIA_R + CLR + MARGIN)
        ok &= ~self.dil(self.smd, win, VIA_R + 0.05)
        ok &= ~self.dil(self.vias, win, VIA_SPACING)
        return ok

    def add_track(self, net, li, pts, w, fixed=False):
        n = self.nid[net]
        m = np.zeros((NY, NX), bool)
        for a, b in zip(pts, pts[1:]):
            capsule(m, a, b, w / 2 + 0.01)
        self.owner[li][m & (self.owner[li] == -1)] = n
        self.tracks.append(dict(net=net, layer=LAYERS[li], w=w, pts=pts, fixed=fixed))

    def add_via(self, net, y, x, fixed=False):
        n = self.nid[net]
        xm, ym = to_mm(y, x)
        for li in range(3):
            m = np.zeros((NY, NX), bool)
            capsule(m, (xm, ym), (xm, ym), VIA_R + 0.01)
            self.owner[li][m & (self.owner[li] == -1)] = n
        self.vias[y, x] = True
        self.via_list.append(dict(net=net, x=xm, y=ym, fixed=fixed))

    def snapshot(self):
        return [o.copy() for o in self.owner], self.vias.copy(), list(self.tracks), list(self.via_list)

    def restore(self, snap):
        self.owner, self.vias = [o.copy() for o in snap[0]], snap[1].copy()
        self.tracks, self.via_list = list(snap[2]), list(snap[3])

    def remove_net(self, net):
        """Rip up the routed (not fan-out) copper of net."""
        n = self.nid[net]
        self.tracks = [t for t in self.tracks if t["fixed"] or t["net"] != net]
        self.via_list = [v for v in self.via_list if v["fixed"] or v["net"] != net]
        for li in range(3):
            m = self.owner[li] == n
            self.owner[li][m] = self.base[li][m]
        self.vias = self.base_vias.copy()
        for v in self.via_list:
            self.vias[to_cell(v["x"], v["y"])] = True

    def blockers(self, net, pads, radius=1.2):
        """Other nets with routed copper within radius of these pads, most cells first."""
        n, cnt = self.nid[net], {}
        r = int(radius / G)
        for p in pads:
            cy, cx = to_cell(p["x"], p["y"])
            y0, y1, x0, x1 = max(cy - r, 0), cy + r + 1, max(cx - r, 0), cx + r + 1
            for li in range(3):
                o = self.owner[li][y0:y1, x0:x1]
                routed = (o >= 0) & (o != n) & (o != self.base[li][y0:y1, x0:x1])
                for k, c in zip(*np.unique(o[routed], return_counts=True)):
                    cnt[self.nets[k]] = cnt.get(self.nets[k], 0) + int(c)
        return sorted((k for k in cnt if k != "/GND"), key=lambda k: -cnt[k])


STATS = {"nodes": 0}


CO = 4          # coarse block (0.2 mm) for the distance-to-goal heuristic
FAR = 1e9
RIP_MAX = 6     # rip-ups per net and pass (searches are cheap with the coarse heuristic)


def coarse_h(H, W, goal, usable, via, layer_cost):
    """Per-layer cost-to-goal on a CO x coarser grid, a block open if any of its cells is. Coarse connectivity
    contains the fine one, so FAR means no path; elsewhere it steers A* along the real corridors."""
    g = coarse_graph(H, W, goal, usable, via, layer_cost)
    if g is None:
        return None
    gr, idx, gsrc = g
    d = dijkstra(gr, directed=False, indices=gsrc, min_only=True)
    d[~np.isfinite(d)] = FAR
    return d.reshape(idx.shape).tolist()


def coarse_path(H, W, goal, usable, via, layer_cost, starts):
    """Cheapest coarse path from the starts to the goal: list of (layer, block y, block x)."""
    g = coarse_graph(H, W, goal, usable, via, layer_cost)
    if g is None:
        return []
    gr, idx, gsrc = g
    d, pred, _ = dijkstra(gr, directed=False, indices=gsrc, min_only=True, return_predecessors=True)
    k = min({int(idx[l][y // CO, x // CO]) for l, y, x in starts}, key=lambda k: d[k])
    out = []
    while k >= 0 and np.isfinite(d[k]):
        out.append(np.unravel_index(k, idx.shape))
        k = pred[k]
    return out


def coarse_graph(H, W, goal, usable, via, layer_cost):
    Hc, Wc = -(-H // CO), -(-W // CO)

    def blk(a):
        p = np.zeros((Hc * CO, Wc * CO), bool)
        p[:H, :W] = a
        return p.reshape(Hc, CO, Wc, CO).any(axis=(1, 3))
    op = [blk(u) for u in usable]
    vb = blk(via)
    idx = np.arange(3 * Hc * Wc).reshape(3, Hc, Wc)
    rows, cols, wts = [], [], []
    for l in range(3):
        for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
            x0, x1 = max(0, -dx), Wc - max(0, dx)
            m = op[l][:Hc - dy, x0:x1] & op[l][dy:, x0 + dx:x1 + dx]
            rows.append(idx[l][:Hc - dy, x0:x1][m])
            cols.append(idx[l][dy:, x0 + dx:x1 + dx][m])
            wts.append(np.full(int(m.sum()), CO * layer_cost[l] * (math.sqrt(2) if dx and dy else 1.0)))
        for nl in range(l + 1, 3):
            m = vb & op[l] & op[nl]
            rows.append(idx[l][m])
            cols.append(idx[nl][m])
            wts.append(np.full(int(m.sum()), VIA_COST))
    gsrc = np.concatenate([idx[l][blk(g & u)] for l, (g, u) in enumerate(zip(goal, usable))])
    if not len(gsrc):
        return None
    gr = coo_matrix((np.concatenate(wts), (np.concatenate(rows), np.concatenate(cols))), shape=(idx.size,) * 2).tocsr()
    return gr, idx, gsrc


def astar(H, W, starts, goal, legal, legal_n, via, target, layers_ok=(0, 1, 2), max_nodes=1_500_000,
          layer_cost=LAYER_COST, hmap=None):
    """Grid A* over (layer, y, x); the turn cost uses the direction of the best arrival (not part of the state).
    starts: list of (l, y, x). goal/legal/legal_n: per-layer flat bytes (H*W); via: flat bytes.
    legal_n: cells where only a 0.15 mm track fits (costed by NARROW_COST). Returns list of (l, y, x)."""
    ty, tx = target
    s2 = math.sqrt(2)
    HW = H * W

    def h(l, y, x):
        if hmap is not None:
            return H_WEIGHT * hmap[l][y // CO][x // CO]
        dy, dx = abs(y - ty), abs(x - tx)
        return H_WEIGHT * ((max(dy, dx) - min(dy, dx)) + s2 * min(dy, dx))

    openq, g, came, dirn = [], {}, {}, {}
    for l, y, x in starts:
        if h(l, y, x) >= FAR:
            continue
        k = l * HW + y * W + x
        g[k] = 0.0
        came[k] = None
        dirn[k] = 8
        heapq.heappush(openq, (h(l, y, x), 0.0, k))
    n = 0
    while openq:
        f, gc, k = heapq.heappop(openq)
        if gc > g.get(k, 1e18):
            continue
        n += 1
        if n > max_nodes:
            break
        l, rem = divmod(k, HW)
        y, x = divmod(rem, W)
        if goal[l][rem]:
            STATS["nodes"] += n
            path = []
            while k is not None:
                l_, r_ = divmod(k, HW)
                path.append((l_, *divmod(r_, W)))
                k = came[k]
            return path[::-1]
        d = dirn[k]
        lc = layer_cost[l]
        lg, ln, gl = legal[l], legal_n[l], goal[l]
        for nd, (dy, dx) in enumerate(DIRS):
            if d != 8:
                t = (nd - d) % 8
                t = min(t, 8 - t)
                if t not in TURN_COST:
                    continue
                tc = TURN_COST[t]
            else:
                tc = 0.0
            ny, nx = y + dy, x + dx
            if not (0 <= ny < H and 0 <= nx < W):
                continue
            idx = ny * W + nx
            if lg[idx]:
                m = lc
            elif ln[idx] or gl[idx]:
                m = lc * NARROW_COST
            else:
                continue
            ng = gc + (s2 if dx and dy else 1.0) * m + tc
            nk = l * HW + idx
            if ng < g.get(nk, 1e18):
                g[nk] = ng
                came[nk] = k
                dirn[nk] = nd
                heapq.heappush(openq, (ng + h(l, ny, nx), ng, nk))
        if via[rem]:
            for nl in layers_ok:
                if nl != l:
                    ng = gc + VIA_COST
                    nk = nl * HW + rem
                    if ng < g.get(nk, 1e18):
                        g[nk] = ng
                        came[nk] = k
                        dirn[nk] = 8
                        heapq.heappush(openq, (ng + h(nl, y, x), ng, nk))
    STATS["nodes"] += n
    return None


def simplify(cells):
    """Collapse a same-layer cell run into corner points."""
    pts = [cells[0]]
    for i in range(1, len(cells) - 1):
        (y0, x0), (y1, x1), (y2, x2) = cells[i - 1], cells[i], cells[i + 1]
        if (y1 - y0, x1 - x0) != (y2 - y1, x2 - x1):
            pts.append(cells[i])
    if len(cells) > 1:
        pts.append(cells[-1])
    return pts


class Router:
    def __init__(self, board):
        self.b = board
        self.failed = []
        self.fail_pads = []

    def window(self, pts, margin):
        ys, xs = [p[0] for p in pts], [p[1] for p in pts]
        m = int(margin / G)
        return (max(0, min(ys) - m), max(0, min(xs) - m), min(NY, max(ys) + m + 1), min(NX, max(xs) + m + 1))

    def lay_path(self, net, path, win, w, wide_ok):
        """path: (l, y, x) in window coords. Splits at layer changes (vias) and width changes."""
        y0, x0 = win[0], win[1]
        runs, cur = [], [path[0]]
        for a, b in zip(path, path[1:]):
            if b[0] != a[0]:
                runs.append(cur)
                cur = [b]
                self.b.add_via(net, a[1] + y0, a[2] + x0)
            else:
                cur.append(b)
        runs.append(cur)
        for run in runs:
            li = run[0][0]
            ws = [w if wide_ok[li][y, x] else SIGNAL_W for _, y, x in run]
            seg = [run[0][1:]]
            segw = None
            for k in range(1, len(run)):
                sw = min(ws[k - 1], ws[k])
                if segw is not None and sw != segw:
                    self._emit(net, li, seg, segw, y0, x0)
                    seg = [seg[-1]]
                seg.append(run[k][1:])
                segw = sw
            if len(seg) >= 2:
                self._emit(net, li, seg, segw, y0, x0)

    def _emit(self, net, li, seg, w, y0, x0):
        pts = [to_mm(y + y0, x + x0) for y, x in simplify(seg)]
        self.b.add_track(net, li, pts, w)

    def masks(self, net, w, win, tree_cells, start_cells):
        y0, x0, y1, x1 = win
        H, W = y1 - y0, x1 - x0
        b = self.b
        wide = b.legal(net, w, win)
        narrow = b.legal(net, SIGNAL_W, win) if w > SIGNAL_W else [np.zeros((H, W), bool)] * 3
        goal = [np.zeros((H, W), bool) for _ in range(3)]
        for li, y, x in tree_cells:
            if y0 <= y < y1 and x0 <= x < x1:
                goal[li][y - y0, x - x0] = True
        via = b.via_ok(net, win)
        halo = b.halo_for(net, win)
        if w <= SIGNAL_W:
            narrow = [wd & hl for wd, hl in zip(wide, halo)]
        else:
            narrow = [nr | (wd & hl) for wd, nr, hl in zip(wide, narrow, halo)]
        wide = [wd & ~hl for wd, hl in zip(wide, halo)]
        via &= ~(halo[0] | halo[2])
        starts = [(li, y - y0, x - x0) for li, y, x in start_cells if y0 <= y < y1 and x0 <= x < x1]
        return H, W, wide, narrow, goal, via, starts

    def path_blockers(self, net, w, p, q):
        """Nets whose routed copper lies on the cheapest coarse path p -> q over the fixed copper alone."""
        b = self.b
        owner, vias = b.owner, b.vias
        fv = np.zeros((NY, NX), bool)
        for v in b.via_list:
            if v["fixed"]:
                fv[to_cell(v["x"], v["y"])] = True
        b.owner, b.vias = b.base, fv
        try:
            H, W, wide, narrow, goal, via, starts = self.masks(net, w, (0, 0, NY, NX), pad_cells(q, erode=False),
                                                              pad_cells(p))
        finally:
            b.owner, b.vias = owner, vias
        usable = [wd | nr for wd, nr in zip(wide, narrow)]
        goal = [gl & us for gl, us in zip(goal, usable)]
        n, cnt = b.nid[net], {}
        for l, cy, cx in coarse_path(H, W, goal, usable, via, LAYER_COST, starts or pad_cells(p)):
            sl = (slice(max(0, (cy - 1) * CO), (cy + 2) * CO), slice(max(0, (cx - 1) * CO), (cx + 2) * CO))
            o = owner[l][sl]
            routed = (o >= 0) & (o != n) & (o != b.base[l][sl])
            for k, c in zip(*np.unique(o[routed], return_counts=True)):
                cnt[b.nets[k]] = cnt.get(b.nets[k], 0) + int(c)
        return sorted(cnt, key=lambda k: -cnt[k])

    def connect(self, net, w, src_cells, tree_cells, target, margin=6.0, goal_override=None, layers_ok=(0, 1, 2)):
        pts = [(y, x) for _, y, x in src_cells] + [target]
        for mg, budget in ((margin, 400_000), (margin * 4, 1_500_000), (200, 6_000_000)):
            win = self.window(pts, mg)
            H, W, wide, narrow, goal, via, starts = self.masks(net, w, win, tree_cells, src_cells)
            if goal_override is not None:
                goal = goal_override(win, wide, narrow, via)
            fb = lambda arr: [x.astype(np.uint8).tobytes() for x in arr]
            usable = [wd | nr for wd, nr in zip(wide, narrow)]
            st = [c for c in starts if usable[c[0]][c[1], c[2]]] or starts[:1]
            goal = [gl & us for gl, us in zip(goal, usable)]
            leg, nar = fb(wide), fb(narrow)
            lc = BUS_LAYER_COST if net in BUS else LAYER_COST
            hmap = coarse_h(H, W, goal, usable, via, lc)
            path = hmap and astar(H, W, st, fb(goal), leg, nar, via.astype(np.uint8).tobytes(),
                                  (target[0] - win[0], target[1] - win[1]), layers_ok, budget, lc, hmap)
            if path:
                self.lay_path(net, path, win, w, wide)
                return path, win
            if mg >= 200:
                break
        return None, None


def pad_cells(p, erode=True):
    ii, jj = p["cells"]
    cells = list(zip(ii.tolist(), jj.tolist()))
    if erode and len(cells) > 20:
        s = set(cells)
        inner = [(y, x) for y, x in cells if all((y + dy, x + dx) in s for dy, dx in DIRS)]
        if inner:
            cells = inner
    return [(li, y, x) for li in p["li"] for y, x in cells] + p["extra"]


def route_gnd(r, b):
    """Every GND SMD pad still without a via: a short track to a new via, or to an existing GND via."""
    n_ok = 0
    for p in b.pads:
        if p["net"] != "/GND" or not p["smd"] or p.get("has_via"):
            continue
        src = pad_cells(p)
        cy, cx = to_cell(p["x"], p["y"])
        li = p["li"][0]

        def goal_fn(win, wide, narrow, via, li=li):
            g = [np.zeros_like(via) for _ in range(3)]
            old = np.zeros((NY, NX), bool)
            for v in b.via_list:
                if v["net"] == "/GND":
                    capsule(old, (v["x"], v["y"]), (v["x"], v["y"]), VIA_R - 0.05)
            g[li] = (via | old[win[0]:win[2], win[1]:win[3]]) & (wide[li] | narrow[li])
            return g
        path, win = r.connect("/GND", POWER_W["GND"], src, [], (cy, cx), margin=3.0, goal_override=goal_fn,
                              layers_ok=(li,))
        if path is None:
            r.failed.append(("/GND", p["ref"], p["num"]))
            print("   no GND via:", p["ref"], p["num"], flush=True)
            continue
        l, y, x = path[-1]
        xm, ym = to_mm(y + win[0], x + win[1])
        if not any(math.dist((xm, ym), (v["x"], v["y"])) < VIA_R for v in b.via_list if v["net"] == "/GND"):
            b.add_via("/GND", y + win[0], x + win[1])
        n_ok += 1
    return n_ok


def mst_order(pads):
    pts = [(p["x"], p["y"]) for p in pads]
    cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
    first = min(range(len(pts)), key=lambda i: (pts[i][0] - cx) ** 2 + (pts[i][1] - cy) ** 2)
    done, order = {first}, []
    while len(done) < len(pts):
        # two pins of one fine-pitch IC never link directly: a track along the pin row walls in the pins between
        best = min(((math.dist(pts[i], pts[j]) + (100 if pads[i]["ref"] == pads[j]["ref"] in HALO_ICS else 0), i, j)
                    for i in done for j in range(len(pts)) if j not in done))
        _, i, j = best
        order.append((j, i))
        done.add(j)
    return first, order


def route_net(r, b, net, w):
    pads = [p for p in b.pads if p["net"] == net]
    if len(pads) < 2:
        return True
    first, order = mst_order(pads)
    tree = set(pad_cells(pads[first], erode=False))
    ok = True
    for j, i in order:
        p = pads[j]
        mine = pad_cells(p, erode=False)
        if tree.intersection(mine):          # overlapping copper (exposed pad and its vias)
            tree.update(mine)
            continue
        tgt = to_cell(pads[i]["x"], pads[i]["y"])
        path, win = r.connect(net, w, pad_cells(p), list(tree) + track_cells(b, net), tgt)
        if path is None:
            r.failed.append((net, p["ref"], p["num"]))
            r.fail_pads.append((net, p, pads[i]))
            print("   no path:", net, p["ref"], p["num"], "->", pads[i]["ref"], pads[i]["num"], flush=True)
            ok = False
            continue
        tree.update(mine)
    return ok


def track_cells(b, net):
    out = []
    for t in b.tracks:
        if t["net"] != net or t["fixed"]:     # fan-out copper joins the tree with its own pad
            continue
        li = LAYERS.index(t["layer"])
        for (xa, ya), (xb, yb) in zip(t["pts"], t["pts"][1:]):
            n = max(1, int(math.hypot(xb - xa, yb - ya) / G))
            for k in range(n + 1):
                y, x = to_cell(xa + (xb - xa) * k / n, ya + (yb - ya) * k / n)
                out.append((li, y, x))
    for v in b.via_list:
        if v["net"] == net and not v["fixed"]:
            y, x = to_cell(v["x"], v["y"])
            out += [(li, y, x) for li in range(3)]
    return out


# Panel bus, laid out by hand on In2: the module's pin order already matches the FH12 order once the FH12 vias
# sit right of its pads, so 19 lanes run without crossings down a via-free corridor along the left edge.
LANE_X0, LANE = 135.35, 0.32
BUS_LANES = ["/LEH", "/STH"] + [f"/D{d}" for d in range(15, 7, -1)] + [f"/D{d}" for d in range(7, -1, -1)] + ["/CKH"]
STAIR_Y = 27.0          # first turn below the module's bottom-row vias (y 26.2)
RIGHT_X = 152.3         # right-column lanes drop past the module's right-column vias (x 151.75)


def bus_paths(b):
    fixed = {}
    for v in b.via_list:
        if v["fixed"]:
            fixed.setdefault(v["net"], []).append((v["x"], v["y"]))
    paths = {}
    n_bottom = 8
    for i, net in enumerate(BUS_LANES):
        vias = sorted(fixed[net], key=lambda q: q[1])
        assert len(vias) == 2, (net, vias)
        (ux, uy), (jx, jy) = vias                      # module end (top), FH12 end
        x = round(LANE_X0 + LANE * i, 3)
        if i < 2:                                      # module left column
            pts = [(ux, uy), (x, uy)]
        elif i < 2 + n_bottom:                         # module bottom row: staircase
            yh = round(STAIR_Y + LANE * (i - 2), 3)
            pts = [(ux, uy), (ux, yh), (x, yh)]
        else:                                          # module right column: out right, down, then under the staircase
            m = i - 2 - n_bottom
            xr = round(RIGHT_X + LANE * m, 3)
            yr = round(STAIR_Y + LANE * (n_bottom + m) + 0.06, 3)
            pts = [(ux, uy), (xr, uy), (xr, yr), (x, yr)]
        pts += [(x, jy), (jx, jy)]
        paths[net] = pts
    return paths


def route_bus(b):
    li = LAYERS.index("In2")
    for net, pts in bus_paths(b).items():
        n = b.nid[net]
        for a, c in zip(pts, pts[1:]):
            m = np.zeros((NY, NX), bool)
            capsule(m, a, c, SIGNAL_W / 2 + CLR)
            o = b.owner[li][m]
            bad = ((o != n) & (o != -1)).any() or b.edge[m].any()
            assert not bad, f"bus lane {net} {a}->{c} clashes with " + str({b.nets[k] for k in np.unique(o) if k >= 0 and k != n})
        b.add_track(net, li, pts, SIGNAL_W, fixed=True)
    b.gnd_vias()                                # after the bus, so no via lands on a lane
    b.base = [o.copy() for o in b.owner]       # rip-up restores to this: the bus and GND vias stay
    return set(BUS_LANES)


def run_pass(priority):
    """Panel bus first (in FH12 pin order, so it nests), then power, then the rest by span; GND stubs last."""
    t0 = time.time()
    b = Board(json.load(open(BUILD / "geom.json")))
    r = Router(b)
    done = route_bus(b)
    nets = [n for n in b.nets if n != "/GND" and not n.startswith("unconnected") and n not in done]
    span, refs = {}, {}
    for net in nets:
        ps = [p for p in b.pads if p["net"] == net]
        refs[net] = {p["ref"] for p in ps}
        span[net] = max(math.dist((a["x"], a["y"]), (c["x"], c["y"])) for a in ps for c in ps) if len(ps) > 1 else 0
    j2pin = {p["net"]: int(p["num"]) for p in b.pads if p["ref"] == "J2" and p["num"].isdigit()}
    bus = sorted([n for n in nets if {"U1", "J2"} <= refs[n]], key=lambda n: j2pin[n])
    BUS.update(bus)
    power = sorted([n for n in nets if n.lstrip("/") in POWER_W and n not in bus], key=lambda n: -POWER_W[n.lstrip("/")])
    signal = sorted([n for n in nets if n not in power and n not in bus], key=lambda n: span[n])
    rest = sorted(power + signal, key=lambda n: span[n])     # short local links first, long runs last
    order = [n for n in priority if n in nets] + [n for n in bus + rest if n not in priority]
    route_queue(r, b, order)
    n = route_gnd(r, b)
    print("GND stubs", n, round(time.time() - t0, 1), "s")
    return b, r


def route_queue(r, b, order):
    """Route nets in order; a net that fails rips up the nets in its way, goes again first, and they follow."""
    queue, ripped = list(order), {}
    while queue:
        net = queue.pop(0)
        t1 = time.time()
        STATS["nodes"] = 0
        ok = route_net(r, b, net, POWER_W.get(net.lstrip("/"), SIGNAL_W))
        if ok:
            continue
        print(f"{net:16s} FAIL {time.time() - t1:5.1f}s {STATS['nodes']:>9d} nodes", flush=True)
        # rip up whoever crowds the failing pins, route this net first, then put them back in the queue
        ends = [q for f in r.fail_pads if f[0] == net for q in f[1:]]
        cand = [x for f in r.fail_pads if f[0] == net
                for x in r.path_blockers(net, POWER_W.get(net.lstrip("/"), SIGNAL_W), f[1], f[2])]
        blk = [x for x in dict.fromkeys(cand + b.blockers(net, ends)) if x != "/GND" and ripped.get(x, 0) < RIP_MAX][:4]
        if not blk or ripped.get(net, 0) >= RIP_MAX:
            continue
        r.failed = [f for f in r.failed if f[0] != net]
        r.fail_pads = [f for f in r.fail_pads if f[0] != net]
        for x in [net] + blk:
            b.remove_net(x)
            ripped[x] = ripped.get(x, 0) + 1
            r.failed = [f for f in r.failed if f[0] != x]
            r.fail_pads = [f for f in r.fail_pads if f[0] != x]
        print("   rip up", blk, flush=True)
        queue = [net] + blk + [q for q in queue if q not in blk]


def seg_dist(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L2))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def prune(tracks, vias, pads, tol=0.03):
    """Drop fan-out copper no route uses (DRC via_dangling / track_dangling): a via must join two layers,
    a track end must touch copper of its net. A stub a route joins midway is cut back to that point."""
    padp = {}
    for p in pads:
        padp.setdefault(p["net"], []).append((MPath(p["poly"][0]), LAYERS if not p["smd"] else p["layers"]))
    changed = True
    while changed:
        changed = False
        by = {}
        for t in tracks:
            by.setdefault((t["net"], t["layer"]), []).append(t)

        def on_copper(pt, net, lay, skip=None):
            if any(math.dist(pt, (v["x"], v["y"])) < VIA_R - 0.01 for v in vias if v["net"] == net):
                return True
            for t in by.get((net, lay), []):
                if t is not skip and any(seg_dist(pt, a, b) < tol for a, b in zip(t["pts"], t["pts"][1:])):
                    return True
            return any(lay in ls and path.contains_point(pt) for path, ls in padp.get(net, []))
        for v in list(vias):
            pt = (v["x"], v["y"])
            used = {lay for lay in LAYERS for t in by.get((v["net"], lay), [])
                    if any(seg_dist(pt, a, b) < VIA_R - 0.01 for a, b in zip(t["pts"], t["pts"][1:]))}
            used |= {lay for path, ls in padp.get(v["net"], []) if path.contains_point(pt) for lay in ls}
            if v["net"] == "/GND":
                used.add("In1")                          # the plane
            if len(used) < 2:
                vias.remove(v)
                changed = True
        for t in list(tracks):
            for end in (0, -1):
                pts = t["pts"] if end == 0 else t["pts"][::-1]
                if on_copper(tuple(pts[0]), t["net"], t["layer"], t):
                    continue
                # walk in from the loose end to the first point where other copper of the net joins
                cut = None
                for i, (a, b) in enumerate(zip(pts, pts[1:])):
                    ends = [tuple(q) for o in by.get((t["net"], t["layer"]), []) if o is not t
                            for q in (o["pts"][0], o["pts"][-1])] + \
                           [(v["x"], v["y"]) for v in vias if v["net"] == t["net"]]
                    hit = [q for q in ends if seg_dist(q, a, b) < tol]
                    if hit:
                        q = min(hit, key=lambda q: math.dist(q, a))
                        cut = [list(q)] + [list(x) for x in pts[i + 1:]]
                        break
                tracks.remove(t)
                if cut and len(cut) >= 2 and math.dist(cut[0], cut[-1]) > tol:
                    t2 = dict(t, pts=cut if end == 0 else cut[::-1])
                    tracks.append(t2)
                changed = True
                break
    # KiCad DRC calls a track end on the middle of another segment dangling: split the host segment there
    for t in tracks:
        for q in (t["pts"][0], t["pts"][-1]):
            for o in tracks:
                if o is t or o["net"] != t["net"] or o["layer"] != t["layer"]:
                    continue
                for i, (a, b) in enumerate(zip(o["pts"], o["pts"][1:])):
                    if seg_dist(q, a, b) < tol and math.dist(q, a) > tol and math.dist(q, b) > tol:
                        o["pts"].insert(i + 1, list(q))
                        break
    return tracks, vias


def main():
    """Route; nets that fail go first in the next pass. Keeps the pass with the fewest failures."""
    t0 = time.time()
    priority, best = [], None
    for k in range(4):
        b, r = run_pass(priority)
        bad = list(dict.fromkeys(n for n, _, _ in r.failed))
        print(f"pass {k}: {len(bad)} nets failed {bad} ({round(time.time() - t0)} s)", flush=True)
        if best is None or len(r.failed) < len(best[1].failed):
            best = (b, r)
            tr, vi = prune([dict(t) for t in b.tracks], [dict(v) for v in b.via_list], b.pads)
            print(f"   pruned {len(b.tracks) - len(tr)} tracks, {len(b.via_list) - len(vi)} vias", flush=True)
            json.dump(dict(tracks=tr, vias=vi), open(BUILD / "routes.json", "w"))
        if not bad:
            break
        priority = bad + [n for n in priority if n not in bad]
    b, r = best
    print("failed:", r.failed)
    print("total", round(time.time() - t0, 1), "s", len(b.tracks), "tracks", len(b.via_list), "vias")
    bad = [n for n in dict.fromkeys(n for n, _, _ in r.failed) if n != "/GND"]
    return repair(bad) if bad else (1 if r.failed else 0)


def repair(nets, rounds=3):
    """Reload routes.json and close the open nets one at a time: rip up one or two nets on the net's coarse path,
    route the net, then the ripped ones. Kept only if all of them route, else undone.   python route.py --repair NET.."""
    b = Board(json.load(open(BUILD / "geom.json")))
    r = Router(b)
    BUS.update(n for n in b.nets if {"U1", "J2"} <= {p["ref"] for p in b.pads if p["net"] == n})
    route_bus(b)
    rj = json.load(open(BUILD / "routes.json"))
    for t in rj["tracks"]:
        if not t["fixed"]:
            b.add_track(t["net"], LAYERS.index(t["layer"]), [tuple(p) for p in t["pts"]], t["w"])
    for v in rj["vias"]:
        if not v["fixed"]:
            b.add_via(v["net"], *to_cell(v["x"], v["y"]))
    width = lambda n: POWER_W.get(n.lstrip("/"), SIGNAL_W)
    open_ = list(nets)
    for k in range(rounds):
        still = []
        for net in open_:
            r.failed, r.fail_pads = [], []
            b.remove_net(net)
            if route_net(r, b, net, width(net)):
                print("repaired", net, flush=True)
                continue
            cand = list(dict.fromkeys(x for _, p, q in r.fail_pads for x in r.path_blockers(net, width(net), p, q)
                                      if x not in ("/GND", net)))[:6]
            combos = [[c] for c in cand] + [[a, c] for i, a in enumerate(cand[:4]) for c in cand[i + 1:4]]
            for combo in combos:
                snap = b.snapshot()
                for x in [net] + combo:
                    b.remove_net(x)
                r.failed, r.fail_pads = [], []
                if all(route_net(r, b, x, width(x)) for x in [net] + combo):
                    print("repaired", net, "by rerouting", combo, flush=True)
                    break
                b.restore(snap)
            else:
                still.append(net)
                print("still open", net, flush=True)
        print(f"repair round {k}: open {still}", flush=True)
        progress = len(still) < len(open_)
        if progress:
            tr, vi = prune([dict(t) for t in b.tracks], [dict(v) for v in b.via_list], b.pads)
            json.dump(dict(tracks=tr, vias=vi), open(BUILD / "routes.json", "w"))
            print("   routes.json written", flush=True)
        open_ = still
        if not open_ or not progress:       # a round without progress would only repeat itself
            break
    return 1 if open_ else 0


if __name__ == "__main__":
    sys.exit(repair(sys.argv[2:]) if sys.argv[1:2] == ["--repair"] else main())
