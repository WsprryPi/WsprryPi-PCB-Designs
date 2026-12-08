# ADT2-71T+ measured four-port carrier model

Mini-Circuits supplies an [S4P archive](https://www.minicircuits.com/pages/s-params/ADT2-71T%2B_S4P.zip) on its [product page](https://www.minicircuits.com/WebStore/dashboard.html?model=ADT2-71T%2B). It contains one laboratory sweep, 512 frequencies from 9 kHz to 300 MHz, 50 Ω reference impedances, dB and degrees, measured June 7, 2011. The file is named ADT2-71T+_S4P_UNIT_3.S4P. Its internal header reads UNIT#1, lot E103704. Its SHA-256 is ef8a22af563a7b8ac4f82fee6e4adf8b040040b07c2bd095457f737c0149ec04.

## Port configuration and calculation

The file identifies ports 1, 2, 3 and 4 as package pins 3, 1, 6 and 4, respectively. The carrier uses pin 3 for drive, pin 4 for filter feed, pins 1 and 6 for return, and leaves center tap 5 open. Pin 5 has no independent measurement port. At 100 kHz the secondary common-mode reflection is approximately −0.98, consistent with a low-impedance fixture return. Simply shorting the two winding returns in the original four-port collapses the midband transmission and does not represent the intended floating tap. The exact fixture connection to the tap is not specified in the S4P header.

Two reductions of the same complex data test that fixture assumption. The floating-reference case treats the instrument reference as the tap return and floats it by enforcing zero net current into the four winding ends. With M = I − S and u a column of four ones, this gives S′ = S + Mu(uᵀMu)⁻¹uᵀM. It then shorts the two intended ground ends with reflection coefficient −1 and retains the two active ports with 50 Ω references. The differential case grounds pin 1 and takes the voltage across the full secondary, imposing zero secondary common-mode current with an open common-mode termination. The differential port uses a 100 Ω reference. Both circuits drive the actual project filter and its 50 Ω load. Voltage polarity can be reversed consistently without changing load power or pin-current magnitude in this circuit. The difference between the two reductions is a fixture sensitivity, not a manufacturing tolerance.

A stable, reciprocal rational two-port was fitted to the complex reflections and transmissions. Before carrier correction, the RMS error in complex wave coefficients over the measured frequencies was 0.0026 for floating reference and 0.0039 for differential. An additional stable band-limited correction matches the interpolated complex coefficients at each carrier, including phase, leaving the DC and infinite-frequency asymptotes unchanged. It uses B = 2p/(1+p)², p = s/(2πf_carrier), and correction B[Re(Δ) − Im(Δ)(1−p)/(1+p)]. The largest singular values remained below 1 on the passivity-check grid from 1 Hz to 100 GHz for every corrected model. The measured range alone is empirical. Edge harmonics above 300 MHz use the rational continuation.

The [carrier](ACT244-ADT2-71T-WINDOWS.md) retains eight directly tied ACT244 outputs at regulated 5.0 V, aligned switching, the typical and weak drive cases, C4 and detector, 50 mm feed, project L-C-L-C-L filters at coil Q of 50, and a 50 Ω termination. No supplemental matched transformer-loss pad is added. The 14 WSPR and 13 QRSS windows each use their lower edge, midpoint and upper edge. That gives 71 distinct band/frequency points, 284 transients per full two-reduction sweep. The initial rational model uses 42 periods at maximum timestep T/1600 with each band's limiting cases rechecked at T/3200. The final carrier-corrected sweep uses T/2000. Fundamental power is integrated over the final four periods and pin current is the maximum absolute instantaneous current across all eight package pins. [Filter windows](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv) · [Point results](docs/act244-adt2-71t-s4p-windows.csv)

## Magnetizing current

For the floating-reference model the open-secondary input admittance was calculated from the complex two-port and interpolated in reciprocal frequency between the 100 and 200 kHz samples. Applying its susceptance to the simulated primary fundamental voltage gives 2.08–2.14 mA peak reactive current in the whole primary across the 2200 m WSPR window and both drive strengths. The corresponding effective shunt inductance is about 1.67 mH. Total open-secondary fundamental excitation including loss is 2.26–2.33 mA peak. These are fundamental components. The full loaded per-pin figures in the table come directly from the switched transient.

## Results by mode

Values are the final carrier-corrected results. Minimum mW and maximum mA per pin each combine both drive corners.

| Band | Mode | Floating reference min mW | Peak mA | Differential min mW | Peak mA |
|---|---|---:|---:|---:|---:|
| 2200 m | WSPR | 134.05 | 15.61 | 134.09 | 15.58 |
| 630 m | WSPR | 132.66 | 15.46 | 132.69 | 15.44 |
| 630 m | QRSS | 133.67 | 15.60 | 133.70 | 15.58 |
| 160 m | WSPR | 130.40 | 15.36 | 130.36 | 15.29 |
| 160 m | QRSS | 130.28 | 15.34 | 130.24 | 15.28 |
| 80 m | WSPR | 125.97 | 15.91 | 125.78 | 15.30 |
| 80 m | QRSS | 125.92 | 15.90 | 125.72 | 15.30 |
| 60 m | WSPR | 121.72 | 16.93 | 121.34 | 15.48 |
| 60 m | QRSS | 121.71 | 16.93 | 121.32 | 15.48 |
| 40 m | WSPR | 117.81 | 17.96 | 117.12 | 15.58 |
| 40 m | QRSS | 117.79 | 17.96 | 117.10 | 15.57 |
| 30 m | WSPR | 110.71 | 18.89 | 109.44 | 15.90 |
| 30 m | QRSS | 110.70 | 18.89 | 109.43 | 15.89 |
| 22 m | WSPR | 103.69 | 20.63 | 101.66 | 16.29 |
| 22 m | QRSS | 103.69 | 20.64 | 101.66 | 16.29 |
| 20 m | WSPR | 102.61 | 21.35 | 100.47 | 15.94 |
| 20 m | QRSS | 102.61 | 21.35 | 100.47 | 15.94 |
| 17 m | WSPR | 95.10 | 18.13 | 91.92 | 16.13 |
| 17 m | QRSS | 95.10 | 18.13 | 91.92 | 16.13 |
| 15 m | WSPR | 89.82 | 23.49 | 85.96 | 13.47 |
| 15 m | QRSS | 89.82 | 23.49 | 85.96 | 13.47 |
| 12 m | WSPR | 83.71 | 17.57 | 78.74 | 15.06 |
| 12 m | QRSS | 83.71 | 17.57 | 78.74 | 15.06 |
| 10 m | WSPR | 78.92 | 17.50 | 73.20 | 12.43 |
| 10 m | QRSS | 78.92 | 17.50 | 73.21 | 12.43 |
| 6 m | WSPR | 55.18 | 12.10 | 44.72 | 13.82 |
| 6 m | QRSS | 55.18 | 12.10 | 44.72 | 13.82 |
