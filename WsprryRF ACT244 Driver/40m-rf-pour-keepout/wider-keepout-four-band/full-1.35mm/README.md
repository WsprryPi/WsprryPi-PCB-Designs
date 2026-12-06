# Full 1.35 mm keepout ground-aware sweep

All 1,075 archived WSPR/QRSS scenarios were evaluated on PCB SHA-256 c2fc821650c7855366a82f54420b4e5ce2904fce2bfa4c0a8a16f601254db198. Forty scenarios share identical electrical decks with other archive entries after extracting this copper. There are 1,035 distinct full-sweep solves. The combined extrema also retain the 24 prior screening and numerical refinement checks on the same copy. The combined extrema include completed full-sweep edge refinements as well. The supplemental records overlap some archive conditions.

| Band | Archive cases | Minimum filtered mW | Maximum pin mA | U1 pin | Both limits |
|---|---:|---:|---:|---:|---|
| 2200 m | 61 | 112.4255 | 23.9359 | 5 | Pass |
| 630 m | 79 | 110.5347 | 21.9190 | 5 | Pass |
| 160 m | 72 | 110.2885 | 22.4052 | 5 | Pass |
| 80 m | 72 | 109.9552 | 22.4032 | 5 | Pass |
| 60 m | 73 | 109.6257 | 22.3418 | 5 | Pass |
| 40 m | 72 | 109.2739 | 22.2735 | 5 | Pass |
| 30 m | 72 | 108.6562 | 22.1559 | 5 | Pass |
| 22 m | 78 | 107.9776 | 22.3487 | 5 | Pass |
| 20 m | 73 | 107.8700 | 21.8615 | 5 | Pass |
| 17 m | 73 | 107.0817 | 20.7552 | 5 | Pass |
| 15 m | 72 | 106.4883 | 21.7609 | 5 | Pass |
| 12 m | 89 | 105.7301 | 23.6073 | 5 | Pass |
| 10 m | 88 | 105.1107 | 23.8132 | 3 | Pass |
| 6 m | 101 | 100.8456 | 22.9232 | 5 | Pass |

The regulated supply is 5.0 V at the ACT244. The eight 34.8 Ω nominal resistors use the archived ±1% tolerance and mismatch combinations. The model includes the archived clock/drive cases, two 9.00 ±0.05 pF tuning capacitors, the 120 µH 2:3 transformer, detailed routed PCB copper, the 0.10 mm ground extraction and the populated per-band L-C-L filter. Power is fundamental power into 50 Ω relative to the output connector ground. Pin current is the maximum absolute current on any output across the final four simulated cycles. The strict limits are >100 mW and <24 mA. Extrema can occur in different cases.

2200 m has WSPR cases only in this archive. 22 m is supplemental ISM. These sampled frequencies and tolerance scenarios are simulation evidence. The copy retains the eight dangling stitching vias recorded by KiCad 10.0.6 DRC, with zero unconnected items.

[Combined extrema and limiting case IDs](all-checks-summary.csv) · [Full archive results with individual pins](cases.csv) · [Supplemental checks](supplemental.csv) · [Full-sweep decks](decks.tar.xz) · [Screening decks, board copies and DRC](../decks-and-boards.tar.gz).
