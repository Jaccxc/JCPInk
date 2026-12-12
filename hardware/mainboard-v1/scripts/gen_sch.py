"""Write mainboard-v1.kicad_sch from design.py: one sheet, every pin tied to a net label.

Groups follow design.py order (an IC, then the passives defined after it).  python gen_sch.py
"""
import re
import uuid
from pathlib import Path

from design import FLAGS, PARTS

ROOT = Path(__file__).resolve().parents[1]
NAME = "mainboard-v1"
NS = uuid.UUID("6c1f0a3e-8b55-4c51-9a8e-0f4e1d2c3b4a")
SCH_UUID = str(uuid.uuid5(NS, "sheet"))


def uid(*k):
    return str(uuid.uuid5(NS, "/".join(map(str, k))))


def sym_defs():
    text = (ROOT / "JCPInk.kicad_sym").read_text(encoding="utf-8")
    defs, pins = {}, {}
    for m in re.finditer(r'\n\t\(symbol "([^"]+)"\n([\s\S]*?)\n\t\)(?=\n)', text):
        name, body = m.group(1), m.group(2)
        defs[name] = f'\t\t(symbol "JCPInk:{name}"\n' + body.replace("\n", "\n\t") + "\n\t\t)\n"
        pins[name] = {pm.group(5): (float(pm.group(2)), float(pm.group(3)), int(pm.group(4)))
                      for pm in re.finditer(r'\(pin (\w+) line \(at ([-\d.]+) ([-\d.]+) (\d+)\).*?\(number "([^"]+)"',
                                            body)}
    return defs, pins


def g(v):
    return round(v / 2.54) * 2.54


def fx(v):
    return f"{round(v, 3):g}"


def label(net, x, y, ang):
    just = "right" if ang in (180, 270) else "left"
    return (f'\t(label "{net}" (at {fx(x)} {fx(y)} {ang}) (effects (font (size 1.27 1.27)) (justify {just} bottom)) '
            f'(uuid "{uid("lbl", net, fx(x), fx(y))}"))\n')


def wire(x1, y1, x2, y2):
    return (f'\t(wire (pts (xy {fx(x1)} {fx(y1)}) (xy {fx(x2)} {fx(y2)})) (stroke (width 0) (type default)) '
            f'(uuid "{uid("w", fx(x1), fx(y1), fx(x2), fx(y2))}"))\n')


def place(p, x, y, pins, lib="JCPInk", hide_ref=False):
    ref = p["ref"]
    small = p["sym"] in TWO
    rx, ry, vy = (x + 2.54, y - 1.27, y + 1.27) if small else (x, y - p["_top"] - 3, y - p["_bot"] + 3)
    props = [("Reference", ref, rx, ry, hide_ref), ("Value", p["value"], rx, vy, False),
             ("Footprint", f'JCPInk:{p["fp"]}' if p.get("fp") else "", x, y, True),
             ("Datasheet", "", x, y, True), ("Description", "", x, y, True)]
    if p.get("lcsc"):
        props.append(("LCSC", p["lcsc"], x, y, True))
    out = (f'\t(symbol (lib_id "{lib}:{p["sym"]}") (at {fx(x)} {fx(y)} 0) (unit 1) (exclude_from_sim no) '
           f'(in_bom {"yes" if p.get("lcsc") else "no"}) (on_board {"no" if ref.startswith("#") else "yes"}) (dnp no)\n'
           f'\t\t(uuid "{uid("sym", ref)}")\n')
    for k, v, px, py, hide in props:
        just = " (justify left)" if small and k in ("Reference", "Value") else ""
        out += (f'\t\t(property "{k}" "{v}" (at {fx(px)} {fx(py)} 0) {"(hide yes) " if hide else ""}'
                f'(effects (font (size 1.27 1.27)){just}))\n')
    for num in pins:
        out += f'\t\t(pin "{num}" (uuid "{uid("pin", ref, num)}"))\n'
    out += (f'\t\t(instances (project "{NAME}" (path "/{SCH_UUID}" (reference "{ref}") (unit 1))))\n\t)\n')
    return out


TWO = {"R", "C", "L", "D_Schottky"}


def main():
    defs, pins = sym_defs()
    body, used = [], set()
    # group: IC + following passives
    groups, cur = [], None
    for p in PARTS:
        if p["sym"] not in TWO or cur is None:
            cur = [p]
            groups.append(cur)
        else:
            cur.append(p)
    col_x, y, colw, ymax = 30.0, 30.0, 175.0, 800.0
    for grp in groups:
        head = grp[0]
        ps = pins[head["sym"]]
        ys = [v[1] for v in ps.values()]
        head["_top"], head["_bot"] = max(ys), min(ys)
        npass = len(grp) - 1
        h = (max(ys) - min(ys)) + 12 + (((npass + 11) // 12) * 30 if npass else 0)
        if y + h > ymax:
            col_x, y = col_x + colw, 30.0
        hx, hy = g(col_x + 55), g(y + max(ys) + 6)
        items = [(head, hx, hy)]
        for i, q in enumerate(grp[1:]):
            items.append((q, g(col_x + 8 + (i % 12) * 12.7), g(y + (max(ys) - min(ys)) + 22 + (i // 12) * 30)))
        for q, x, yy in items:
            sp = pins[q["sym"]]
            q.setdefault("_top", 0)
            q.setdefault("_bot", 0)
            used.add(q["sym"])
            body.append(place(q, x, yy, [n for n, *_ in q["pins"]]))
            for n, nm, t, net, side in q["pins"]:
                px, py, ang = sp[n]
                X, Y = x + px, yy - py
                if net is None:
                    body.append(f'\t(no_connect (at {fx(X)} {fx(Y)}) (uuid "{uid("nc", q["ref"], n)}"))\n')
                    continue
                dx, dy, la = {0: (-2.54, 0, 180), 180: (2.54, 0, 0), 270: (0, -2.54, 90), 90: (0, 2.54, 270)}[ang]
                body.append(wire(X, Y, X + dx, Y + dy))
                body.append(label(net, X + dx, Y + dy, la))
        y += h + 8
    # power flags
    used.add("PWR_FLAG")
    for i, net in enumerate(FLAGS):
        x, yy = g(col_x + colw + 10 + i * 20), g(40.0)
        q = dict(ref=f"#FLG0{i + 1}", value="PWR_FLAG", sym="PWR_FLAG", fp="", lcsc="", _top=3, _bot=0)
        body.append(place(q, x, yy, ["1"]))
        body.append(wire(x, yy, x, yy + 2.54))
        body.append(label(net, x, yy + 2.54, 270))
    lib = "\t(lib_symbols\n" + "".join(defs[s] for s in sorted(used)) + "\t)\n"
    sch = (f'(kicad_sch\n\t(version 20250610)\n\t(generator "jcpink_gen_sch")\n\t(generator_version "10.0")\n'
           f'\t(uuid "{SCH_UUID}")\n\t(paper "A0")\n'
           f'\t(title_block (title "JCPInk mainboard V1") (date "2026-12-12") (rev "1.0") '
           f'(company "JCPInk (CC-BY-SA-4.0, derived from EPDiy V7)"))\n'
           + lib + "".join(body)
           + f'\t(sheet_instances (path "/" (page "1")))\n\t(embedded_fonts no)\n)\n')
    (ROOT / f"{NAME}.kicad_sch").write_text(sch, encoding="utf-8")
    pro = ROOT / f"{NAME}.kicad_pro"
    if not pro.exists():
        pro.write_text('{"meta": {"filename": "%s.kicad_pro", "version": 3}}\n' % NAME, encoding="utf-8")
    print("schematic:", len(PARTS), "parts")


if __name__ == "__main__":
    main()
