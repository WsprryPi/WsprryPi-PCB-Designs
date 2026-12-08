"""Replay a recorded RF sweep case and print calculated and recorded values."""
import argparse
import csv
import ctypes.util
import json
import os
from pathlib import Path
import tarfile

import numpy as np

from simulate import Spice

TESTING = Path(__file__).resolve().parent
PINS = (3, 5, 7, 9, 12, 14, 16, 18)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="case identifier from results/cases.csv")
    args = parser.parse_args()
    with (TESTING / "results/cases.csv").open(newline="") as source:
        row = next((r for r in csv.DictReader(source) if r["case"] == args.case), None)
    if row is None:
        parser.error("unknown sweep case")

    with tarfile.open(TESTING / "decks.tar.xz") as archive:
        lines = archive.extractfile(args.case + ".cir").read().decode().splitlines()
    factors = json.loads((TESTING / "timestep-factors.json").read_text())
    transient = next(i for i, line in enumerate(lines) if line.startswith(".tran "))
    fields = lines[transient].split()
    end = float(fields[2])
    fields[1] = fields[4] = str(float(fields[4]) * factors.get(args.case, 1))
    lines[transient] = " ".join(fields)

    library = os.environ.get("NGSPICE_LIBRARY") or ctypes.util.find_library("ngspice")
    if not library:
        library = "/Applications/KiCad/KiCad.app/Contents/Frameworks/libngspice.0.dylib"
    spice = Spice(library)
    spice.run(lines, args.case)
    time = spice.vec("time")
    freq = float(row["frequency_Hz"])
    if time[-1] < end - .001 / freq:
        raise RuntimeError("Transient ended before the measurement window")
    start = end - 4 / freq
    samples = np.linspace(start, end, 8001)
    voltage = np.interp(samples, time, spice.vec("observed"))
    fundamental = np.trapezoid(voltage * np.exp(-2j * np.pi * freq * samples), samples) * freq / 2
    power = 10 * abs(fundamental) ** 2
    print(f"Filtered power {power:.6f} mW (recorded {float(row['power_mW']):.6f})")
    for i, pin in enumerate(PINS):
        peak = 1000 * max(abs(spice.vec(f"vs{i}#branch")[time >= start]))
        recorded = float(row[f"pin{pin}_mA"])
        print(f"Pin {pin:2} peak {peak:.6f} mA (recorded {recorded:.6f})")


if __name__ == "__main__":
    main()
