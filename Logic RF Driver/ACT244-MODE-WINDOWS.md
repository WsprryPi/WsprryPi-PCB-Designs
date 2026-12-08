# ACT244 carrier in the saved WSPR and QRSS windows

The single SN74ACT244PW uses directly tied outputs, aligned edges, a regulated 5.0 V rail and a fixed 5:7 primary-to-secondary turns ratio. The 50 Ω load follows the existing band mezzanine. The model retains the C4 and detector networks, 50 mm feed, 0.5 dB assumed transformer and connection loss and coil Q of 50. Weak drive reuses TI’s weak IBIS curves at 5.0 V; typical drive uses the 5.0 V typical curves. The physical transformer and complete package power and thermal behavior remain unmeasured. [Circuit model](ACT244-TRANSFORMER-RATIO.md) · [Filter populations and mode windows](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv)

## Worst sampled values by band

Each row combines all listed mode windows for that band and both drive cases. Minimum power is the fundamental delivered to the filtered 50 Ω load. Pin metrics cover the highest individual absolute instantaneous peak or RMS among the eight package pins. Separate extrema can occur at different frequencies and drive strengths. The 22 m row is the workbook’s ISM population. The 60 m row uses the workbook frequencies near 5.2886 MHz. There is no separate 75 m mode entry.

| Band | Lowest power mW | Highest pin RMS mA | Highest pin peak mA |
|---|---:|---:|---:|
| 2200 m | 124.59 | 11.35 | 20.26 |
| 630 m | 124.00 | 11.47 | 19.27 |
| 160 m | 124.22 | 11.46 | 18.93 |
| 80 m | 124.15 | 11.51 | 18.85 |
| 60 m | 124.06 | 11.56 | 18.80 |
| 40 m | 123.94 | 11.62 | 18.78 |
| 30 m | 123.70 | 11.71 | 18.74 |
| 22 m | 123.44 | 11.81 | 18.66 |
| 20 m | 123.39 | 11.83 | 18.70 |
| 17 m | 123.07 | 11.94 | 18.61 |
| 15 m | 122.83 | 12.03 | 18.57 |
| 12 m | 122.52 | 12.14 | 18.49 |
| 10 m | 122.25 | 12.23 | 18.46 |
| 6 m | 120.28 | 12.68 | 20.63 |
| 2 m | 108.03 | 12.94 | 24.09 |

## Results by mode

| Band | Mode | Window MHz | Minimum mW | At MHz, drive | Peak mA | At MHz, drive |
|---|---|---|---:|---|---:|---|
| 2200 m | WSPR | 0.137400–0.137600 | 124.59 | 0.137400, weak | 20.26 | 0.137450, typical |
| 630 m | WSPR | 0.475600–0.475800 | 124.00 | 0.475600, weak | 19.27 | 0.475600, typical |
| 630 m | QRSS | 0.476000–0.476200 | 124.89 | 0.476000, weak | 19.24 | 0.476050, typical |
| 160 m | WSPR | 1.838000–1.838200 | 124.33 | 1.838000, weak | 18.92 | 1.838000, typical |
| 160 m | QRSS | 1.837800–1.838000 | 124.22 | 1.837800, weak | 18.93 | 1.837800, typical |
| 80 m | WSPR | 3.570000–3.570200 | 124.21 | 3.570000, weak | 18.85 | 3.570000, typical |
| 80 m | QRSS | 3.569800–3.570000 | 124.15 | 3.569800, weak | 18.85 | 3.569800, typical |
| 60 m | WSPR | 5.288600–5.288800 | 124.08 | 5.288600, weak | 18.80 | 5.288600, typical |
| 60 m | QRSS | 5.288500–5.288600 | 124.06 | 5.288500, weak | 18.80 | 5.288600, typical |
| 40 m | WSPR | 7.040000–7.040200 | 123.97 | 7.040000, weak | 18.77 | 7.040000, typical |
| 40 m | QRSS | 7.039800–7.040000 | 123.94 | 7.039800, weak | 18.78 | 7.039800, typical |
| 30 m | WSPR | 10.140100–10.140300 | 123.73 | 10.140100, weak | 18.74 | 10.140250, typical |
| 30 m | QRSS | 10.139900–10.140100 | 123.70 | 10.139900, weak | 18.74 | 10.139950, typical |
| 22 m | WSPR | 13.555300–13.555500 | 123.44 | 13.555300, weak | 18.66 | 13.555450, typical |
| 22 m | QRSS | 13.555275–13.555675 | 123.44 | 13.555275, weak | 18.66 | 13.555675, typical |
| 20 m | WSPR | 14.097000–14.097200 | 123.41 | 14.097000, weak | 18.70 | 14.097000, typical |
| 20 m | QRSS | 14.096800–14.097000 | 123.39 | 14.096800, weak | 18.70 | 14.097000, typical |
| 17 m | WSPR | 18.106000–18.106200 | 123.08 | 18.106000, weak | 18.61 | 18.106000, typical |
| 17 m | QRSS | 18.105800–18.106000 | 123.07 | 18.105800, weak | 18.61 | 18.105900, typical |
| 15 m | WSPR | 21.096000–21.096200 | 122.84 | 21.096000, weak | 18.57 | 21.096000, typical |
| 15 m | QRSS | 21.095800–21.096000 | 122.83 | 21.095800, weak | 18.57 | 21.095800, typical |
| 12 m | WSPR | 24.926000–24.926200 | 122.53 | 24.926000, weak | 18.49 | 24.926000, typical |
| 12 m | QRSS | 24.925800–24.926000 | 122.52 | 24.925800, weak | 18.49 | 24.925800, typical |
| 10 m | WSPR | 28.126000–28.126200 | 122.26 | 28.126000, weak | 18.46 | 28.126000, typical |
| 10 m | QRSS | 28.125700–28.125900 | 122.25 | 28.125700, weak | 18.46 | 28.125700, typical |
| 6 m | WSPR | 50.294400–50.294600 | 120.28 | 50.294400, weak | 20.63 | 50.294550, typical |
| 6 m | QRSS | 50.294200–50.294400 | 120.28 | 50.294200, weak | 20.63 | 50.294250, typical |
| 2 m | WSPR | 144.489900–144.490100 | 108.03 | 144.489950, weak | 24.09 | 144.489950, typical |

The saved table contains 15 WSPR and 13 QRSS windows. QRSS is blank on 2200 m and 2 m. The 630 m and 10 m calculations omit the gap between their QRSS and WSPR windows. The check includes both modes on 22 m where their frequency windows overlap. The 60 m and 22 m rows represent the project’s intended electrical tests.

## Numerical checks

Ngspice 45.2 evaluated five equally spaced points including both endpoints in each window. Shared frequency points were simulated once per drive strength. This gave 130 distinct band/frequency pairs and 260 transients. The tables use a maximum timestep of one RF period divided by 2200. Separate half-step reruns checked the minimum-power and peak-current case in each band. The largest absolute difference across the 30 reruns was 0.003 mW for power and 0.077 mA for peak current. The checks establish numerical consistency of the samples. Component tolerances, transformer losses outside the assumed budget, package supply bounce, and actual output temperatures limit physical predictions. The 2 m switching-current question remains open. [Point-by-point results](docs/act244-5to7-mode-windows.csv)
