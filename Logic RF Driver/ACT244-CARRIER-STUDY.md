# Fixed 5 V SN74ACT244 carrier

A single TI SN74ACT244PW can drive the existing band mezzanines to approximately 100 mW on HF in the nominal circuit model. It removes the BS170 gate-bias adjustment. A guaranteed 100 mW minimum, continuous-duty thermal margin, fault tolerance, and 2 m operation remain open.

## Candidate circuit

A valid 3.3 V square wave drives all eight ACT inputs. Both active-low enables are held low during transmission. Each output has its own 56 Ω series resistor. The eight resistors meet at RF_RAW, feeding the activity detector and the existing DC-blocking C4. A factory-installed transformer follows C4 on the common carrier. Its secondary has twice the primary turns. The transformer feeds the existing 50 Ω mezzanine interface. A nominal 50 Ω load reflects as 12.5 Ω before losses. This configuration uses the existing supply connections and has no bias or tuning control. An actual winding and core are still to be selected.

## Model

The simulation uses TI’s ACT244_OUT pull-up and pull-down current tables, ramp data, die capacitance and the eight individual PW output-package parasitics. A weighted transition approximates each output. A common ideal clock is assumed, with optional delay on one channel. The model omits actual host drive, package supply and ground bounce, on-die crossover power, clamp behavior outside the operating region and measured channel skew. The steepest switching spikes are sensitive to these assumptions. The separate package-power estimate below uses TI’s operating data. [TI model, SCAM015](https://www.ti.com/lit/zip/scam015) · [TI datasheet](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

The simulation retains the project’s detector branch, nearest-frequency Samsung C4 fit and 50 mm lossless feed. Each frequency uses its existing five-element L-first population at the minimum-loss target in the project CSV. A 50 Ω resistor terminates the mezzanine. Coil series resistance uses Q at the carrier. Nominal Q is 50. The transformer ratio is ideal. A matched 0.5 dB loss network on the secondary represents an assumed loss budget. There is no specific transformer S-parameter model, magnetizing current, core loss curve, winding capacitance, connector extraction or modeled coil self-resonance. Accuracy decreases near the band extremes. [Filter values](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv) · [Reference circuit](30M-TRANSMITTER.md)

## Choosing the fixed components

The following 30 m results are fundamental power at the load. Peak current is the larger absolute peak across all eight outputs. The delay column is an illustrative one-channel mismatch. TI does not specify this test value as the expected same-package skew.

| Primary to secondary turns | Individual resistors | Added loss | Delay | RF power | Peak pin current |
|---|---:|---:|---:|---:|---:|
| Direct | 33 Ω | 0 dB | 0 | 64.7 mW | 10.2 mA |
| 2 to 3 | 33 Ω | 0 dB | 0 | 118.1 mW | 17.1 mA |
| 2 to 3 | 33 Ω | 0.5 dB | 0.5 ns | 105.4 mW | 62.0 mA |
| 1 to 2 | 47 Ω | 0.5 dB | 0.5 ns | 119.1 mW | 40.0 mA |
| 1 to 2 | 56 Ω | 0.5 dB | 0 | 106.3 mW | 21.1 mA |
| 1 to 2 | 56 Ω | 0.5 dB | 0.25 ns | 106.3 mW | 23.7 mA |
| 1 to 2 | 56 Ω | 0.5 dB | 0.5 ns | 106.3 mW | 33.5 mA |
| 1 to 2 | 82 Ω | 0.5 dB | 0.5 ns | 79.1 mW | 22.2 mA |

With 56 Ω per output, the worst pin RMS at 30 m is 14.2 mA with matched timing and 14.4 mA with 0.5 ns delay. TI specifies ±24 mA recommended output current. Its DC and absolute maximum continuous ratings do not define an allowed repetitive RF pulse envelope. The sum of the eight output currents is a signal-current measurement, distinct from actual VCC or GND pin current. [TI datasheet, sections 5.1 and 5.3](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

## Modeled band and fault behavior

| Population | Test MHz | Load mW | Pin RMS mA | Pin peak mA |
|---|---:|---:|---:|---:|
| 2200m | 0.13750 | 107.30 | 14.02 | 22.82 |
| 630m | 0.47590 | 106.89 | 14.06 | 21.64 |
| 160m | 1.83800 | 106.65 | 14.08 | 21.30 |
| 80m | 3.57000 | 106.60 | 14.10 | 21.23 |
| 60 & 80m | 5.28865 | 106.54 | 14.11 | 21.19 |
| 40m | 7.04000 | 106.46 | 14.13 | 21.15 |
| 30 & 40m | 10.14010 | 106.30 | 14.16 | 21.10 |
| 22m | 13.55547 | 106.10 | 14.20 | 21.04 |
| 20 & 22m | 14.09700 | 106.07 | 14.21 | 21.03 |
| 17m | 18.10600 | 105.84 | 14.25 | 20.97 |
| 15 & 17m | 21.09600 | 105.67 | 14.28 | 20.92 |
| 12m | 24.92600 | 105.45 | 14.32 | 20.86 |
| 10 & 12m | 28.12595 | 105.28 | 14.36 | 20.82 |
| 6m | 50.29440 | 104.17 | 14.55 | 20.52 |
| 2m | 144.49000 | 99.42 | 14.78 | 19.38 |

At 30 m, the 4.5 V slow IBIS corner gives 80.9 mW. Changing only coil Q from 50 to 25 at 5 V gives 86.6 mW. The fast 5.5 V corner gives 133.1 mW and 28.8 mA peak. The 5 V nominal result has 0.27 dB margin above 100 mW. Component tolerances, an actual transformer, the supply available at the carrier, and the selected driver sample can consume that margin.

Leaving the 30 m mezzanine installed and replacing its load with 1 MΩ increased pin current to about 28 mA RMS and 39 mA peak. A 0.1 Ω termination gave about 5 mA RMS and 24 mA peak. These are two resistive fault cases at the mezzanine output. Arbitrary cable phases, a removed filter, hot plugging and fault endurance remain untested. Operator bias adjustment is eliminated by the proposed circuit. Survival under incorrect connection requires separate evidence.

## Weak drive with a regulated 5.0 V rail

This sensitivity run holds the modeled chip supply at 5.000 V, references the pull-up table to that rail, and retains the weak IBIS current tables, capacitance and slow edges from the earlier 4.5 V case. TI characterizes that IBIS column at 4.5 V and 100 °C model temperature. Transferring it to 5 V estimates sensitivity to weak drive. Actual process-only weak drive at 5 V remains unverified. TI also supplies a separate encrypted HSPICE WEAK process library. The local ngspice simulator cannot execute that model. [TI IBIS model](https://www.ti.com/lit/zip/scam015) · [TI HSPICE model](https://www.ti.com/lit/zip/scej183)

All 15 carrier frequencies use the existing filter population, 56 Ω per output, 1-to-2 turns, 0.5 dB assumed loss, coil Q of 50, matched output timing and a 50 Ω load. Results below use the finer transient step. The maximum change with timestep refinement was 0.014 mW. Both runs gave the same threshold classifications.

| Population | Carrier MHz | Fundamental mW after filter | At least 100 mW |
|---|---:|---:|---|
| 2200m | 0.137500 | 100.50 | Yes |
| 630m | 0.475900 | 100.11 | Yes |
| 160m | 1.838000 | 99.89 | No |
| 80m | 3.570000 | 99.85 | No |
| 60 & 80m | 5.288650 | 99.79 | No |
| 40m | 7.040000 | 99.71 | No |
| 30 & 40m | 10.140100 | 99.55 | No |
| 22m | 13.555475 | 99.35 | No |
| 20 & 22m | 14.097000 | 99.32 | No |
| 17m | 18.106000 | 99.07 | No |
| 15 & 17m | 21.096000 | 98.88 | No |
| 12m | 24.926000 | 98.64 | No |
| 10 & 12m | 28.125950 | 98.44 | No |
| 6m | 50.294400 | 97.01 | No |
| 2m | 144.490000 | 88.55 | No |

Only 2200 m and 630 m clear the numerical target. Both margins are below 0.5 mW, and actual transformer and filter losses remain unmeasured. The separate 2 m package-current estimate below does not enter the RF-power classification.

## Supply and continuous operation

TI gives 45 pF typical power-dissipation capacitance per buffer, measured at 1 MHz. For eight switching outputs on 5 V, the first-order estimate from eight times Cpd × V² × f is 91 mW at 30 m, 253 mW at 10 m, 453 mW at 6 m and 1.30 W at 2 m. The corresponding internal dynamic supply current at 2 m is about 260 mA before external load delivery. TI lists 200 mA absolute maximum continuous current through VCC or GND and 126.2 °C/W junction-to-ambient for the PW package on its specified test board. The extrapolation flags 2 m as unsuitable for a design commitment and makes supply current and temperature particularly important on 10 m and 6 m. It is not a measured junction temperature or current. [TI datasheet, sections 5.1, 5.4 and 5.7](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

## Evidence and numerical checks

Runs used KiCad’s ngspice 45.2 on the working checkout based on efe76c2. The TI archive SHA-256 was af8d3203f3e8903b7a33dcdee2701c20d8cd50ae08a2496cf5f29544f6716c44. The local study script, case CSVs, generated decks and logs are under the ignored generated/act244-carrier directory. Vendor model files stay there. The comparison uses the project’s retained electrical-model inputs and has no new schematic or PCB revision.

Power is the squared fundamental peak voltage divided by twice the load resistance. Each run compares the final two four-cycle windows. Five representative band cases also used a halved maximum timestep and a longer transient. The initial near-short case had 0.24% late-window power drift. It was rerun for 100 cycles alongside the open case. The study supports nominal operation into a dummy load and prioritizes bench checks of per-band output, package supply current, temperature, and load-disconnect behavior.

## Direct ties versus 56 Ω per output at 5 V

The TIS-1W designer reports negligible shoot-through in its tested four-chip bridge and chose direct output ties. The single-chip carrier drives one end of its transformer. The 56 Ω option was chosen to limit current when one channel changes state ahead of the other seven. Under equal sharing the eight resistors place 7 Ω in series with the combined RF source. The ideal 1-to-2 turns transformer reflects a nominal 50 Ω secondary load as 12.5 Ω. The 7 Ω thus costs substantial carrier power. [TIS-1W guide, pp. 3–4](https://turnislandsystems.com/wp-content/uploads/2025/09/TIS-1W.pdf#page=3)

Both configurations retain the same eight individual TI output and PW package models, the same detector, C4, 1-to-2 turns ratio, assumed 0.5 dB loss, 50 mm feed, Q of 50 and per-band filter into 50 Ω. Direct ties join eight ideal 0 V current probes at the common output node. Every simulation uses a 5.000 V supply. Weak drive reuses the weak IBIS column as described above. Each band label identifies one carrier test frequency. Power is the fundamental at the filtered load. Pin RMS and absolute peak are the largest across the eight package pins for each metric.

### Weak drive, matched timing

| Band (m) | MHz | 56 Ω mW | Direct mW | 56 Ω RMS mA | Direct RMS mA | 56 Ω peak mA | Direct peak mA |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2200 | 0.137500 | 100.50 | 225.68 | 13.56 | 20.36 | 18.60 | 28.30 |
| 630 | 0.475900 | 100.11 | 225.07 | 13.60 | 20.45 | 18.46 | 28.11 |
| 160 | 1.838000 | 99.89 | 224.27 | 13.60 | 20.45 | 18.45 | 28.06 |
| 80 | 3.570000 | 99.85 | 224.04 | 13.61 | 20.47 | 18.47 | 28.09 |
| 60 | 5.288650 | 99.79 | 223.81 | 13.62 | 20.48 | 18.48 | 28.10 |
| 40 | 7.040000 | 99.71 | 223.54 | 13.62 | 20.49 | 18.47 | 28.09 |
| 30 | 10.140100 | 99.55 | 223.04 | 13.64 | 20.50 | 18.46 | 28.06 |
| 22 | 13.555475 | 99.35 | 222.47 | 13.65 | 20.52 | 18.45 | 28.03 |
| 20 | 14.097000 | 99.32 | 222.38 | 13.65 | 20.53 | 18.44 | 28.03 |
| 17 | 18.106000 | 99.07 | 221.74 | 13.66 | 20.55 | 18.43 | 28.00 |
| 15 | 21.096000 | 98.88 | 221.26 | 13.68 | 20.57 | 18.41 | 27.98 |
| 12 | 24.926000 | 98.64 | 220.66 | 13.69 | 20.59 | 18.40 | 27.93 |
| 10 | 28.125950 | 98.44 | 220.16 | 13.70 | 20.61 | 18.39 | 27.95 |
| 6 | 50.294400 | 97.01 | 216.54 | 13.74 | 20.65 | 18.33 | 28.72 |
| 2 | 144.490000 | 88.55 | 193.80 | 13.26 | 19.77 | 18.20 | 32.50 |

### Typical drive, matched timing

| Band (m) | MHz | 56 Ω mW | Direct mW | 56 Ω RMS mA | Direct RMS mA | 56 Ω peak mA | Direct peak mA |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2200 | 0.137500 | 107.29 | 250.30 | 14.01 | 21.45 | 22.81 | 37.21 |
| 630 | 0.475900 | 106.87 | 249.69 | 14.05 | 21.57 | 21.65 | 34.49 |
| 160 | 1.838000 | 106.64 | 248.73 | 14.07 | 21.62 | 21.27 | 33.54 |
| 80 | 3.570000 | 106.58 | 248.46 | 14.09 | 21.70 | 21.21 | 33.26 |
| 60 | 5.288650 | 106.52 | 248.19 | 14.11 | 21.77 | 21.17 | 33.12 |
| 40 | 7.040000 | 106.44 | 247.89 | 14.13 | 21.85 | 21.14 | 33.05 |
| 30 | 10.140100 | 106.28 | 247.32 | 14.16 | 21.98 | 21.08 | 32.91 |
| 22 | 13.555475 | 106.09 | 246.71 | 14.20 | 22.12 | 21.03 | 32.91 |
| 20 | 14.097000 | 106.06 | 246.62 | 14.20 | 22.14 | 21.02 | 32.84 |
| 17 | 18.106000 | 105.82 | 245.94 | 14.25 | 22.30 | 20.96 | 32.81 |
| 15 | 21.096000 | 105.65 | 245.47 | 14.28 | 22.42 | 20.92 | 32.76 |
| 12 | 24.926000 | 105.44 | 244.88 | 14.32 | 22.58 | 20.86 | 32.65 |
| 10 | 28.125950 | 105.26 | 244.41 | 14.35 | 22.70 | 20.79 | 32.56 |
| 6 | 50.294400 | 104.17 | 241.27 | 14.55 | 23.48 | 20.42 | 35.74 |
| 2 | 144.490000 | 99.42 | 225.82 | 14.78 | 24.99 | 19.38 | 46.82 |

### Effect of timing mismatch

One output was delayed on both edges while seven retained their original timing. The delays are hypothetical. Opposing pin current is the smaller of total sourcing and total sinking current at each instant. Its cycle mean distinguishes brief pin-to-pin current from current delivered to the load. Internal crossover current inside a single output stage is outside this metric and the model.

| Band (m) | Drive | Delay (ns) | Series Ω | Load mW | Pin RMS mA | Pin peak mA | Opposing peak mA | Opposing mean mA |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2200 | weak | 0 | 56 | 100.50 | 13.56 | 18.60 | 0.02 | 0.00 |
| 2200 | weak | 0 | 0 | 225.68 | 20.36 | 28.30 | 4.46 | 0.00 |
| 2200 | weak | 0.25 | 56 | 100.50 | 13.56 | 18.60 | 6.72 | 0.00 |
| 2200 | weak | 0.25 | 0 | 225.68 | 20.36 | 28.30 | 27.06 | 0.01 |
| 2200 | weak | 0.5 | 56 | 100.50 | 13.56 | 19.35 | 18.62 | 0.00 |
| 2200 | weak | 0.5 | 0 | 225.68 | 20.38 | 66.19 | 66.19 | 0.02 |
| 2200 | typ | 0 | 56 | 107.29 | 14.01 | 22.81 | 1.31 | 0.00 |
| 2200 | typ | 0 | 0 | 250.30 | 21.45 | 37.21 | 11.12 | 0.00 |
| 2200 | typ | 0.25 | 56 | 107.29 | 14.01 | 25.44 | 12.63 | 0.00 |
| 2200 | typ | 0.25 | 0 | 250.30 | 21.48 | 85.43 | 85.43 | 0.02 |
| 2200 | typ | 0.5 | 56 | 107.29 | 14.01 | 31.42 | 31.42 | 0.00 |
| 2200 | typ | 0.5 | 0 | 250.30 | 21.58 | 194.63 | 194.63 | 0.04 |
| 30 | weak | 0 | 56 | 99.55 | 13.64 | 18.46 | 0.43 | 0.00 |
| 30 | weak | 0 | 0 | 223.04 | 20.50 | 28.06 | 4.28 | 0.01 |
| 30 | weak | 0.25 | 56 | 99.55 | 13.65 | 18.46 | 8.64 | 0.09 |
| 30 | weak | 0.25 | 0 | 223.04 | 20.82 | 32.11 | 32.11 | 0.52 |
| 30 | weak | 0.5 | 56 | 99.54 | 13.77 | 20.58 | 20.58 | 0.30 |
| 30 | weak | 0.5 | 0 | 223.03 | 22.26 | 71.13 | 71.13 | 1.29 |
| 30 | typ | 0 | 56 | 106.28 | 14.16 | 21.08 | 0.90 | 0.00 |
| 30 | typ | 0 | 0 | 247.32 | 21.98 | 32.91 | 7.94 | 0.01 |
| 30 | typ | 0.25 | 56 | 106.28 | 14.19 | 23.68 | 14.77 | 0.12 |
| 30 | typ | 0.25 | 0 | 247.32 | 23.78 | 89.96 | 89.96 | 1.23 |
| 30 | typ | 0.5 | 56 | 106.27 | 14.39 | 33.51 | 33.51 | 0.38 |
| 30 | typ | 0.5 | 0 | 247.31 | 29.79 | 198.90 | 198.90 | 2.64 |
| 10 | weak | 0 | 56 | 98.44 | 13.70 | 18.39 | 0.45 | 0.00 |
| 10 | weak | 0 | 0 | 220.16 | 20.61 | 27.95 | 4.56 | 0.02 |
| 10 | weak | 0.25 | 56 | 98.42 | 13.75 | 18.39 | 9.18 | 0.24 |
| 10 | weak | 0.25 | 0 | 220.14 | 21.52 | 33.49 | 33.45 | 1.37 |
| 10 | weak | 0.5 | 56 | 98.38 | 14.10 | 20.99 | 20.99 | 0.81 |
| 10 | weak | 0.5 | 0 | 220.08 | 25.23 | 72.22 | 72.22 | 3.51 |
| 10 | typ | 0 | 56 | 105.26 | 14.35 | 20.79 | 1.17 | 0.00 |
| 10 | typ | 0 | 0 | 244.41 | 22.70 | 32.56 | 8.03 | 0.04 |
| 10 | typ | 0.25 | 56 | 105.24 | 14.44 | 23.36 | 15.32 | 0.34 |
| 10 | typ | 0.25 | 0 | 244.39 | 27.30 | 90.67 | 90.67 | 3.42 |
| 10 | typ | 0.5 | 56 | 105.18 | 15.00 | 33.89 | 33.89 | 1.06 |
| 10 | typ | 0.5 | 0 | 244.33 | 40.44 | 199.34 | 199.34 | 7.38 |
| 2 | weak | 0 | 56 | 88.55 | 13.26 | 18.20 | 0.81 | 0.00 |
| 2 | weak | 0 | 0 | 193.80 | 19.77 | 32.50 | 3.18 | 0.02 |
| 2 | weak | 0.25 | 56 | 88.15 | 13.79 | 18.14 | 12.74 | 1.16 |
| 2 | weak | 0.25 | 0 | 193.26 | 25.92 | 43.85 | 37.97 | 5.59 |
| 2 | weak | 0.5 | 56 | 86.99 | 16.28 | 23.45 | 23.45 | 3.77 |
| 2 | weak | 0.5 | 0 | 191.79 | 40.01 | 77.30 | 77.30 | 16.22 |
| 2 | typ | 0 | 56 | 99.42 | 14.78 | 19.38 | 1.21 | 0.00 |
| 2 | typ | 0 | 0 | 225.82 | 24.99 | 46.82 | 9.24 | 0.22 |
| 2 | typ | 0.25 | 56 | 98.93 | 15.24 | 21.63 | 18.80 | 1.74 |
| 2 | typ | 0.25 | 0 | 225.15 | 42.46 | 90.51 | 90.51 | 18.57 |
| 2 | typ | 0.5 | 56 | 97.49 | 18.90 | 36.43 | 36.43 | 5.35 |
| 2 | typ | 0.5 | 0 | 223.64 | 79.50 | 202.27 | 202.27 | 41.13 |

### Interpretation and checks

Matched-timing current includes current delivered to the filter and switching transients from reactive loading. Delay sensitivity can increase pin-to-pin current while RF power changes little. The actual timing spread, nonlinear clamp and supply behavior, physical transformer, junction temperature and fault endurance remain unmeasured. A peak above TI’s DC operating-current reference does not by itself establish damage. The 2 m VCC/GND current concern applies to both options because all eight outputs switch. [TI ratings](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

All 124 ngspice runs completed. The maximum differences between the two timestep and run-length settings in the paired checks were 0.04% for carrier power, 0.13% for RMS pin current, 0.42% for peak pin current. Full results are stored locally in generated/act244-carrier/direct-vs-56.csv.

The [output resistor sweep](ACT244-RESISTOR-SWEEP.md) applies a 24 mA absolute pin-peak screen to matched timing and both one-channel delay cases at 5.0 V.

The [fixed transformer ratio sweep](ACT244-TRANSFORMER-RATIO.md) compares direct output ties with bypass and carrier-side step-up choices across all 15 filter populations.
