# ACT244 output resistance and 24 mA pin-peak sweep

At a regulated 5.0 V, every integer from 0 through 56 Ω fails the 24 mA peak-current screen in the typical-drive, 0.5 ns mismatch case on 30 m alone. Extending the sweep gives 85 Ω as the smallest whole-ohm value passing all 15 carriers, both modeled drive strengths and all three timing offsets. The critical case is 2 m at typical drive and 0.5 ns. The fine-step peak of 23.991 mA leaves negligible margin. The standard 91 Ω value gives 22.373 mA there.

The 24 mA ceiling is the design criterion requested for this study. TI lists a ±24 mA recommended output operating current. The datasheet gives no repetitive RF pulse rating. All results assume the previous single-chip carrier, one identical resistor per pin, the 1-to-2 turns transformer, 0.5 dB of assumed loss, the existing detector, 50 mm feed, per-band Q = 50 L-C-L filters and a 50 Ω load. The timing tests delay one channel by 0, 0.25 or 0.5 ns relative to seven aligned outputs. The weak-device sensitivity transfers TI’s 4.5 V weak IBIS curves to a 5.0 V rail. Neither the weak surrogate nor the two modeled drive strengths establish bounds over production or temperature. No physical transformer or resistor tolerance is modeled. [Carrier model](ACT244-CARRIER-STUDY.md) · [TI datasheet](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

## Sweep within the requested range

Each row below combines all 15 carriers and both drive-strength cases. Each peak column gives the maximum absolute package-pin current at that timing offset. The power range includes all tested offsets.

| Ω per pin | Aligned peak mA | 0.25 ns peak mA | 0.5 ns peak mA | Load power mW |
|---:|---:|---:|---:|---:|
| 0 | 46.82 | 91.51 | 202.27 | 191.8–250.3 |
| 10 | 37.41 | 56.12 | 123.67 | 162.6–209.0 |
| 22 | 29.85 | 37.64 | 79.92 | 135.5–171.6 |
| 33 | 27.00 | 31.35 | 58.74 | 116.1–145.6 |
| 47 | 24.28 | 27.37 | 43.03 | 96.9–120.2 |
| 56 | 22.81 | 25.44 | 36.43 | 87.0–107.3 |

## First qualifying value and filtered power

At 2 m the typical-drive 0.5 ns run eliminates every remaining whole-ohm value from 57 to 84 Ω. Independent all-band checks then test 85 Ω and 91 Ω in all 90 combinations each. Considering weak drive alone gives a lower threshold of 55 Ω. That figure does not cover typical drive.

Each power cell gives the lowest and highest fundamental power at the 50 Ω load across the two drive strengths and the three timing offsets at that carrier. The 56 Ω column shows the outcome at the upper end of the requested range even though it fails the current criterion.

| Band | Carrier MHz | 56 Ω mW | 85 Ω mW | 91 Ω mW | 85 Ω worst peak mA |
|---|---:|---:|---:|---:|---:|
| 2200 m | 0.137500 | 100.5–107.3 | 73.2–77.3 | 69.0–72.7 | 21.897 |
| 630 m | 0.475900 | 100.1–106.9 | 72.9–77.1 | 68.7–72.5 | 21.005 |
| 160 m | 1.838000 | 99.9–106.6 | 72.8–76.9 | 68.6–72.3 | 21.061 |
| 80 m | 3.570000 | 99.8–106.6 | 72.8–76.9 | 68.6–72.3 | 21.171 |
| 60 m | 5.288650 | 99.8–106.5 | 72.7–76.9 | 68.6–72.3 | 21.238 |
| 40 m | 7.040000 | 99.7–106.4 | 72.7–76.8 | 68.5–72.2 | 21.278 |
| 30 m | 10.140100 | 99.5–106.3 | 72.6–76.7 | 68.4–72.1 | 21.351 |
| 22 m | 13.555475 | 99.3–106.1 | 72.4–76.6 | 68.3–72.0 | 21.421 |
| 20 m | 14.097000 | 99.3–106.1 | 72.4–76.5 | 68.2–72.0 | 21.432 |
| 17 m | 18.106000 | 99.0–105.8 | 72.2–76.4 | 68.1–71.8 | 21.508 |
| 15 m | 21.096000 | 98.8–105.7 | 72.1–76.3 | 67.9–71.7 | 21.565 |
| 12 m | 24.926000 | 98.6–105.4 | 71.9–76.1 | 67.7–71.6 | 21.623 |
| 10 m | 28.125950 | 98.4–105.3 | 71.7–76.0 | 67.6–71.5 | 21.695 |
| 6 m | 50.294400 | 96.8–104.2 | 70.6–75.2 | 66.5–70.7 | 22.132 |
| 2 m | 144.490000 | 87.0–99.4 | 63.6–72.0 | 59.9–67.8 | 23.988 |

The 2 m internal switching-current issue is independent of the external pin-peak screen. Eight outputs still switch at 144.49 MHz. The present IBIS surrogate does not establish continuous package current or junction temperature.

## Numerical checks and evidence

The ngspice 45.2 runs use 42 RF cycles and a maximum step of one period divided by 1100. Each run checks carrier power in successive late four-cycle windows. The worst-case 2 m boundary was repeated at divisors 2200 and 4400. RMS and absolute peak are computed individually from the eight package-pin sense currents.

| Ω per pin | Peak at T/1100, mA | Peak at T/2200, mA | Peak at T/4400, mA |
|---:|---:|---:|---:|
| 84 | 24.2807 | 24.2823 | 24.2829 |
| 85 | 23.9882 | 23.9902 | 23.9908 |
| 86 | 23.7030 | 23.7047 | 23.7055 |
| 91 | 22.3722 | 22.3723 | 22.3727 |

The local ngspice decks, logs and CSV files are under generated/act244-carrier/resistor-sweep. The band.csv file contains all 540 cases at the six representative in-range resistor values. The integer.csv and threshold.csv files contain the one-ohm exclusion sweeps. The verify_85.csv and verify_91.csv files contain the all-band qualifying-value runs.
