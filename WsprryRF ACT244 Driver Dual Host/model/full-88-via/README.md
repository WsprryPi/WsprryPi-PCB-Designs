# ACT244 RF driver, 88-via full-band model

All 2,150 scenario results and 15 supplemental checks meet both limits. The lowest filtered power is 100.996 mW on 6 m. The highest absolute output current is 23.961 mA on 10 m, U41 pin 5.

The sweep covers 1,075 archived tolerance and mismatch scenarios at 71 WSPR/QRSS frequencies, each with D61 junction capacitance set to 0.35 pF and 3.0 pF. Electrically duplicate scenarios share a solved deck, giving 2,070 distinct sweep transients. Seven supplemental limiting and timestep checks are tabulated at both diode corners. Additional half-timestep checks of near-limit cases are included in the same supplemental table and in the band extrema. The 2200 m coverage is WSPR only. The 22 m ISM window is supplemental.

| Band | Scenarios | Lowest filtered power (mW) | Highest pin current (mA) | U41 pin | Meets both limits |
|---|---:|---:|---:|---:|---|
| 2200 m | 61 | 112.4255 | 23.8820 | 5 | Yes |
| 630 m | 79 | 110.5355 | 21.8726 | 5 | Yes |
| 160 m | 72 | 110.2917 | 22.2011 | 5 | Yes |
| 80 m | 72 | 109.9607 | 22.1970 | 5 | Yes |
| 60 m | 73 | 109.6344 | 22.1312 | 5 | Yes |
| 40 m | 72 | 109.2857 | 22.0949 | 5 | Yes |
| 30 m | 72 | 108.6744 | 21.7286 | 5 | Yes |
| 22 m | 78 | 108.0039 | 22.0900 | 5 | Yes |
| 20 m | 73 | 107.8976 | 21.7197 | 5 | Yes |
| 17 m | 73 | 107.1193 | 20.6920 | 5 | Yes |
| 15 m | 72 | 106.5347 | 21.7628 | 3 | Yes |
| 12 m | 89 | 105.7877 | 23.4117 | 5 | Yes |
| 10 m | 88 | 105.1790 | 23.9605 | 5 | Yes |
| 6 m | 101 | 100.9958 | 23.2459 | 5 | Yes |

## Board and electrical assumptions

The exact [simulated PCB](simulated.kicad_pcb) has SHA-256 `90d28db7bce18da5acce483233e3c975b0c6d7038eda7ea2413a468304b06244`. The model uses its filled copper, 88 stitching vias, 0.10 mm ground-return mesh, RF routing and routed detector signal branches. The driver supply is regulated at 5.0 V. Each output has 34.8 Ω ±1%, the capacitor pair is 9.00 ±0.05 pF per capacitor, and the modeled transformer has a 120 µH primary and 2:3 turns ratio. The inductance, parasitics, semiconductor characteristics and band filters are model assumptions pending bench verification.

The Pi 5 source uses a 3.3 V 50% clock, 2 ns edges and its 2 mA drive setting, represented by 63.5 Ω sourcing and 41.7 Ω sinking. Clock simulations include detector loading, the MMBT3904 model, a diode capacitance sensitivity check and a 1.4 V effective ACT244 switching threshold. The indicator LED model is approximate. If ngspice aborted during a transient, the affected solve was repeated with a smaller integration timestep. The CSV records the timestep factor relative to the main sweep. Per-input threshold crossings supply the relative drive timing and duty cycle for the RF decks. Archived RF switching slew and mismatch cases are retained.

Each case reports the greatest absolute external current for each output over the last four simulated periods. Filtered power is fundamental power into 50 Ω referenced to the output connector ground, calculated from the last four periods. Passing requires both power strictly above 100 mW and every pin strictly below 24 mA. The two extrema may occur in different cases.

## Evidence and replay

[All scenario results](cases.csv) · [Supplemental checks](limiting-checks.csv) · [Band extrema and limiting deck IDs](band-extrema.csv) · [Solved ngspice decks and extracted matrices](decks.tar.xz)

The archive contains a self-contained RF deck for each result ID and the clock decks and crossing times for each frequency and diode corner. Extract it, then run the selected circuit with ngspice in transient mode. The voltage vector is `observed`. Current vectors `vs0#branch` through `vs7#branch` correspond to package pins 3, 5, 7, 9, 12, 14, 16 and 18. The tolerance columns in the CSV identify the series resistor by its U41 pin. Historical case IDs preserve their original names. Use the component values in the deck and CSV for each run.

KiCad 10.0.6 reported zero unconnected pads, zero schematic parity issues and one front-silkscreen clearance warning between D63 and R65 on the simulated board. [DRC report](drc.rpt)
