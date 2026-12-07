# Dual Host WSPR Transmitter band simulations

R11 is 11.5 kΩ ±1%, RV11 is a 20 kΩ linear trimmer, and R15 is the 1 Ω drain-current sense resistor. Measure the DC voltage from TP11 to TP12 while transmitting into 50 Ω. A reading of 30 mV corresponds to 30 mA, TAPR’s normal setting. The recommended upper operating current is 60 mA (60 mV).

The [TAPR VW/UW WSPR sheet v1.8](../../references/TAPR-VW-UW-WSPR-v1.8.pdf), page 2, gives seven filter populations for nine WSPR bands. Its L1 is the drain choke (board L4). Its L3/L4/L5 are the series filter coils (board L1/L2/L3). Its C4/C7 and C5/C6 are the outer and inner capacitor pairs (board C1/C4 and C2/C3). TAPR supplies the reference sheet and states no separate redistribution license.

## Carrier and harmonics at J13

These runs use a 5.00 V rail, 20 kΩ RV11, and nominal R11. H2 is the strongest harmonic on all nine bands at both currents. Harmonic levels are in dBc relative to each run’s carrier. The [full spectrum](spectrum.csv) gives frequencies and absolute powers through H10.

| Band | Carrier MHz | 30 mA carrier (mW) | H2 (dBc) | H3 (dBc) | 60 mA carrier (mW) | H2 (dBc) | H3 (dBc) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 160 m | 1.8381 | 47.3 | -64.3 | -90.3 | 167.8 | -60.9 | -87.4 |
| 80 m | 3.5701 | 39.7 | -59.2 | -90.4 | 146.5 | -59.8 | -88.7 |
| 40 m | 7.0401 | 44.7 | -65.6 | -99.5 | 139.8 | -68.8 | -96.6 |
| 30 m | 10.1402 | 47.2 | -65.1 | -99.4 | 121.1 | -72.4 | -97.3 |
| 20 m | 14.0971 | 52.1 | -68.3 | -95.1 | 90.0 | -64.4 | -95.0 |
| 17 m | 18.1061 | 44.4 | -48.2 | -89.1 | 87.7 | -56.0 | -87.1 |
| 15 m | 21.0961 | 41.6 | -70.4 | -98.7 | 61.6 | -64.0 | -95.2 |
| 12 m | 24.9261 | 37.3 | -69.2 | -98.3 | 51.7 | -62.1 | -93.5 |
| 10 m | 28.1261 | 26.7 | -78.5 | -106.3 | 37.4 | -72.4 | -101.5 |

## Bias adjustment range

Each pair gives the percentage of RV11 electrical travel from its grounded end for **30 mA / 60 mA**. The low-supply runs use 4.75 V on the amplifier and bias rails and 18 kΩ end-to-end on RV11. The +1% R11 case models 11.615 kΩ. Full trim characterizes the end of the adjustment range in simulation. Set the hardware by the voltage across R15. [Bias sweep data](bias-sweep.csv)

| Band | Nominal supply and parts | Low supply and RV11 | Low supply and RV11, R11 +1% | Full-trim mA at R11 +1%, low supply and RV11 |
| --- | ---: | ---: | ---: | ---: |
| 160 m | 41.84% / 67.52% | 45.90% / 79.59% | 46.08% / 79.91% | 66.91 |
| 80 m | 44.40% / 63.62% | 48.82% / 71.30% | 49.00% / 71.58% | 80.11 |
| 40 m | 51.94% / 75.65% | 57.40% / 84.91% | 57.63% / 85.24% | 74.64 |
| 30 m | 59.94% / 82.26% | 66.28% / 91.21% | 66.54% / 91.57% | 72.60 |
| 20 m | 70.60% / 88.69% | 77.82% / 97.67% | 78.12% / 98.05% | 64.09 |
| 17 m | 70.72% / 87.75% | 77.98% / 96.39% | 78.29% / 96.77% | 67.58 |
| 15 m | 75.42% / 89.64% | 82.93% / 98.31% | 83.26% / 98.69% | 63.43 |
| 12 m | 76.93% / 90.15% | 84.53% / 98.84% | 84.86% / 99.23% | 62.08 |
| 10 m | 77.38% / 90.23% | 84.98% / 98.92% | 85.31% / 99.31% | 61.89 |

All nine bands reach 60 mA in all three modeled conditions. At low supply, low RV11, and R11 +1%, 10 m has the least headroom, reaching 61.89 mA at full trim. Check the actual adjustment range with each host and the fitted MMBF170LT1G.

## Bench priorities

- **Check the 17 m second harmonic at 36.2122 MHz.** Its simulated level was −31.7 dBm (−48.2 dBc) at 30 mA, the strongest harmonic across all 18 runs. The shared 15/17 m filter provides 33.8 dB of attenuation at the 17 m second harmonic and 45.8 dB at the 15 m second harmonic.
- **Compare RF gain with drain input power and temperature.** Doubling drain current bought 5.5 dB of carrier power on 160 m and 1.5 dB on 10 m. At 60 mA, each draws 300 mW from the 5 V drain supply. The modeled carrier efficiencies were 56% and 12%, respectively. Capture the gate waveform with each host and measure Q11 temperature over a full WSPR frame to assess upper-band operation.
- **Measure the assembled filters with a VNA.** Across the 128 tolerance corners, the weakest 17 m H2 attenuation was 27.0 dB, compared with 33.8 dB nominal. On 20 m the greatest carrier insertion loss was 3.10 dB, compared with 1.29 dB nominal.
- **Check peak drain voltage on 160 m.** The highest simulated peak was 10.8 V at 60 mA from a 5 V rail. Capture the drain waveform and measure J13 power into a 50 Ω dummy load at the same operating point.

## Model and interpretation

The transient circuit uses a 3.3 V, 50% duty GPIO source with assumed 25 Ω output resistance and 2 ns edges, 100 nF input and output coupling, a 47 Ω gate stopper, a 100 nF choke-supply bypass, and 50 Ω at J13. The bias model calculates the Thévenin voltage and resistance of R11 and both portions of RV11 at each wiper position, then includes R12 (20 kΩ) in series. The solver adjusts the wiper until average choke current reaches the requested value.

Q11 uses a published BS170 VDMOS model as a surrogate for the fitted onsemi MMBF170LT1G. Its internal gate resistance and capacitances strongly influence the upper-HF estimates. The choke has an assumed 0.5 Ω winding resistance. Each filter coil has a constant series resistance chosen for Q = 45 at the carrier. All capacitors are ideal. The model omits self-resonance, board and connector coupling, detector loading, thermal feedback, and differences between Pi and Pico GPIO drivers. Very low harmonic levels describe the modeled conducted path. Parasitic feedthrough can dominate on hardware. [BS170 model parameters](https://ltwiki.org/index.php?title=BS170)

The simulation samples the final 16 complete periods of a 192-period transient at 320 samples per cycle. It transfers each drain-voltage harmonic through C13 and the loaded filter and checks the fundamental against the direct J13 waveform within 0.03 dB. The maximum H1–H3 difference from a 96-period run at 160 samples per cycle was 0.019 dB at nominal supply and parts. Numerical convergence does not quantify hardware uncertainty.

[Filter response](filter-response.csv) gives matched 50 Ω insertion loss at the carrier, H2, and H3, input return loss at the carrier, and the upper 3 dB crossing relative to a through connection. The tolerance columns give extrema among the 128 endpoint combinations of three independent ±10% inductors and four independent ±5% capacitors with fixed carrier Q. These are assumed tolerances. The corner results are for the filter alone. A transmitter dBc result also depends on the harmonic content arriving from Q11.

## Reproduction

Use Python 3 with NumPy and shared ngspice (45.2 used here). Set `NGSPICE_LIB` to the shared library path if needed. Run `python3 simulate.py` for the spectrum and bias sweep, and `python3 filter_response.py` for the matched filter results.
