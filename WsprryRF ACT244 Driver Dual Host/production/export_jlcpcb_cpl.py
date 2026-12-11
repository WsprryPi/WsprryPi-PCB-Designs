"""Generate the ACT244 top-side JLCPCB placement file from the saved KiCad project."""
import csv
import io
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET

project = Path(__file__).resolve().parents[1]
base = project / project.name
cli = shutil.which("kicad-cli") or "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
output = project / "jlcpcb/production_files/CPL.csv"

with tempfile.TemporaryDirectory() as temp:
    netlist = Path(temp) / "net.xml"
    positions = Path(temp) / "positions.csv"
    subprocess.run([cli, "sch", "export", "netlist", "--format", "kicadxml", "-o",
                    netlist, base.with_suffix(".kicad_sch")], check=True)
    subprocess.run([cli, "pcb", "export", "pos", "--side", "front", "--units", "mm",
                    "--format", "csv", "--smd-only", "--exclude-dnp", "-o", positions,
                    base.with_suffix(".kicad_pcb")], check=True)
    parts = {part.attrib["ref"]: part for part in ET.parse(netlist).findall(".//components/comp")}
    result = io.StringIO(newline="")
    writer = csv.writer(result, lineterminator="\n")
    writer.writerow(["Designator", "Mid X", "Mid Y", "Rotation", "Layer"])
    with positions.open(newline="") as source:
        for row in csv.DictReader(source):
            ref = row["Ref"]
            part = parts[ref]
            rotation = float(row["Rot"])
            rotation_offset = part.findtext("fields/field[@name='FT Rotation Offset']", "0")
            angle = (rotation + float(rotation_offset)) % 360
            x, y = row["PosX"], row["PosY"]
            position_offset = part.findtext("fields/field[@name='FT Position Offset']", "").strip()
            if position_offset:
                try:
                    dx, dy = map(float, position_offset.split(","))
                    if not (math.isfinite(dx) and math.isfinite(dy)):
                        raise ValueError
                except ValueError as exc:
                    raise ValueError(f"{ref}: invalid FT Position Offset {position_offset!r}") from exc
                # The displacement follows the footprint's native orientation.
                radians = math.radians(rotation)
                cosine, sine = math.cos(radians), math.sin(radians)
                x = f"{float(x) + dx * cosine - dy * sine:.6f}"
                y = f"{float(y) + dx * sine + dy * cosine:.6f}"
            writer.writerow([ref, x, y, angle, "Top"])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(result.getvalue().encode())
