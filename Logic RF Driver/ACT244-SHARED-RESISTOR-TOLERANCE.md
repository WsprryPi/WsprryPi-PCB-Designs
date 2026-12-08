# Shared series resistor tolerance sweep

The regulated 5 V SN74ACT244PW drives the Mini-Circuits T2-1T-KK81+ through C4 and one shared series resistor. All eight output pins join directly. Values below are simulation estimates for aligned switching and a 50 Ω load. The 24 mA criterion applies to the maximum instantaneous absolute current of any package pin. Power is the carrier fundamental delivered after the selected filter. The analysis reuses the existing detector, feed and Q=50 L-C-L-C-L filter populations. [Measured transformer model](ACT244-T2-1T-KK81-STOCKED.md) · [Mini-Circuits S4P archive](https://www.minicircuits.com/pages/s-params/T2-1T-KK81%2B_S4P.zip) · [Filter populations](../WsprryPi%20LPF-LCL/model/minimum-loss-values.csv)

The only E96 values passing the tested conditions at both tolerance limits are **1.43 Ω and 1.47 Ω**. For a prototype using 24 mA as the pin ceiling, 1.47 Ω provides more pin-current margin. Both choices have less than 0.5 mW of 6 m power margin. [Point results](docs/t2-1t-kk81-resistor-tolerance.csv)

## E96 sweep on 6 m

All 18 E96 nominal values from 1.00 through 1.50 Ω were screened at the two previously limiting drive and transformer conditions. At −1%, fast drive uses sample 2 and the differential-secondary model at 50.294600 MHz. At +1%, weak drive uses sample 2 and the floating-reference model at 50.294200 MHz. These are individual simulated rejection or screening points. The surviving values received the full check below. [Vishay preferred values](https://www.vishay.com/docs/31001/dectable.pdf)

| Nominal Ω | −1% Ω | Pin peak mA | +1% Ω | Delivered mW |
|---:|---:|---:|---:|---:|
| 1.00 | 0.9900 | 24.6650 | 1.0100 | 103.1551 |
| 1.02 | 1.0098 | 24.6319 | 1.0302 | 103.0248 |
| 1.05 | 1.0395 | 24.5824 | 1.0605 | 102.8297 |
| 1.07 | 1.0593 | 24.5496 | 1.0807 | 102.7000 |
| 1.10 | 1.0890 | 24.5005 | 1.1110 | 102.5057 |
| 1.13 | 1.1187 | 24.4518 | 1.1413 | 102.3120 |
| 1.15 | 1.1385 | 24.4194 | 1.1615 | 102.1832 |
| 1.18 | 1.1682 | 24.3710 | 1.1918 | 101.9903 |
| 1.21 | 1.1979 | 24.3229 | 1.2221 | 101.7980 |
| 1.24 | 1.2276 | 24.2750 | 1.2524 | 101.6061 |
| 1.27 | 1.2573 | 24.2275 | 1.2827 | 101.4148 |
| 1.30 | 1.2870 | 24.1802 | 1.3130 | 101.2239 |
| 1.33 | 1.3167 | 24.1331 | 1.3433 | 101.0335 |
| 1.37 | 1.3563 | 24.0708 | 1.3837 | 100.7805 |
| 1.40 | 1.3860 | 24.0242 | 1.4140 | 100.5913 |
| 1.43 | 1.4157 | 23.9780 | 1.4443 | 100.4025 |
| 1.47 | 1.4553 | 23.9166 | 1.4847 | 100.1517 |
| 1.50 | 1.4850 | 23.8709 | 1.5150 | 99.9641 |

## Tolerance limits across all bands

Each row combines two measured transformer units, two fixture reductions, weak/typical/fast drive at 5 V, and the lower edge, midpoint and upper edge of each window. The broadband transient models match the interpolated complex scattering coefficients at each carrier. On 6 m a second transient model matches all measured harmonics through 800 MHz. It uses T/4000 maximum time step, with the limiting fast case checked again at T/8000 and T/16000 and the limiting weak case at T/8000. Both the power minimum and current maximum occur on 6 m. No inter-output skew, filter tolerance, temperature sweep, core compression or PCB measurement is included. The 5 V weak and fast IBIS curves are sensitivity cases, as described in the preceding study.

| Actual resistor Ω | Minimum power mW | Maximum pin peak mA |
|---:|---:|---:|
| 1.4157 | 100.5807 | 23.9780 |
| 1.4443 | 100.4022 | 23.9336 |
| 1.4553 | 100.3341 | 23.9166 |
| 1.4847 | 100.1513 | 23.8714 |

## Worst results by mode at both resistor limits

| Band | Mode | 1.43 Ω min mW | 1.43 Ω peak mA | 1.47 Ω min mW | 1.47 Ω peak mA |
|---|---|---:|---:|---:|---:|
| 2200 m | WSPR | 141.131 | 19.6164 | 140.614 | 19.5800 |
| 630 m | WSPR | 134.863 | 18.2082 | 134.407 | 18.1779 |
| 630 m | QRSS | 135.776 | 18.3630 | 135.314 | 18.3322 |
| 160 m | WSPR | 134.832 | 17.7860 | 134.392 | 17.7576 |
| 160 m | QRSS | 134.717 | 17.7665 | 134.278 | 17.7381 |
| 80 m | WSPR | 133.602 | 17.5330 | 133.174 | 17.5054 |
| 80 m | QRSS | 133.545 | 17.5232 | 133.118 | 17.4956 |
| 60 m | WSPR | 132.476 | 17.3900 | 132.058 | 17.3622 |
| 60 m | QRSS | 132.458 | 17.3834 | 132.039 | 17.3556 |
| 40 m | WSPR | 131.224 | 17.3318 | 130.813 | 17.3023 |
| 40 m | QRSS | 131.197 | 17.3270 | 130.786 | 17.2976 |
| 30 m | WSPR | 128.999 | 17.5396 | 128.600 | 17.5052 |
| 30 m | QRSS | 128.981 | 17.5360 | 128.583 | 17.5019 |
| 22 m | WSPR | 126.575 | 18.0672 | 126.191 | 18.0288 |
| 22 m | QRSS | 126.574 | 18.0689 | 126.189 | 18.0301 |
| 20 m | WSPR | 126.237 | 18.1964 | 125.854 | 18.1566 |
| 20 m | QRSS | 126.225 | 18.1943 | 125.843 | 18.1545 |
| 17 m | WSPR | 123.330 | 18.8494 | 122.963 | 18.8070 |
| 17 m | QRSS | 123.322 | 18.8474 | 122.955 | 18.8054 |
| 15 m | WSPR | 121.224 | 19.0337 | 120.869 | 18.9912 |
| 15 m | QRSS | 121.218 | 19.0322 | 120.863 | 18.9898 |
| 12 m | WSPR | 118.534 | 19.0773 | 118.193 | 19.0432 |
| 12 m | QRSS | 118.529 | 19.0764 | 118.188 | 19.0427 |
| 10 m | WSPR | 116.320 | 20.2244 | 115.991 | 20.1786 |
| 10 m | QRSS | 116.315 | 20.2233 | 115.985 | 20.1774 |
| 6 m | WSPR | 100.403 | 23.9780 | 100.152 | 23.9166 |
| 6 m | QRSS | 100.402 | 23.9777 | 100.151 | 23.9163 |
