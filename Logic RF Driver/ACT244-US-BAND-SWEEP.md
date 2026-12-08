# Fixed 5:7 ACT244 carrier across U.S. amateur bands

This sweep tests the proposed carrier across the U.S. Region 2 allocations from 135.7 kHz through 148 MHz. A single SN74ACT244PW has all eight outputs directly tied on a regulated 5.0 V rail. Switching edges align. The band mezzanines use the existing five-element L-first minimum-loss populations throughout. The transmitter and filters are modeled circuits.

The FCC tables distinguish 80 m and 75 m at 3.600 MHz. Both use the same 80 m filter. The continuous 60 m segment is 5.3515–5.3665 MHz. Four additional cases use the assigned centers 5.332, 5.348, 5.373 and 5.405 MHz. The filter’s saved 5.28865 MHz design target is outside these U.S. frequencies. The repository contains a separate 22 m ISM population, outside the U.S. amateur allocations. Frequency endpoints here are circuit test points. [47 CFR §97.301](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97/subpart-D/section-97.301) · [FCC 60 m order](https://www.govinfo.gov/content/pkg/FR-2026-01-14/html/2026-00587.htm)

## Results

Power is fundamental RF delivered to 50 Ω after the mezzanine. RMS and peak columns give the highest individual pin current observed across the frequencies and both drive models. Range endpoints can occur at different frequencies. The sample count is the number of distinct frequencies in that band, including local power-extremum or threshold refinements for either drive.

| Band | Test range MHz | Filter population | Points | Weak mW | Typical mW | Max pin RMS mA | Max pin peak mA |
|---|---|---|---:|---:|---:|---:|---:|
| 2200 m | 0.1357–0.1378 | 2200m | 20 | 112.2–127.8 | 117.4–134.8 | 11.5 | 20.3 |
| 630 m | 0.472–0.479 | 630m | 22 | 116.2–131.7 | 122.0–139.4 | 12.2 | 19.4 |
| 160 m | 1.8–2 | 160m | 26 | 72.2–151.8 | 75.7–163.1 | 17.4 | 33.3 |
| 80 m | 3.5–3.6 | 80m | 20 | 105.4–133.1 | 110.2–141.0 | 12.5 | 19.1 |
| 75 m | 3.6–4 | 80m | 32 | 31.6–151.1 | 32.5–162.3 | 17.3 | 33.1 |
| 60 m | 5.3515–5.3665 + four centers | 60 & 80m | 21 | 132.7–145.4 | 140.5–155.3 | 14.3 | 19.4 |
| 40 m | 7–7.3 | 40m | 22 | 118.2–149.9 | 124.2–161.0 | 16.1 | 22.5 |
| 30 m | 10.1–10.15 | 30 & 40m | 20 | 119.7–124.7 | 126.0–131.6 | 11.8 | 18.9 |
| 20 m | 14–14.35 | 20 & 22m | 20 | 116.5–140.8 | 122.4–149.9 | 13.9 | 18.9 |
| 17 m | 18.068–18.168 | 17m | 20 | 121.0–126.6 | 127.5–133.8 | 12.3 | 18.7 |
| 15 m | 21–21.45 | 15 & 17m | 20 | 118.3–138.7 | 124.6–147.7 | 13.9 | 18.8 |
| 12 m | 24.89–24.99 | 12m | 20 | 121.1–125.1 | 127.8–132.2 | 12.4 | 18.6 |
| 10 m | 28–29.7 | 10 & 12m | 24 | 117.9–143.9 | 124.2–154.3 | 16.8 | 25.3 |
| 6 m | 50–54 | 6m | 26 | 80.5–138.0 | 84.9–148.2 | 16.5 | 26.4 |
| 2 m | 144–148 | 2m | 22 | 105.9–114.0 | 117.3–127.2 | 14.5 | 25.4 |

## Where power falls below 100 mW

The following frequencies are simulated downward crossings near the high end of the listed band. The power curve first rises, then falls as the load presented by the filter changes with frequency. Model accuracy and actual filter tolerances limit the significance of the crossing frequencies.

| Band | Weak-drive crossing MHz | Typical-drive crossing MHz |
|---|---:|---:|
| 160 m | 1.97370 | 1.97862 |
| 75 m | 3.83151 | 3.84108 |
| 6 m | 53.46557 | 53.62040 |

An independent check with the [passive filter solver](../WsprryPi%20LPF-LCL/model/model_lpf.py) gives 0.90 dB of 50 Ω insertion loss at each of the three saved tuning targets with coil Q of 50. At the respective upper band edges, that rises to 4.04 dB at 2.000 MHz, 6.23 dB at 4.000 MHz and 3.17 dB at 54.000 MHz. These matched-port losses illustrate why a single design-frequency run misses the high-edge roll-off. The transmitter results above use the nonlinear driver and the actual complex filter load.

## Circuit and numerical checks

The transformer is ideal with a 5:7 primary-to-secondary turns ratio and a matched 0.5 dB loss allowance. A 50 mm modeled feed drives the fixed filter into 50 Ω. Each transient uses the actual test frequency for the clock, coil ESR at Q = 50, C4 fit selection, and fundamental extraction. The capacitors and coil inductances for each population stay fixed. The weak sensitivity uses TI’s 4.5 V weak IBIS data referenced to 5.0 V. No additional output timing mismatch is imposed. [Filter populations](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv) · [Carrier and transformer model](ACT244-TRANSFORMER-RATIO.md)

Each continuous allocation has both endpoints and at least 15 evenly spaced interior points, plus any applicable saved WSPR/QRSS targets. The 80/75 m model also includes a combined grid. Additional ngspice runs refine sampled power extrema and 100 mW crossings. Results are sampled model values and have no formal continuous-frequency bound. Numerical refinements target fundamental power. Pin-current peaks are sampled maxima.

Across 644 distinct drive/frequency cases, every 42-cycle transient met the 0.1% late-window power-drift check. The 56 endpoint check runs used half the maximum timestep. Maximum changes were 0.020% for power, 0.062% for RMS pin current and 0.584% for peak pin current. Ngspice 45.2. The shared 3.600 MHz point appears in both 80 and 75 m rows of the [point-by-point CSV](docs/act244-5to7-us-band-sweep.csv).

An actual broadband transformer, finite component self-resonance, tolerance, PCB parasitics and IC thermal behavior remain unqualified. The independent 2 m package-current concern still applies. No hardware was energized and no CAD was changed.
