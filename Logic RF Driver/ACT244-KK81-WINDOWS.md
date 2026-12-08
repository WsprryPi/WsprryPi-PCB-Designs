# T2-1-KK81+ on the directly tied ACT244 carrier

This study uses the regulated 5.0 V, eight-output, aligned-switching [ACT244 carrier](ACT244-MODE-WINDOWS.md) with its detector, DC block, 50 mm feed, Q=50 populated filter and 50 Ω termination. It samples the two endpoints and midpoint of each of the 14 WSPR and 13 QRSS windows in the [filter model](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv) from 2200 m through 6 m. The 22 m ISM population is included. The filtered power is the fundamental. Peak pin current is the largest absolute instantaneous current across the eight individual package output pins over four periods following 38 settling periods. Corner 1 is TI typical and corner 2 uses the weak 4.5 V output curves referenced to a 5.0 V rail. The model assumes linear magnetics and uses the winding loss model in place of the earlier 0.5 dB loss allowance.

## Transformer equivalents

The primary faces the driver and the secondary faces the mezzanine. The ideal voltage ratio is √2. Mini-Circuits lists an S-parameter download, but the file could not be retrieved for this study. The simulations use the two typical magnitude tables in the [exact-part datasheet](https://www.minicircuits.com/WebStore/dashboardPdf?model=T2-1-KK81%2B). They assume a 50 Ω primary and a matched 100 Ω secondary for the manufacturer data. The operating circuit terminates the filter in 50 Ω.

At 50 kHz, a lossy shunt admittance across the ideal primary gives an inductance estimate from the paired insertion and return losses. With transmitted and reflected power fractions T and R, the normalized conductance is g=(1−R−T)/T and the susceptance magnitude is b=√(4/T−(2+g)²). The primary inductance is 50/(2πfb). The exact-part performance table gives 167.4 µH from 1.72 dB and 7.90 dB. The first-page table gives 192.6 µH from 1.34 dB and 8.81 dB. These are inferred small-signal values. They represent neither a tolerance specification nor a saturation measurement.

The main sweep uses 167.4 µH. Two alternatives assign the high-frequency mismatch to 11.42 pF of primary shunt capacitance or 28.56 nH of primary series leakage inductance. Both reproduce the 100.87 MHz return loss within 0.12 dB. For each carrier the equivalent primary shunt conductance represents the residual dissipation after accounting for reactive mismatch. Conductance is set to reproduce insertion loss at the manufacturer anchors and interpolated in inverse frequency below 1 MHz and log frequency above. This conductance is held constant over each waveform. The secondary drives the project's frequency-dependent filter impedance. No separate connector-loss allowance was added.

These equivalents illustrate phase sensitivity. They do not uniquely reproduce the measured transformer or bound its response at switching harmonics. For example, at 10.86 MHz the two equivalents give return losses of 32.4 and 31.5 dB versus the published 22.77 dB, while both match the 0.15 dB insertion loss. Pin peaks therefore remain conditional. Complex wideband data, particularly primary input impedance with the operating load, would support a better transient fit. Core behavior at operating volt-seconds remains a hardware check. [Manufacturer's description of transformer characterization](https://www.minicircuits.com/appdoc/AN20-001.html)

## Simulation records

The [point results](docs/act244-kk81-mode-windows.csv) include frequency, mode membership, drive corner, topology, fitted primary inductance, effective core-loss resistance, fundamental load power, pin peak, magnetizing-branch peak and last-period convergence metric. The magnetizing branch current excludes the parallel loss resistor. For each main equivalent there are 71 distinct band/frequency pairs and 142 transients, with maximum timestep T/2200. The 2200 m sensitivity uses the alternate inductance and first-page loss data at T/4400. An additional LF control removes the high-frequency parasitic while retaining the 167.4 µH magnetizing and core-loss branches.

## Results by saved window

Power is the lower value across the sampled drive and transformer cases. The columns for current each give the highest peak across drive cases for that transformer equivalent.

| Band | Mode | Minimum mW | Series leakage peak mA | Shunt capacitance peak mA |
|---|---|---:|---:|---:|
| 2200 m | WSPR | 143.7 | 17.0 | 35.6 |
| 630 m | WSPR | 140.9 | 16.4 | 36.5 |
| 630 m | QRSS | 142.0 | 16.5 | 36.4 |
| 160 m | WSPR | 141.0 | 16.7 | 36.9 |
| 160 m | QRSS | 140.8 | 16.7 | 36.9 |
| 80 m | WSPR | 140.4 | 20.2 | 36.8 |
| 80 m | QRSS | 140.3 | 20.2 | 36.9 |
| 60 m | WSPR | 139.8 | 21.3 | 36.8 |
| 60 m | QRSS | 139.8 | 21.3 | 36.8 |
| 40 m | WSPR | 139.1 | 22.3 | 36.7 |
| 40 m | QRSS | 139.1 | 22.3 | 36.7 |
| 30 m | WSPR | 137.9 | 21.8 | 36.6 |
| 30 m | QRSS | 137.9 | 21.8 | 36.6 |
| 22 m | WSPR | 136.4 | 21.5 | 36.6 |
| 22 m | QRSS | 136.4 | 21.5 | 36.6 |
| 20 m | WSPR | 136.0 | 33.9 | 36.5 |
| 20 m | QRSS | 136.0 | 33.9 | 36.5 |
| 17 m | WSPR | 134.0 | 39.5 | 36.5 |
| 17 m | QRSS | 134.0 | 39.5 | 36.5 |
| 15 m | WSPR | 132.4 | 39.3 | 36.4 |
| 15 m | QRSS | 132.4 | 39.3 | 36.4 |
| 12 m | WSPR | 130.3 | 47.2 | 36.2 |
| 12 m | QRSS | 130.3 | 47.2 | 36.2 |
| 10 m | WSPR | 129.0 | 20.2 | 36.3 |
| 10 m | QRSS | 129.0 | 20.2 | 36.3 |
| 6 m | WSPR | 115.6 | 18.7 | 34.0 |
| 6 m | QRSS | 115.6 | 18.7 | 34.0 |
