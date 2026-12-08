"""Generate the ACT244 top-side JLCPCB placement file from the saved KiCad project."""
import csv
import io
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
            offset = parts[ref].findtext("fields/field[@name='FT Rotation Offset']", "0")
            angle = (float(row["Rot"]) + float(offset)) % 360
            writer.writerow([ref, row["PosX"], row["PosY"], angle, "Top"])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(result.getvalue().encode())
