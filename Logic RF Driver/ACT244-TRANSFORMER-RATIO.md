# Tied ACT244 outputs and fixed transformer ratio

Primary is the driver side and secondary is the filter side throughout. The modeled power threshold is near 1:1.348 turns, and 1:1.35 is the rounded design target. It gives at least 100 mW in all 90 band, drive-strength and timing combinations. A 5:7 ratio gives more loss allowance using a simple integer turns ratio. Actual turns counts and magnetic construction remain open.

## Conditions

One SN74ACT244PW uses eight directly joined package outputs with no ballast, 5.000 V at the chip and the existing detector and DC-blocking C4. The transformer sits on the carrier before the 50 mm feed. Every band uses the existing minimum-loss L-C-L-C-L population, coil Q of 50 and a 50 Ω termination. The bypass replaces the transformer with a wire and omits the extra 0.5 dB loss network. All transformer candidates have an ideal turns ratio and a matched 0.5 dB loss allowance. The feed and filter losses are still included in both configurations. There is no physical core or winding model.

The objective is the smallest step-up that meets a 100 mW minimum at all 15 carrier frequencies. The two drive conditions are typical and a weak-at-5 V sensitivity using TI’s 4.5 V weak curves at the regulated rail. Production corners are unqualified. The delays of 0, 0.25 and 0.5 ns apply to one channel relative to the other seven. No same-package skew measurement is available. [ACT244 and filter model](ACT244-CARRIER-STUDY.md) · [TI model](https://www.ti.com/lit/zip/scam015)

## Ratio comparison

The initial all-band sweep uses aligned typical drive and weak drive with 0.5 ns delay. The four full sweeps include all six drive and timing combinations on every band. Power is the carrier fundamental at the 50 Ω load. Impedance is the nominal reflected carrier load for a lossless transformation.

| Primary to secondary turns | Nominal reflected Ω | Power range mW | Sweep |
|---|---:|---:|---|
| Bypass | 50.00 | 64.7–78.0 | Full |
| 4:5 | 32.00 | 87.5–106.8 | Initial |
| 3:4 | 28.12 | 98.2–120.6 | Initial |
| 1:1.348 | 27.52 | 100.1–123.1 | Full |
| 1:1.35 | 27.43 | 100.4–123.5 | Full |
| 5:7 | 25.51 | 107.0–132.1 | Full |
| 2:3 | 22.22 | 120.6–150.2 | Initial |
| 4:7 | 16.33 | 155.8–198.5 | Initial |
| 1:2 | 12.50 | 191.8–250.3 | Initial |

## Band results and pin current

Ranges include all six cases per band. RMS and peak current are the highest of the eight individual pin measurements. Aligned columns give the maximum across typical and weak models. The delayed columns give the maximum across both strengths for the indicated skew.

| Band | MHz | Bypass mW | 1:1.35 mW | 5:7 mW | 1:1.35 aligned RMS / peak mA | 0.25 ns RMS / peak mA | 0.5 ns RMS / peak mA |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2200 m | 0.137500 | 75.9–78.0 | 117.6–123.5 | 125.4–132.1 | 10.5 / 19.1 | 10.6 / 99.2 | 10.8 / 208.9 |
| 630 m | 0.475900 | 75.5–77.7 | 116.9–122.8 | 124.7–131.4 | 10.7 / 18.2 | 10.9 / 100.1 | 11.6 / 210.1 |
| 160 m | 1.838000 | 75.3–77.5 | 116.6–122.5 | 124.3–131.1 | 10.7 / 17.9 | 11.6 / 100.5 | 14.0 / 210.5 |
| 80 m | 3.570000 | 75.2–77.4 | 116.5–122.4 | 124.2–131.0 | 10.8 / 17.8 | 12.4 / 100.6 | 16.5 / 210.5 |
| 60 m | 5.288650 | 75.1–77.4 | 116.4–122.3 | 124.1–130.8 | 10.8 / 17.8 | 13.2 / 100.6 | 18.6 / 210.6 |
| 40 m | 7.040000 | 75.1–77.3 | 116.2–122.1 | 124.0–130.7 | 10.9 / 17.8 | 13.9 / 100.6 | 20.6 / 210.6 |
| 30 m | 10.140100 | 74.9–77.1 | 116.0–121.9 | 123.7–130.5 | 11.0 / 17.7 | 15.1 / 100.6 | 23.7 / 210.6 |
| 22 m | 13.555475 | 74.7–77.0 | 115.8–121.7 | 123.5–130.2 | 11.1 / 17.7 | 16.3 / 100.7 | 26.7 / 210.6 |
| 20 m | 14.097000 | 74.7–77.0 | 115.7–121.6 | 123.4–130.2 | 11.1 / 17.7 | 16.5 / 100.7 | 27.1 / 210.6 |
| 17 m | 18.106000 | 74.5–76.8 | 115.4–121.4 | 123.1–129.9 | 11.2 / 17.7 | 17.8 / 100.7 | 30.2 / 210.6 |
| 15 m | 21.096000 | 74.4–76.6 | 115.2–121.2 | 122.8–129.6 | 11.3 / 17.6 | 18.7 / 100.7 | 32.3 / 210.6 |
| 12 m | 24.926000 | 74.2–76.5 | 114.9–120.9 | 122.5–129.4 | 11.4 / 17.6 | 19.9 / 100.8 | 34.8 / 210.6 |
| 10 m | 28.125950 | 74.0–76.3 | 114.6–120.7 | 122.2–129.1 | 11.5 / 17.5 | 20.7 / 100.8 | 36.7 / 210.5 |
| 6 m | 50.294400 | 72.7–75.4 | 112.7–119.2 | 120.2–127.6 | 11.9 / 19.4 | 26.0 / 102.2 | 48.2 / 212.0 |
| 2 m | 144.490000 | 64.7–70.6 | 100.4–112.0 | 107.0–119.8 | 12.1 / 22.6 | 41.1 / 104.1 | 79.8 / 214.4 |

## Ratio, timing and current at 2 m

| Ratio | Drive | Delay ns | Filtered mW | Pin RMS mA | Pin peak mA |
|---|---|---:|---:|---:|---:|
| Bypass | typical | 0 | 70.65 | 7.36 | 14.55 |
| Bypass | weak | 0 | 65.26 | 6.36 | 10.19 |
| Bypass | typical | 0.25 | 70.46 | 41.59 | 108.14 |
| Bypass | weak | 0.25 | 65.10 | 18.78 | 35.12 |
| Bypass | typical | 0.5 | 70.04 | 80.39 | 218.56 |
| Bypass | weak | 0.5 | 64.67 | 36.27 | 77.11 |
| 1:1.35 | typical | 0 | 112.04 | 12.13 | 22.60 |
| 1:1.35 | weak | 0 | 101.35 | 10.32 | 16.95 |
| 1:1.35 | typical | 0.25 | 111.74 | 41.14 | 104.09 |
| 1:1.35 | weak | 0.25 | 101.09 | 20.19 | 35.27 |
| 1:1.35 | typical | 0.5 | 111.04 | 79.79 | 214.41 |
| 1:1.35 | weak | 0.5 | 100.39 | 36.88 | 76.09 |
| 5:7 | typical | 0 | 119.85 | 12.95 | 24.11 |
| 5:7 | weak | 0 | 108.04 | 10.96 | 18.03 |
| 5:7 | typical | 0.25 | 119.52 | 41.13 | 103.33 |
| 5:7 | weak | 0.25 | 107.77 | 20.48 | 35.67 |
| 5:7 | typical | 0.5 | 118.77 | 79.72 | 213.74 |
| 5:7 | weak | 0.5 | 107.01 | 37.02 | 75.96 |

Changing the transformer primarily changes the RF load. During a timing mismatch a late output also has a current path through the seven directly connected outputs. Changing the external load provides little control of that current. Its simulated magnitude is highly dependent on the edge, package and timing assumptions. The model omits supply and ground bounce and does not predict the actual timing distribution or thermal margin. Section 5.3 of the TI datasheet gives ±24 mA recommended output current. Its DC reference does not specify a repetitive pulse rating. The separate first-order 2 m internal switching-current estimate stays about 260 mA for eight switching channels; TI lists a 200 mA absolute maximum continuous VCC or GND current. That estimate extrapolates a 1 MHz typical operating characteristic. [TI datasheet](https://www.ti.com/lit/ds/symlink/sn74act244.pdf)

## Loss sensitivity at 2 m

Weak drive with a 0.5 ns delay, using the finer timestep. The loss term represents an assumed matched attenuator on the secondary. It does not capture a physical transformer’s magnetizing current or parasitics.

| Added loss dB | 1:1.35 mW | 5:7 mW |
|---:|---:|---:|
| 0 | 111.75 | 119.13 |
| 0.25 | 105.93 | 112.91 |
| 0.5 | 100.38 | 107.00 |
| 0.75 | 95.11 | 101.38 |
| 1 | 90.09 | 96.04 |

## Numerical checks

Ngspice 45.2 ran 42 cycles per case. Every run completed with less than 0.1% change in fundamental power between its two last four-cycle windows. Repeating representative runs at 2200 instead of 1100 maximum timesteps per period changed load power by at most 0.010%, pin RMS current by 0.024% and pin peak current by 0.181%. At 2 m the finer-step weak, 0.5 ns run gave 99.989 mW at 1:1.347 and 100.120 mW at 1:1.348. That numerical boundary is much finer than the electrical model’s predictive accuracy.

The local runner is generated/act244-carrier/ratio_sweep.py. Waveform measurements, ngspice decks and logs are under generated/act244-carrier/ratio-sweep. The consolidated fixed-ratio-results.csv contains the 360 full-sweep cases.

The [U.S. amateur allocation sweep](ACT244-US-BAND-SWEEP.md) tests the selected 5:7 ratio at band edges and interior frequencies with the same fixed per-band filter populations.

The [WSPR and QRSS window study](ACT244-MODE-WINDOWS.md) gives the lowest filtered power and highest individual pin current at the workbook frequencies with the fixed 5:7 carrier.
