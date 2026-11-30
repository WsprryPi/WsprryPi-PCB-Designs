# TIS-1W model and 2200 m–2 m sweep

The full-bridge model reproduces the two TIS fundamental-power markers held out of calibration within 0.15 dB. It also follows the November 24 HP 437B conducted sweep from 160 m through 10 m within 0.14 dB at 8 mA Si5351 drive. At 6 m it underpredicts the meter indication by 0.57 dB. The bench comparison is approximate because the sealed report gives the sensor input as its measurement plane and leaves filtering and attenuation unspecified. The model underestimates the upper-band harmonics and cannot establish LF or VHF operating limits.

![Fundamental power and primary current across the extended frequency sweep](sweep.png)

## Circuit and calibration

The model represents the full-power signal path in the [Quad Logic Buffer Amp schematic](../Quad%20Logic%20Buffer%20Amp.kicad_sch) at source revision `a9ade3b626f14ed9b26fe9ba9010ed7ba0a56945`. Four SN74ACT244s form two complementary banks of sixteen outputs each. C10–C13 provide two 200 nF parallel pairs, equivalent to 100 nF in series around the differential loop. L2 is the production BN43-1502 wound 2:4, as confirmed by the builder and recorded in the project README. The guide's drawing shows BN43-202 and does not identify the transformer in the measured examples. This calibration tests whether the production-core model is consistent with the guide. [TIS-1W guide, pp. 2–4](https://turnislandsystems.com/wp-content/uploads/2025/09/TIS-1W.pdf#page=2) · [Production transformer confirmation](../README.md#production-transformer-confirmation)

The solver starts with a differential ±5 V square wave at 50% duty. It convolves the edges with a 0.85 ns ramp and delays one bridge leg by 2 ns relative to the other. The ramp is based on TI's typical single-output IBIS edge data. The leg delay is an assumption for the extra gate on one path and the aggregate timing mismatch. The source drives series resistance, 100 nF coupling, and an assumed 0.6 nH of loop ESL. The magnetizing branch shunts the primary and the second path includes 0.2 Ω of assumed winding loss, leakage inductance, and the load with shunt capacitance, all referred to the primary. The model assumes the input circuit switches on every cycle. It omits threshold behavior, asymmetric switching, current imbalance, supply bounce, nonlinear ferrite, and temperature. [TI ACT244 model downloads](https://www.ti.com/product/SN74ACT244#design-tools-simulation) · [TI ACT244 datasheet](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

The magnetizing impedance uses selected rows of Fair-Rite's one-turn BN43-1502 resistance and reactance data, scaled by four for two turns. Below 1 MHz, the model extrapolates each impedance component from the 1 MHz core data using frequency and the corresponding normalized component of material 43 permeability. That extension uses small-signal material data. At VHF the one-turn data and the lumped network provide an approximation to the wound transformer. [Fair-Rite 2843001502 data sheet](https://fair-rite.com/printer_friendly_datasheet.php?part=2843001502) · [Core impedance CSV](https://fair-rite.com/wp-content/uploads/2020/04/2843001502.csv) · [43 material data sheet](https://fair-rite.com/43-material-data-sheet/)

The 10 and 60 MHz analyzer markers set the effective bridge series resistance and leakage inductance. The 10 MHz open-circuit trace suggests about 80 MHz ringing and sets the leakage–capacitance product. The fit yields 1.99 Ω of effective bridge resistance, 49.2 nH of primary-referred leakage, and 80.5 pF of primary-referred shunt capacitance. These are equivalent-circuit values. At 20 mA per output the TI IBIS static curves give approximately 8.4 Ω sourcing and 6.5 Ω sinking per pin. Dividing their sum by sixteen gives about 0.94 Ω, so the fit absorbs loss beyond the static pin resistance.

The solver computes each Fourier component into the complex circuit impedance. Fundamental power is the first component's power into 50 Ω. Total power sums all harmonics into 50 Ω. Primary current includes the magnetizing and reflected-load currents and flows through the bridge coupling capacitors. For the supply-current cross-check, the model divides real power delivered by the equivalent bridge source by 5 V and adds an empirical 4.21 mA/MHz term. The term matches the 10 MHz open-load current and approximates switching and other supply overhead over the comparison range.

## Comparison with Turn Island Systems

Analyzer measurements are evaluated at the marked frequency. Oscilloscope and supply-current comparisons use nominal frequencies. Scope voltages are corrected by 31.62 for the −30 dB attenuator. Harmonics read from the plot grids are approximate. [TIS-1W guide, pp. 2 and 5–10](https://turnislandsystems.com/wp-content/uploads/2025/09/TIS-1W.pdf#page=5)

| Nominal frequency | TIS fundamental (dBm) | Model (dBm) | TIS scope (Vpp) | Model (Vpp) | TIS USB current (mA) | Model (mA) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 MHz | 30.74 | 30.89 | 19.57 | 21.26 | 390 | 374 |
| 10 MHz | 30.53 | 30.53 | 16.81 | 17.16 | 364 | 359 |
| 30 MHz | 29.48 | 29.63 | 16.52 | 16.86 | — | — |
| 60 MHz | 26.88 | 26.88 | 15.93 | 14.14 | 400 | 379 |

The model captures the direction of the 1 MHz droop and 60 MHz rounding. At 1 MHz the positive plateau drops about 26% between 5% and 45% of the whole period after the rising crossing in the pictured trace, versus 35% in the model. At 60 MHz the model is about 1.8 V low on peak-to-peak voltage. The 60 MHz scope trace digitizes to roughly 28.6 dBm at the fundamental, while the separate analyzer plot marks 26.88 dBm. The guide does not supply raw data or establish identical conditions for those captures.

The model's third harmonic at 1, 10, 30, and 60 MHz is −9.8, −10.5, −16.2, and −27.9 dBc. TIS plots show roughly −10, −10.5, −15, and −21 dBc, respectively. The symmetric model generates zero even harmonics. The 60 MHz spectrum shows a second harmonic near −18 dBc. The model cannot predict that harmonic or the spurs attributed by TIS to the function generator.

At 10 MHz into 25 Ω the model draws 518 mA versus the reported 488 mA (6% high). The no-load 65 mA sets the overhead term. For the open circuit the model gives about 43 Vpp versus about 40 Vpp on the scope. The modeled ringing persists longer than in the pictured trace, whose probe and ground-lead parasitics are unspecified. The quarter-power connection holds one bank static, giving half the differential AC drive and one-quarter the power in this linear model. The guide's filtered trace marks 29.57 dBm near 10 MHz. The exact filter-combiner and its impedance are unspecified in the amplifier guide. All numerical sweep results below use a plain 50 Ω load. [TIS filter-combiner design notes](https://turnislandsystems.com/wp-content/uploads/2024/04/FC-2-1.pdf)

## HP 437B bench test

The November 24, 2026 test used Pico C's Si5351 CLK0, the TIS-1W, the HP 437B, and an 8482H (SN 3318A09219) with carrier-specific CAL FAC. Sealed run `06273823668445178b2e02b9d826267b` contains 44 points and 88 retained readings, including the settled 60 m / 8 mA result from the supervised continuation. I checked `points.csv`, `results.json`, and `provenance.json` against the sealed artifact manifest. The points CSV SHA-256 is `d88b2a469fc43a631366cdc8be757060d8b4cb164bafa4b508be3c0d3465f27d`.

The meter reports sensor-input power. An unfiltered thermal measurement includes harmonic contributions, and carrier-specific CAL FAC does not resolve them. The model column is total unfiltered power at the amplifier SMA. Filter, attenuation, and de-embedding details are absent in the sealed record. The table compares the two directly to check scale and trend. It uses the actual bench carrier for 60 m. The model was calibrated before this comparison and was not fitted to the bench data. Keysight lists ±5% sensor linearity for the 8482H in the power range of the completed points, before other measurement uncertainties. [Keysight 8480-series specifications, table 14](https://www.keysight.com/fi/en/assets/7018-09107/data-sheets-archived/5965-6382.pdf#page=19)

| Band | Bench carrier (MHz) | 4 mA (W) | 6 mA (W) | 8 mA (W) | Model total (W) | 8 mA minus model (dB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 160 m | 1.8381 | 1.4400 | 1.4400 | 1.4400 | 1.419 | +0.06 |
| 80 m | 3.5701 | 1.4000 | 1.4000 | 1.4000 | 1.376 | +0.08 |
| 60 m | 5.3662 | 1.3650 | 1.3700 | 1.3700 | 1.345 | +0.08 |
| 40 m | 7.0401 | 1.3350 | 1.3400 | 1.3400 | 1.318 | +0.07 |
| 30 m | 10.1402 | 1.2800 | 1.2800 | 1.2850 | 1.268 | +0.06 |
| 20 m | 14.0971 | 1.2100 | 1.2100 | 1.2100 | 1.204 | +0.02 |
| 17 m | 18.1061 | 1.1575 | 1.1600 | 1.1555 | 1.140 | +0.06 |
| 15 m | 21.0961 | 1.1120 | 1.1145 | 1.1145 | 1.091 | +0.09 |
| 12 m | 24.9261 | 1.0545 | 1.0565 | 1.0560 | 1.028 | +0.12 |
| 10 m | 28.1261 | 1.0025 | 1.0075 | 1.0075 | 0.976 | +0.14 |
| 6 m | 50.2945 | 0.6885 | 0.7095 | 0.7120 | 0.624 | +0.57 |

All eleven 2 mA points were below the 100 µW reporting floor. The Si5351 settings are nominal drive-current selections. The sharp change between 2 and 4 mA, followed by small changes through 8 mA, is consistent with how a Schmitt-trigger input drives a switching bridge. The run did not measure the trigger threshold, input waveform, or actual current at the Si5351 output. At 6 m, even the 4 mA result is 0.43 dB above the model. The sweep did not cover 2200 m, 630 m, 4 m, or 2 m on the TIS-1W.

## Extended 135.7 kHz–148 MHz sweep

Representative carriers below follow the WsprryPi WSPR defaults with a 1.5 kHz audio offset. The sweep evaluates the continuous span on a 1,201-point logarithmic grid plus the exact band and reference frequencies. The 60 m default carrier here is 5.2887 MHz. Every entry assumes a 5 V rail, full bridge switching, and a 50 Ω unfiltered load.

| Band | Carrier (MHz) | Fundamental (W) | Total RF (W) | Primary (A RMS) |
| --- | ---: | ---: | ---: | ---: |
| 2200 m | 0.1375 | 0.382 | 0.711 | 0.575 |
| 630 m | 0.4757 | 1.502 | 1.770 | 0.485 |
| 160 m | 1.8381 | 1.177 | 1.419 | 0.362 |
| 80 m | 3.5701 | 1.159 | 1.376 | 0.355 |
| 60 m | 5.2887 | 1.153 | 1.347 | 0.350 |
| 40 m | 7.0401 | 1.146 | 1.318 | 0.346 |
| 30 m | 10.1402 | 1.131 | 1.268 | 0.338 |
| 20 m | 14.0971 | 1.104 | 1.204 | 0.329 |
| 17 m | 18.1061 | 1.067 | 1.140 | 0.320 |
| 15 m | 21.0961 | 1.036 | 1.091 | 0.314 |
| 12 m | 24.9261 | 0.990 | 1.028 | 0.305 |
| 10 m | 28.1261 | 0.948 | 0.976 | 0.298 |
| 6 m | 50.2945 | 0.621 | 0.624 | 0.245 |
| 4 m | 70.0925 | 0.371 | 0.371 | 0.197 |
| 2 m | 144.4905 | 0.031 | 0.031 | 0.071 |

**At LF, the primary-current rise matters more than the nominal wattage.** The 100 nF series coupling and magnetizing branch interact below 1 MHz. The linear model predicts 0.85 A RMS near 215 kHz and 2.18 W of fundamental near 252 kHz. In sensitivity cases with ±20% magnetizing impedance and ±5% capacitance varied together, the peak current moves to 193–245 kHz and 0.80–0.93 A RMS. Fundamental power at 2200 m moves to 0.20–0.63 W and at 630 m to 1.42–1.63 W. These are illustrative parameter changes rather than uncertainty limits. At 2200 m and 630 m the nominal bridge current would be roughly 36 and 30 mA RMS per pin with perfect sharing. TI's recommended output-current magnitude is 24 mA. The modeled LF readings identify potential driver stress and require a large-signal transformer, current, and temperature check before claiming usable power. [TI ACT244 datasheet, §5.3](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

**At VHF, matching the TIS points leaves the 2 m output poorly constrained.** The nominal model gives 147 mW at 100 MHz and 31 mW at 144.4905 MHz. With both TIS calibration markers refitted, 0 ns inter-bank skew gives 72 mW at 2 m, 3 ns gives 4 mW, and 3.46 ns gives cancellation in the ideal symmetric model. These are sensitivity cases, not a likely range or a lower bound. The guide gives only a qualitative observation at 100 MHz and no 2 m result. At 2 m a half-cycle is 3.46 ns. The effective response of the input gate, the complementary bridge paths, and the wound transformer dominates the uncertainty.

The [3:6 winding study](LF-3-6.md) extends the 2200 m analysis with a coupling-capacitance sweep, a current limit check, and quarter-power bench candidates.

## Reproduce the results

From this model directory, run the commands below with Python 3, NumPy, and gnuplot. CSVs go to the project's ignored `generated/tis-1w/` directory. The optional bench input is the sealed HP 437B report's `points.csv`.

```sh
python3 sweep.py
gnuplot plot.gp

python3 sweep.py --bench-points /path/to/sealed/report/points.csv
```

The [solver](sweep.py) checks Fourier/FFT power agreement, passive power balance, and harmonic-count convergence at representative frequencies. The [plot script](plot.gp) regenerates the figure from the sweep and TIS comparison CSVs. Practical accuracy remains limited by the published measurement setup and model assumptions. The 50 Ω results do not characterize operation into a chosen LPF, mismatched load, or antenna.
