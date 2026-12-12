"""JLCPCB outputs into ../jlcpcb/: Gerber + drill zip, BOM.csv, CPL.csv.   python fab.py

ROT: per-footprint rotation offsets from KiCad to JLC's part library orientation (checked against the JLC
placement preview; see README). Bottom-side parts: JLC wants the rotation as seen from the bottom.
"""
import csv
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

from design import PARTS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "jlcpcb"
CLI = "D:/Apps/KiCad/bin/kicad-cli.exe"
PCB = ROOT / "mainboard-v1.kicad_pcb"
LAYERS = "F.Cu,In1.Cu,In2.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts"
ROT = {}   # footprint name -> degrees added to KiCad's rotation; filled from the JLC preview check


def run(*args):
    subprocess.run([CLI, *args], check=True, capture_output=True)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    g = OUT / "gerber"
    g.mkdir(parents=True)
    run("pcb", "export", "gerbers", "--layers", LAYERS, "--subtract-soldermask", "-o", str(g) + "/", str(PCB))
    run("pcb", "export", "drill", "--format", "excellon", "--excellon-units", "mm", "--excellon-separate-th",
        "--excellon-oval-format", "route", "--generate-map", "--map-format", "gerberx2", "-o", str(g) + "/", str(PCB))
    with zipfile.ZipFile(OUT / "mainboard-v1-gerber.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(g.iterdir()):
            z.write(f, f.name)

    parts = {p["ref"]: p for p in PARTS}
    groups = {}
    for p in PARTS:
        if p["lcsc"]:
            groups.setdefault((p["value"], p["fp"], p["lcsc"]), []).append(p["ref"])
    nat = lambda r: (re.sub(r"\d", "", r), int(re.sub(r"\D", "", r) or 0))
    with open(OUT / "BOM.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
        for (val, fp, lcsc), refs in sorted(groups.items(), key=lambda kv: nat(kv[1][0])):
            w.writerow([val, ",".join(sorted(refs, key=nat)), fp, lcsc])

    pos = OUT / "pos.csv"
    run("pcb", "export", "pos", "--format", "csv", "--units", "mm", "--side", "both", "-o", str(pos), str(PCB))
    with open(pos, encoding="utf-8") as f, open(OUT / "CPL.csv", "w", newline="", encoding="utf-8") as o:
        w = csv.writer(o)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for row in csv.DictReader(f):
            ref = row["Ref"]
            if not parts.get(ref, {}).get("lcsc"):
                continue
            rot = (float(row["Rot"]) + ROT.get(parts[ref]["fp"], 0)) % 360
            w.writerow([ref, row["PosX"], row["PosY"], "Top" if row["Side"] == "top" else "Bottom", f"{rot:g}"])
    pos.unlink()
    print("BOM lines", len(groups), "placed parts", sum(len(v) for v in groups.values()))


if __name__ == "__main__":
    main()
