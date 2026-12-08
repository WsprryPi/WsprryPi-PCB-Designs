# ADT2-71T+ on the single ACT244 carrier

The circuit drives the transformer's primary from the existing DC block. One end of the full secondary is grounded, the opposite end feeds the mezzanine, and the center tap is open. The nominal secondary-to-primary turns ratio is √2. The existing carrier model retains the 5.0 V supply, eight directly tied SN74ACT244PW outputs with simultaneous transitions, C4, detector, 50 mm feed, five-element filter with coil Q of 50, and 50 Ω termination. Corner 1 uses the typical drive curves. Corner 2 uses the weak 4.5 V curves referred to 5.0 V. There is no additional 0.5 dB pad. [Carrier assumptions](ACT244-MODE-WINDOWS.md) · [Filter populations and mode frequencies](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv)

## Transformer models

Mini-Circuits publishes typical average insertion loss, input return loss and output balance. Its complex S-parameter archive could not be retrieved. The two passive linear equivalents below fit the insertion and return magnitudes at the 25 tabulated frequencies from 3 kHz to 100 MHz. They approximate differential transmission using the published average insertion loss, neglect common-mode coupling, and assume nominally matched 50 Ω primary and 100 Ω differential secondary during fitting. The operating circuit instead uses the actual filter model. Output phase unbalance specifies the relative phase of the two secondary ends and does not identify primary reflection phase. Neither fit establishes the production tolerance, saturation behavior, or the input impedance above the data range. [Manufacturer data](https://minicircuits.com/pages/s-params/ADT2-71T%2B_VIEW.pdf) · [Part datasheet](https://www.minicircuits.com/WebStore/dashboardPdf?model=ADT2-71T%2B)

Both fits have a shunt magnetizing inductance and a parallel series R–L branch representing core dispersion and loss. A series winding resistance precedes the ideal transformer. The high-frequency fit adds either a series leakage network or a shunt winding-capacitance network. All values are primary-referred.

| Element | Series leakage fit | Shunt capacitance fit |
|---|---:|---:|
| Magnetizing L | 2.277 mH | 2.281 mH |
| Core series R and L | 232.5 Ω and 9.369 mH | 228.7 Ω and 10.646 mH |
| Series winding R | 0.678 Ω | 1.089 Ω |
| High-frequency reactance | 93.10 nH series | 36.19 pF shunt |
| Additional loss branch | 1.880 Ω in parallel with 45.72 nH, in series with the winding | 1.489 kΩ in series with 13.61 pF, across the primary |

The fit minimizes the squared insertion- and return-loss residuals scaled by 0.08 and 1.5 dB respectively. At 50 MHz, measured insertion and return loss are 0.46 and 12.93 dB. The series fit yields approximately 0.56 and 11.1 dB, the shunt fit 0.58 and 11.2 dB. At 100 kHz, measured values are 0.05 and 32.43 dB, versus 0.06 and 32.5 dB for series, and 0.10 and 32.7 dB for shunt. Edge-current predictions depend on extrapolating above 100 MHz. These alternative fits are sensitivity cases, not statistical bounds.

## Sweep and checks

The study evaluates the endpoints and midpoint of each saved window, including 22 m ISM, through 6 m. Shared points are simulated once per corner and equivalent. The 71 distinct band/frequency pairs give 284 main transients. Each uses 42 periods with maximum timestep T/2200. The reported load power is the fundamental over the last four periods. Peak is the largest absolute current among the eight output pins. Each band's minimum-power and maximum-current cases and all 2200 m cases were also run for 84 periods at T/4400. The table takes the lower power and higher current over both drive corners and available refinements. A separate 2200 m control removes the shunt fit's high-frequency capacitance network while retaining its primary inductive branches and series resistance. The CSV labels this run cap_lf_control. The magnetizing-inductor current and the total of the two core branch currents are recorded separately in the refinement rows. [Simulation results](docs/act244-adt2-71t-windows.csv)

## Window results

| Band | Window | Series min mW | Series peak mA/pin | Shunt min mW | Shunt peak mA/pin |
|---|---|---:|---:|---:|---:|
| 2200 m | WSPR | 135.4 | 15.7 | 131.6 | 68.2 |
| 630 m | WSPR | 134.1 | 15.5 | 130.7 | 67.2 |
| 630 m | QRSS | 135.1 | 15.7 | 131.6 | 67.1 |
| 160 m | WSPR | 131.6 | 15.9 | 131.0 | 66.9 |
| 160 m | QRSS | 131.5 | 15.8 | 130.9 | 66.9 |
| 80 m | WSPR | 126.6 | 16.9 | 130.8 | 66.8 |
| 80 m | QRSS | 126.5 | 16.9 | 130.8 | 66.8 |
| 60 m | WSPR | 121.6 | 17.9 | 130.7 | 66.8 |
| 60 m | QRSS | 121.6 | 17.9 | 130.6 | 67.1 |
| 40 m | WSPR | 117.2 | 16.9 | 130.5 | 66.7 |
| 40 m | QRSS | 117.2 | 16.9 | 130.5 | 67.5 |
| 30 m | WSPR | 110.8 | 16.9 | 130.2 | 66.9 |
| 30 m | QRSS | 110.7 | 16.9 | 130.2 | 67.8 |
| 22 m | WSPR | 104.7 | 16.0 | 129.9 | 67.3 |
| 22 m | QRSS | 104.7 | 16.0 | 129.9 | 68.0 |
| 20 m | WSPR | 103.8 | 16.9 | 129.8 | 67.3 |
| 20 m | QRSS | 103.8 | 16.9 | 129.8 | 68.0 |
| 17 m | WSPR | 97.1 | 20.9 | 129.5 | 67.5 |
| 17 m | QRSS | 97.1 | 20.9 | 129.5 | 68.0 |
| 15 m | WSPR | 92.3 | 14.8 | 129.2 | 67.6 |
| 15 m | QRSS | 92.3 | 14.8 | 129.2 | 67.9 |
| 12 m | WSPR | 86.2 | 20.6 | 128.9 | 67.7 |
| 12 m | QRSS | 86.2 | 20.7 | 128.9 | 67.9 |
| 10 m | WSPR | 81.4 | 14.2 | 128.6 | 67.6 |
| 10 m | QRSS | 81.4 | 14.2 | 128.6 | 67.8 |
| 6 m | WSPR | 52.8 | 11.1 | 126.5 | 67.2 |
| 6 m | QRSS | 52.8 | 11.1 | 126.5 | 67.2 |
