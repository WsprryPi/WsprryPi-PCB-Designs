# ACT244 full-band simulation on the 90-via main PCB

All 1,075 archived WSPR/QRSS scenarios at 71 frequencies were evaluated using the saved main board in this folder. SHA-256 is `7ed5e11517ac04fb45731a528b3bf389549393010e9ba3f66b8944cfbe064093`. The board contains 90 GND vias with 0.60 mm diameter and 0.30 mm drill. The archive includes 40 duplicates whose electrical decks were confirmed identical after copper extraction, yielding 1,035 distinct full-sweep solves.

| Band | Scenarios | Lowest filtered mW | Highest pin mA | U1 pin | Both limits |
|---|---:|---:|---:|---:|---|
| 2200 m | 61 | 112.4295 | 23.8164 | 5 | Pass |
| 630 m | 79 | 110.5392 | 21.7994 | 5 | Pass |
| 160 m | 72 | 110.2954 | 22.1386 | 5 | Pass |
| 80 m | 72 | 109.9653 | 22.1481 | 5 | Pass |
| 60 m | 73 | 109.6396 | 22.0812 | 5 | Pass |
| 40 m | 72 | 109.2915 | 22.0072 | 5 | Pass |
| 30 m | 72 | 108.6809 | 21.9164 | 5 | Pass |
| 22 m | 78 | 108.0117 | 22.0942 | 5 | Pass |
| 20 m | 73 | 107.9059 | 21.5178 | 5 | Pass |
| 17 m | 73 | 107.1304 | 20.5866 | 5 | Pass |
| 15 m | 72 | 106.5475 | 21.5754 | 3 | Pass |
| 12 m | 89 | 105.8038 | 23.5026 | 3 | Pass |
| 10 m | 88 | 105.1971 | 23.7517 | 3 | Pass |
| 6 m | 101 | 101.0375 | 23.0857 | 5 | Pass |

The model uses the saved filled copper, the original RF trace extraction and 0.10 mm ground-return mesh; extracted trace parasitics and ground matrices reproduced the earlier 90-via limiting-case study. The simulated supply is 5.0 V at U1. The archive retains the original drive and mismatch cases, eight 34.8 Ω ±1% output resistors, C7 and C8 at 9.00 ±0.05 pF, the 120 µH 2:3 winding and the populated per-band filter. Power is fundamental power at the 50 Ω load after the filter relative to the output connector ground. Pin current is the greatest absolute current on any output in the final four cycles. Lower limits are strictly >100 mW for power and upper limits strictly <24 mA for pin current. Extrema can occur in different runs.

The table includes the six earlier limiting-case results on identical extracted geometry and any extra switching-edge checks listed in edge-checks.csv. The archive covers WSPR only on 2200 m. The supplemental 22 m window is ISM. These results apply to the simulated cases, and physical qualification is open.

[Per-band extrema and limiting case IDs](band-extrema.csv) · [All archived case results](cases.csv) · [Earlier limiting checks](../current-90-via-limiting-cases/cases.csv) · [Solved decks and matrices](decks.tar.xz) · [Simulated board](simulated.kicad_pcb).
