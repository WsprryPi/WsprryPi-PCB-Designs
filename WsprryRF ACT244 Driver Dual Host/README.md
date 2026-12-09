# WsprryRF ACT244 Driver Dual Host

This Pi/Pico carrier uses a 5 V ACT244 driver (U21), 33 Ω at each of its eight outputs (R23–R30), and a 4.435 mm long, 0.65 mm wide front-copper trace from C31 pad 2 to T31 pad 2. The host TX LED D41 connects through R41 (270 Ω, LCSC C17590), and S41 is the active-low button. Pico header U12 pin 33 (AGND) connects to GND.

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

The 33 Ω board at commit `a0d5520` passed all 1,056 simulated cases across 71 frequencies on 14 bands. The sweep used Pi 5 GPIO drive at 2 mA, a 120 µH, 2:3 transformer model, and a filtered 50 Ω load. Hardware qualification remains open. [Full sweep results, including all eight pin currents](testing/results/full-sweep-a0d5520.csv)

| Worst case | Band and frequency | Simulated result | Margin |
| --- | --- | ---: | ---: |
| Lowest filtered fundamental power | 6 m, 50.2943 MHz | 105.890 mW | 5.890 mW above 100 mW |
| Highest peak ACT244 pin current | 2200 m, 137.5 kHz, pin 18 | 23.657 mA | 0.343 mA below 24 mA |

The archived sweep at `ca5c04e` used 36.5 Ω outputs, the switchback, and both shunt capacitors. [Archived sweep and replay instructions](testing/README.md#archived-sweep)

### Pi 5 and Pico 2 W drive comparison

On **6 m, 10 m, and 12 m**, the drive comparison used each band’s lowest-power and highest-current cases from the archived Pi 5 baseline sweep, plus two additional high-current case IDs on 10 m (eight RF case IDs total). Raising host GPIO drive from **2 mA to 12 mA** increased peak ACT244 output-pin current by **0.180%** and decreased minimum filtered output power by **0.013%**, averaging the percentage changes equally across the two hosts and three bands. The closest case was Pico 2 W at 12 mA on 10 m, with **23.990 mA** on pin 3 against the 24 mA model limit. [Case selection, per-host averages, and clock checks](testing/README.md#host-drive-comparison)
