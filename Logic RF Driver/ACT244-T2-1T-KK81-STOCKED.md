# T2-1T-KK81+ on the 5 V ACT244 carrier

JLCPCB listed 13 Mini-Circuits T2-1T-KK81+ transformers, C7500879, at $9.7144 each in quantity one on December 3, 2026. The T2-1T-KK81+ is a 1:2 impedance transformer specified from 70 kHz to 200 MHz. The order code includes the T immediately after 1. [JLC stock](https://cart.jlcpcb.com/shoppingCart/smtGood/getComponentDetail?componentCode=C7500879) · [Mini-Circuits datasheet](https://www.minicircuits.com/pdfs/T2-1T-KK81.pdf) · [Manufacturer S4P archive](https://www.minicircuits.com/pages/s-params/T2-1T-KK81%2B_S4P.zip)

## Circuit and model

Eight SN74ACT244PW output pins join directly. C4 couples that node to transformer pin 4. The optional shared 1 Ω or 1.5 Ω series resistor goes between C4 and pin 4. Pin 1 feeds the existing filter, pins 3 and 6 go to RF ground, pin 2 (secondary center tap) stays open and pin 5 is unused. The simulation retains the detector, 50 mm feed, existing L-C-L-C-L values, inductor Q of 50 and 50 Ω output termination. Power is the carrier fundamental at the filter output. Peak current is the largest absolute instantaneous current of any individual package pin over the last four periods, including magnetizing current and harmonic loading. [Filter values and windows](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv) · [Driver model background](ACT244-ADT2-71T-MEASURED.md)

Both manufacturer S4P files cover 10 kHz–800 MHz and identify lot MK04280/0834. Archive SHA-256 is `8c8f28bec704ba68830a50cce282bc8fa8b2176bc5b946a964f8335bff9525a5`. The center tap has no separate measurement port. I used both a floating fixture reference and differential secondary with zero common-mode current, following the reductions documented in the driver model background. The equations include open-circuit excitation at LF. At 2200 m the nominal open-secondary reactive fundamental alone is about 47–48 mA peak in the whole primary for the directly connected floating-reference sample checked. With 1.5 Ω, the spot checks at both 2200 m window edges give 43.5–47.4 mA peak of whole-primary reactive fundamental excitation, with 222.6 mW maximum average real input power. That excitation current is included in the loaded pin-current results.

The direct and 1 Ω columns combine the typical and weak IBIS drive curves at 5.0 V, with aligned transitions. Each mode window is sampled at both ends and the midpoint. At each point the circuit uses a rational fit corrected to the measured complex coefficients at the carrier. The direct case also includes a finer harmonic check at the shared 6 m WSPR/QRSS boundary, 50.294400 MHz. The 1 Ω case includes checks matched to measured complex data through the first 17 harmonics or 800 MHz, whichever comes first, at each 6 m point and the WSPR low edge of 17, 15, 12 and 10 m. Higher harmonics use the fit continuation. The full runs use 42 periods and maximum steps of T/2000 direct and T/1600 with 1 Ω. The 1.5 Ω columns include the fast column as well, at all frequencies and for both transformer units and fixture reductions. These runs use T/1400 for typical/weak and T/1800 for fast. Harmonic rechecks at 6 m and the WSPR low edge of 17 through 10 m use T/3600 or T/4000. These are small-signal transformer data applied to a switching circuit. Part spread beyond the two samples, core compression, hardware parasitics and driver skew require physical characterization.

| Band | Mode | Direct min mW | Direct peak mA/pin | 1 Ω min mW | 1 Ω peak mA/pin | 1.5 Ω min mW | 1.5 Ω peak mA/pin |
|---|---|---:|---:|---:|---:|---:|---:|
| 2200 m | WSPR | 161.57 | 20.58 | 147.00 | 19.61 | 140.416 | 19.54 |
| 630 m | WSPR | 152.76 | 18.99 | 140.02 | 18.19 | 134.238 | 18.14 |
| 630 m | QRSS | 153.96 | 19.16 | 141.02 | 18.34 | 135.142 | 18.30 |
| 160 m | WSPR | 152.05 | 18.52 | 139.81 | 17.77 | 134.228 | 17.73 |
| 160 m | QRSS | 151.90 | 18.50 | 139.69 | 17.75 | 134.115 | 17.71 |
| 80 m | WSPR | 150.30 | 18.26 | 138.44 | 17.53 | 133.015 | 17.47 |
| 80 m | QRSS | 150.23 | 18.25 | 138.38 | 17.52 | 132.959 | 17.46 |
| 60 m | WSPR | 148.83 | 18.14 | 137.21 | 17.39 | 131.902 | 17.33 |
| 60 m | QRSS | 148.81 | 18.13 | 137.19 | 17.39 | 131.883 | 17.32 |
| 40 m | WSPR | 147.26 | 18.13 | 135.87 | 17.33 | 130.660 | 17.27 |
| 40 m | QRSS | 147.23 | 18.12 | 135.84 | 17.33 | 130.633 | 17.26 |
| 30 m | WSPR | 144.51 | 18.45 | 133.50 | 17.53 | 128.452 | 17.47 |
| 30 m | QRSS | 144.49 | 18.45 | 133.48 | 17.52 | 128.435 | 17.46 |
| 22 m | WSPR | 141.54 | 19.02 | 130.92 | 17.98 | 126.047 | 17.98 |
| 22 m | QRSS | 141.54 | 19.02 | 130.92 | 17.99 | 126.045 | 17.99 |
| 20 m | WSPR | 141.13 | 19.19 | 130.56 | 18.11 | 125.711 | 18.11 |
| 20 m | QRSS | 141.11 | 19.18 | 130.55 | 18.11 | 125.700 | 18.11 |
| 17 m | WSPR | 137.58 | 19.82 | 127.46 | 19.38 | 122.816 | 19.47 |
| 17 m | QRSS | 137.57 | 19.82 | 127.46 | 19.38 | 122.816 | 19.47 |
| 15 m | WSPR | 135.01 | 20.01 | 125.22 | 19.49 | 120.723 | 19.56 |
| 15 m | QRSS | 135.00 | 20.01 | 125.22 | 19.49 | 120.723 | 19.56 |
| 12 m | WSPR | 131.74 | 19.76 | 122.37 | 19.97 | 118.052 | 20.17 |
| 12 m | QRSS | 131.73 | 19.76 | 122.37 | 19.97 | 118.052 | 20.17 |
| 10 m | WSPR | 129.05 | 21.12 | 120.03 | 20.54 | 115.861 | 20.77 |
| 10 m | QRSS | 129.04 | 21.12 | 120.03 | 19.92 | 115.861 | 20.13 |
| 6 m | WSPR | 109.97 | 24.75 | 103.22 | 23.14 | 100.057 | 23.85 |
| 6 m | QRSS | 109.97 | 24.75 | 103.22 | 23.14 | 100.057 | 23.85 |

The separate strong/fast drive sensitivity at 5.0 V uses the fast IBIS column and corresponding edge rates, applied to transformer sample 2 at all five 6 m frequency points with both fixture reductions. The direct peak is 26.50 mA. With 1 Ω it is 24.65 mA. The three IBIS columns describe specified corners at their original voltages. Applying their curves at a common 5 V is a sensitivity estimate and cannot establish a production limit.

At 1.515 Ω, the upper end of a 1.5 Ω ±1% resistor, sample 2 in the weak drive, floating-reference case delivered 99.965 mW at 50.294400 MHz. Even the resistor tolerance can move the result across the target. Unit-to-unit spread and real filter loss are additional uncertainties.

The stocked ADT4-6T+ (C3304892, 15 available) also exceeds 100 mW. In its ordinary full-secondary 1:4 impedance connection the sample's measured three-port model produced 29.80 mA/pin on 2200 m, 29.44 mA on 15 m and 30.83 mA on 6 m at the screened WSPR low edges. [JLC stock](https://cart.jlcpcb.com/shoppingCart/smtGood/getComponentDetail?componentCode=C3304892) · [Mini-Circuits S3P archive](https://www.minicircuits.com/pages/s-params/ADT4-6T%2B_S3P.zip)

[Individual simulation results](docs/t2-1t-kk81-stocked-points.csv) include every frequency, corner, sample and fixture case used for the main comparison. The unit number follows t2u or u. Labels containing crossfr use the floating fixture reference. Other labels use the differential secondary. Corner 1 is typical, 2 weak, 3 fast. Drift is the percentage change in fundamental power between the last two four-period blocks.
