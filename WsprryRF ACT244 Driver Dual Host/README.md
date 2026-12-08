# WsprryRF ACT244 Driver Dual Host

This Pi/Pico carrier uses a 5 V ACT244 driver (U21), 36.5 Ω at each of its eight outputs (R23–R30), 9 pF at C32, and 10 pF at C33. The host TX LED D41 connects through R41 (270 Ω, LCSC C17590), and S41 is the active-low button. Pico header U12 pin 33 (AGND) connects to GND.

The [project-local KiCad library](libraries/README.md) contains the symbols, footprints, and models for this board. Manufacturing drawings, plots, and KiCad BOM exports belong in `production/`. Run `python3 production/export_jlcpcb_cpl.py` to write the current top-side placement file to `jlcpcb/production_files/CPL.csv`.

KiCad 10.0.6 reported zero ERC errors or warnings, zero DRC violations, zero unconnected pads, and zero schematic parity issues. [DRC and parity](testing/results/drc.rpt) · [ERC](testing/results/erc.rpt)

## Winding T31

Use two lengths of **28 AWG heavy-build magnet wire** on a **Fair-Rite 2843001502** binocular core. Use a different enamel color for each winding, or tag the leads. Leave extra length on the secondary for five additional turns. [Fair-Rite core datasheet](https://fair-rite.com/printer_friendly_datasheet.php?part=2843001502)

1. Mark the starting end of each wire before winding. These are the dotted leads for pads 2 and 4.
2. Wind the two wires side by side for **10 turns**. Count one turn each time the pair passes through one bore and returns through the other. Set the primary finish lead aside.
3. Continue with the secondary alone for **5 more turns** in the same direction. The finished primary has **10 turns**, and the secondary has **15 turns**.
4. Strip and tin the four ends. Before installation, check continuity within each winding and isolation between windings. With the secondary open, measure the primary inductance at **137.5 kHz**. The design target is **120 µH**.

Solder each lead to its own T31 pad.

| T31 pad | Winding lead | Board connection |
| --- | --- | --- |
| 1 (square) | Primary finish | GND |
| 2 | Primary start (dotted) | Driver side |
| 3 | Secondary finish | GND |
| 4 | Secondary start (dotted) | RF_OUT to J31 |

## RF simulation

The sweep at commit `ca5c04e` used the Pi 5 2 mA drive setting, a 120 µH, 2:3 transformer model, and a filtered 50 Ω load. All 1,056 cases across 71 frequencies on 14 bands passed. The highest peak pin current was 23.9463 mA on driver pin 3 at 28.1257 MHz. The lowest fundamental output was 100.6464 mW at 50.2942 MHz. The sweep predates the host-control wiring changes and reannotation. Hardware qualification remains open. [Test inputs and replay instructions](testing/README.md) · [Simulated board checksum](testing/results/board.sha256) · [Band summary](testing/results/band-extrema.csv) · [Per-case results](testing/results/cases.csv)
