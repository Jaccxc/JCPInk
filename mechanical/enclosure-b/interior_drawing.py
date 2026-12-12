"""Grip interior layout drawing: top view plus two cross-sections -> renders/interior.png.

Run after enclosure_b.py changes:  python interior_drawing.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from build123d import Axis

import enclosure_b as eb

plt.rcParams["font.family"] = ["Microsoft JhengHei", "sans-serif"]

frame = eb.front_frame()
core, skin = eb.grip_cover()
d = eb.dummies()
back = d.pop("back_plate")
caps = sum((eb.Pos(eb.KEY_CX, ky, 0) * eb.key_cap() for ky in eb.KEY_YS[1:]),
           eb.Pos(eb.KEY_CX, eb.KEY_YS[0], 0) * eb.key_cap())

STYLE = {  # name: (fill, label)
    "frame": ("#9a9a96", "前框 PETG"), "core": ("#7f8c8d", "握把蓋 PETG"), "skin": ("#3f6b5a", "TPU 外皮"),
    "back": ("#b8b8b4", "背板 PETG"), "caps": ("#555555", "按鍵帽"),
    "panel": ("#d9d2c3", "面板（預留 3.5）"), "board": ("#2e8b57", "主板 0.8"),
    "module": ("#c0392b", "ESP32-S3 模組"), "battery": ("#e1a33b", "電池"),
    "key_switches": ("#34495e", "翻頁鍵開關"), "menu_switch": ("#34495e", None),
    "power_switch": ("#34495e", "電源 / Menu 側鍵"), "usb_c": ("#8e44ad", "USB-C"),
    "fh12_40": ("#2980b9", "40P 面板排線座"),
}
SOLIDS = {"frame": frame, "core": core, "skin": skin, "back": back, "caps": caps, **d}


def section(solid, y):
    """Polygons (x, z) of the solid cut at plane y."""
    cut = solid & eb.box(-5, y - 0.005, -5, 175, 0.01, 20)
    out = []
    for f in cut.faces().filter_by(Axis.Y):
        if f.center().Y > y:
            continue
        w = f.outer_wire()
        out.append(np.array([(p.X, p.Z) for p in (w.position_at(t) for t in np.linspace(0, 1, 240))]))
    return out


fig = plt.figure(figsize=(13, 9.5))
gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.35])
top = fig.add_subplot(gs[:, 0])
secs = [fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, 1])]

# top view (from the back), grip only
ol = np.array([(p.X, p.Y) for p in (eb.O.faces()[0].outer_wire().position_at(t) for t in np.linspace(0, 1, 400))])
top.plot(ol[:, 0], ol[:, 1], color="#333", lw=1.2)
top.axvline(eb.GRIP_X0, color="#999", ls="--", lw=0.8)
top.text(eb.GRIP_X0 - 1, 186.5, "握把起點 x121", ha="right", fontsize=8, color="#666")
for name in ("panel", "board", "battery", "module", "key_switches", "menu_switch", "power_switch",
             "usb_c", "fh12_40"):
    color, _ = STYLE[name]
    for s in d[name].solids():
        bb = s.bounding_box()
        top.add_patch(plt.Rectangle((bb.min.X, bb.min.Y), bb.size.X, bb.size.Y, fc=color,
                                    ec="k", lw=0.5, alpha=0.35 if name in ("panel", "board") else 0.8))
c = plt.Circle((eb.MODULE[0] + 9, eb.MODULE[1] + 3), 10, fc="none", ec="#c0392b", ls=":", lw=1)
top.add_patch(c)
top.text(eb.MODULE[0] + 9, -6, "天線淨空 r10", ha="center", fontsize=8, color="#c0392b")
for txt, x, y in (("ESP32-S3\n模組(背面)", 144.5, 15), (f"電池 {eb.BATTERY[4]:.1f}×{eb.BATTERY[2]:.0f}×{eb.BATTERY[3]:.0f}\n(主板背面)", eb.BATTERY[0], 120),
                  ("40P 排線座", 128, 161), ("USB-C", 144, 191), ("電源", 166, 20), ("Menu", 166, 92),
                  ("翻頁鍵", 128, 92), ("面板", 112, 60)):
    top.text(x, y, txt, ha="center", va="center", fontsize=8)
for yy in (15, 92):
    top.axhline(yy, color="#c0392b", lw=0.6, ls="-.")
    top.text(171, yy, f"剖面 y{yy}", fontsize=8, color="#c0392b", va="center")
top.set_xlim(100, 178)
top.set_ylim(196, -12)
top.set_aspect("equal")
top.set_title("握把俯視（從正面看，單位 mm）", fontsize=11)
top.set_xlabel("x")
top.set_ylabel("y（從上緣往下）")

for ax, y, title in ((secs[0], 15.0, "剖面 y15：模組區"), (secs[1], 92.0, "剖面 y92：電池 + 按鍵區")):
    for name, solid in SOLIDS.items():
        for poly in section(solid, y):
            ax.fill(poly[:, 0], poly[:, 1], fc=STYLE[name][0], ec="k", lw=0.4,
                    alpha=0.5 if name == "panel" else 0.9)
    ax.set_xlim(112, 164)
    ax.set_ylim(eb.T_GRIP + 1.5, -2.5)
    ax.set_aspect("equal")
    ax.set_title(title + "（上 = 正面）", fontsize=11)
    ax.set_xlabel("x")
    ax.set_ylabel("z（往機身內）")
    ax.grid(alpha=0.25)

handles = [plt.Rectangle((0, 0), 1, 1, fc=c, ec="k", lw=0.4) for c, lbl in STYLE.values() if lbl]
fig.legend(handles, [lbl for _, lbl in STYLE.values() if lbl], loc="lower center", ncol=7, fontsize=9,
           frameon=False)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(eb.Path(__file__).parent / "renders" / "interior.png", dpi=130)
print("saved renders/interior.png")
