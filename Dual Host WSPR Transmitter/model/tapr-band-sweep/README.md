# Dual Host WSPR Transmitter band simulations

R11 is 11.5 kΩ ±1%, RV11 is a 20 kΩ linear trimmer, R18 is a 2.2 MΩ pull-down from the RV11 wiper to ground, and R15 is the 1 Ω drain-current sense resistor. Measure the DC voltage from TP11 to TP12 while transmitting into 50 Ω. A reading of 30 mV corresponds to 30 mA, TAPR’s normal setting. The recommended upper operating current is 60 mA (60 mV).

The [TAPR VW/UW WSPR sheet v1.8](../../references/TAPR-VW-UW-WSPR-v1.8.pdf), page 2, gives seven filter populations for nine WSPR bands. Its L1 is the drain choke (board L4). Its L3/L4/L5 are the series filter coils (board L1/L2/L3). Its C4/C7 and C5/C6 are the outer and inner capacitor pairs (board C1/C4 and C2/C3). TAPR supplies the reference sheet and states no separate redistribution license.

## Carrier and harmonics at J13

These runs use a 5.00 V rail, 20 kΩ RV11, and nominal R11. H2 is the strongest harmonic on all nine bands at both currents. Harmonic levels are in dBc relative to each run’s carrier. The [full spectrum](spectrum.csv) gives frequencies and absolute powers through H10.

| Band | Carrier MHz | Drain mA | Carrier mW | H2 mW | H2 dBc | H3 mW | H3 dBc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 160 m | 1.8381 | 30 | 47.2 | 1.75e-05 | -64.3 | 4.39e-08 | -90.3 |
| 160 m | 1.8381 | 60 | 167.7 | 0.000135 | -60.9 | 3.07e-07 | -87.4 |
| 80 m | 3.5701 | 30 | 39.7 | 4.74e-05 | -59.2 | 3.59e-08 | -90.4 |
| 80 m | 3.5701 | 60 | 146.5 | 0.000155 | -59.8 | 1.96e-07 | -88.7 |
| 40 m | 7.0401 | 30 | 44.7 | 1.22e-05 | -65.6 | 5.05e-09 | -99.5 |
| 40 m | 7.0401 | 60 | 139.8 | 1.83e-05 | -68.8 | 3.04e-08 | -96.6 |
| 30 m | 10.1402 | 30 | 47.3 | 1.46e-05 | -65.1 | 5.44e-09 | -99.4 |
| 30 m | 10.1402 | 60 | 121.1 | 6.96e-06 | -72.4 | 2.24e-08 | -97.3 |
| 20 m | 14.0971 | 30 | 52.1 | 7.62e-06 | -68.3 | 1.61e-08 | -95.1 |
| 20 m | 14.0971 | 60 | 90.0 | 3.3e-05 | -64.4 | 2.82e-08 | -95.0 |
| 17 m | 18.1061 | 30 | 44.4 | 0.000673 | -48.2 | 5.48e-08 | -89.1 |
| 17 m | 18.1061 | 60 | 87.7 | 0.000221 | -56.0 | 1.69e-07 | -87.1 |
| 15 m | 21.0961 | 30 | 41.6 | 3.79e-06 | -70.4 | 5.59e-09 | -98.7 |
| 15 m | 21.0961 | 60 | 61.6 | 2.47e-05 | -64.0 | 1.87e-08 | -95.2 |
| 12 m | 24.9261 | 30 | 37.3 | 4.5e-06 | -69.2 | 5.51e-09 | -98.3 |
| 12 m | 24.9261 | 60 | 51.7 | 3.2e-05 | -62.1 | 2.33e-08 | -93.5 |
| 10 m | 28.1261 | 30 | 26.7 | 3.74e-07 | -78.5 | 6.27e-10 | -106.3 |
| 10 m | 28.1261 | 60 | 37.4 | 2.16e-06 | -72.4 | 2.64e-09 | -101.5 |

## Bias adjustment range

Each setting shows RV11 travel from its grounded end, with carrier power delivered to 50 Ω at J13 in parentheses. Nominal conditions are 5.00 V, 20 kΩ RV11, and 11.5 kΩ R11. R18 is nominal in all three cases. The low-supply cases use a 4.75 V rail and 18 kΩ RV11. R11 at +1% is 11.615 kΩ. The last column gives the simulated maximum current and corresponding RF power for that band under the +1% condition. Set the operating current using the voltage across R15. [Bias sweep data](bias-sweep.csv)

| Band | Drain mA | Nominal | Low supply and RV11 | Low supply and RV11, R11 +1% | Full trim, low supply and RV11, R11 +1% |
| --- | ---: | ---: | ---: | ---: | ---: |
| 160 m | 30 | 41.96% (47.2 mW) | 46.03% (47.3 mW) | 46.20% (47.3 mW) | — |
| 160 m | 60 | 67.75% (167.7 mW) | 79.86% (162.7 mW) | 80.18% (162.7 mW) | 66.81 mA (184.9 mW) |
| 80 m | 30 | 44.53% (39.7 mW) | 48.95% (39.7 mW) | 49.14% (39.7 mW) | — |
| 80 m | 60 | 63.84% (146.5 mW) | 71.53% (143.9 mW) | 71.81% (143.9 mW) | 79.90 mA (205.0 mW) |
| 40 m | 30 | 52.10% (44.7 mW) | 57.58% (44.5 mW) | 57.80% (44.5 mW) | — |
| 40 m | 60 | 75.92% (139.8 mW) | 85.19% (134.0 mW) | 85.52% (134.0 mW) | 74.30 mA (159.2 mW) |
| 30 m | 30 | 60.14% (47.3 mW) | 66.50% (46.5 mW) | 66.76% (46.5 mW) | — |
| 30 m | 60 | 82.55% (121.1 mW) | 91.52% (115.0 mW) | 91.87% (115.0 mW) | 72.08 mA (129.4 mW) |
| 20 m | 30 | 70.85% (52.1 mW) | 78.09% (50.3 mW) | 78.39% (50.3 mW) | — |
| 20 m | 60 | 89.00% (90.0 mW) | 97.99% (83.8 mW) | 98.37% (83.8 mW) | 63.40 mA (85.3 mW) |
| 17 m | 30 | 70.97% (44.4 mW) | 78.25% (43.0 mW) | 78.55% (43.0 mW) | — |
| 17 m | 60 | 88.06% (87.7 mW) | 96.70% (83.0 mW) | 97.08% (83.0 mW) | 66.80 mA (87.7 mW) |
| 15 m | 30 | 75.68% (41.6 mW) | 83.22% (39.5 mW) | 83.54% (39.5 mW) | — |
| 15 m | 60 | 89.96% (61.6 mW) | 98.63% (57.4 mW) | 99.01% (57.4 mW) | 62.58 mA (57.9 mW) |
| 12 m | 30 | 77.21% (37.3 mW) | 84.82% (35.2 mW) | 85.15% (35.2 mW) | — |
| 12 m | 60 | 90.47% (51.7 mW) | 99.16% (47.8 mW) | 99.55% (47.8 mW) | 61.21 mA (47.9 mW) |
| 10 m | 30 | 77.66% (26.7 mW) | 85.26% (25.2 mW) | 85.60% (25.2 mW) | — |
| 10 m | 60 | 90.55% (37.4 mW) | 99.24% (34.5 mW) | 99.62% (34.5 mW) | 61.01 mA (34.6 mW) |

All nine bands reach 60 mA in all three modeled conditions. At low supply, low RV11, and R11 +1%, 10 m has the least headroom, reaching 61.01 mA at full trim. Check the actual adjustment range with each host and the fitted MMBF170LT1G.

## Bench priorities

- **Check the 17 m second harmonic at 36.2122 MHz.** Its simulated level was −31.7 dBm (−48.2 dBc) at 30 mA, the strongest harmonic across all 18 runs. The shared 15/17 m filter provides 33.8 dB of attenuation at the 17 m second harmonic and 45.8 dB at the 15 m second harmonic.
- **Compare RF gain with drain input power and temperature.** Doubling drain current bought 5.5 dB of carrier power on 160 m and 1.5 dB on 10 m. At 60 mA, each draws 300 mW from the 5 V drain supply. The modeled carrier efficiencies were 56% and 12%, respectively. Capture the gate waveform with each host and measure Q11 temperature over a full WSPR frame to assess upper-band operation.
- **Measure the assembled filters with a VNA.** Across the 128 tolerance corners, the weakest 17 m H2 attenuation was 27.0 dB, compared with 33.8 dB nominal. On 20 m the greatest carrier insertion loss was 3.10 dB, compared with 1.29 dB nominal.
- **Check peak drain voltage on 160 m.** The highest simulated peak was 10.8 V at 60 mA from a 5 V rail. Capture the drain waveform and measure J13 power into a 50 Ω dummy load at the same operating point.

## Model and interpretation

The transient circuit uses a 3.3 V, 50% duty GPIO source with assumed 25 Ω output resistance and 2 ns edges, 100 nF input and output coupling, a 47 Ω gate stopper, a 100 nF choke-supply bypass, and 50 Ω at J13. The bias model calculates the Thévenin voltage and resistance of R11 and both portions of RV11 at each wiper position, with R18 in parallel with the grounded portion of RV11, then includes R12 (20 kΩ) in series. The solver adjusts the wiper until average choke current reaches the requested value.

Q11 uses a published BS170 VDMOS model as a surrogate for the fitted onsemi MMBF170LT1G. Its internal gate resistance and capacitances strongly influence the upper-HF estimates. The choke has an assumed 0.5 Ω winding resistance. Each filter coil has a constant series resistance chosen for Q = 45 at the carrier. All capacitors are ideal. The model omits self-resonance, board and connector coupling, detector loading, thermal feedback, and differences between Pi and Pico GPIO drivers. Very low harmonic levels describe the modeled conducted path. Parasitic feedthrough can dominate on hardware. [BS170 model parameters](https://ltwiki.org/index.php?title=BS170)

The simulation samples the final 16 complete periods of a 192-period transient at 320 samples per cycle. It transfers each drain-voltage harmonic through C13 and the loaded filter and checks the fundamental against the direct J13 waveform within 0.03 dB. The maximum H1–H3 difference from a 96-period run at 160 samples per cycle was 0.019 dB at nominal supply and parts. Numerical convergence does not quantify hardware uncertainty.

[Filter response](filter-response.csv) gives matched 50 Ω insertion loss at the carrier, H2, and H3, input return loss at the carrier, and the upper 3 dB crossing relative to a through connection. The tolerance columns give extrema among the 128 endpoint combinations of three independent ±10% inductors and four independent ±5% capacitors with fixed carrier Q. These are assumed tolerances. The corner results are for the filter alone. A transmitter dBc result also depends on the harmonic content arriving from Q11.

## Reproduction

Use Python 3 with NumPy and shared ngspice (45.2 used here). Set `NGSPICE_LIB` to the shared library path if needed. Run `python3 simulate.py` for the spectrum and bias sweep, and `python3 filter_response.py` for the matched filter results.
