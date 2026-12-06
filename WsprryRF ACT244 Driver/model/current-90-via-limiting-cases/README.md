# Limiting cases on the 90-via ACT244 carrier

Saved PCB SHA-256 `a7b1612655c46823e974300f898d153434e905c77b17dd8ef9d0eea885c9b483`. The snapshot contains 90 ground vias, all 0.60 mm diameter with 0.30 mm drill. RF track geometry and pad placements matched the prior 1.35 mm trial. The pour, via and ground-pad geometry was read from the saved board, and the RF parasitics and 0.10 mm ground-return mesh were extracted again.

The old full sweep identified the two limiting cases per band. This check repeats those tolerance and mismatch conditions with the 5.0 V driver, eight 34.8 Ω ±1% outputs, C7/C8 at the archived corners, the 120 µH 2:3 transformer, and the original filters. Both current cases also ran at an alternate timestep. Extrema include all six completed transients.

| Band | Lowest filtered mW | Highest pin mA | Pin | Meets both limits in tested cases |
|---|---:|---:|---:|---|
| 2200 m | 112.42953 | 23.816427 | 5 | Yes |
| 6 m | 101.03754 | 23.085692 | 5 | Yes |

[All cases, component corners and pin currents](cases.csv) · [Solved decks, geometry and exact PCB](simulation.tar.gz).
