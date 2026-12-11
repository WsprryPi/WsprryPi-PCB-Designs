"""Format the Fabrication Toolkit placements for the factory CPL."""
import csv
import io
from pathlib import Path

project = Path(__file__).resolve().parent
source = project / "production" / "positions.csv"
output = io.StringIO(newline="")
with source.open(encoding="utf-8-sig", newline="") as placements:
    reader = csv.DictReader(placements)
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["Designator", "Mid X", "Mid Y", "Rotation", "Layer"])
    for row in reader:
        writer.writerow([
            row["Designator"],
            f"{float(row['Mid X']):.6f}",
            f"{float(row['Mid Y']):.6f}",
            row["Rotation"],
            row["Layer"].capitalize(),
        ])
(project / "factory-positions.csv").write_bytes(output.getvalue().encode("utf-8"))
