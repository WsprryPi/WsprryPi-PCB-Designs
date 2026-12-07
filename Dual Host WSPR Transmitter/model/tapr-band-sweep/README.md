# Dual Host transmitter band simulations

The TAPR VW/UW WSPR sheet v1.8 (April 18, 2026), page 2, specifies seven populations covering nine WSPR bands. Its L1 is the drain choke (board L4). Its L3/L4/L5 are the three series filter coils (board L1/L2/L3). Its C4/C7 and C5/C6 are the outer and inner capacitor pairs (board C1/C4 and C2/C3). The transmit settings are the DC drop across R15 (1 Ω) while keyed. TAPR identifies 30 mA as the normal setting and 60 mA as the upper limit.

The supplied [TAPR reference sheet, v1.8](../../references/TAPR-VW-UW-WSPR-v1.8.pdf) is archived as received. TAPR is the source. The sheet states no separate redistribution license.

## Carrier power and harmonic peaks

H2 was the strongest harmonic in every simulation. The carrier column gives fundamental power delivered to 50 Ω at J13. H2 and H3 are in dBc relative to that run’s carrier. The full spectrum includes absolute power and frequencies through H10.

| Band | Carrier MHz | 30 mA carrier (mW) | H2 (dBc) | H3 (dBc) | 60 mA carrier (mW) | H2 (dBc) | H3 (dBc) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 160 m | 1.8381 | 47 | -64.3 | -90.3 | 168 | -60.9 | -87.4 |
| 80 m | 3.5701 | 40 | -59.2 | -90.4 | 147 | -59.8 | -88.7 |
| 40 m | 7.0401 | 45 | -65.7 | -99.5 | 140 | -68.8 | -96.6 |
| 30 m | 10.1402 | 47 | -65.1 | -99.4 | 121 | -72.4 | -97.4 |
| 20 m | 14.0971 | 52 | -68.3 | -95.1 | 90 | -64.4 | -95.1 |
| 17 m | 18.1061 | 44 | -48.2 | -89.1 | 88 | -56.0 | -87.2 |
| 15 m | 21.0961 | 42 | -70.4 | -98.7 | 62 | -64.0 | -95.2 |
| 12 m | 24.9261 | 37 | -69.2 | -98.3 | 52 | -62.1 | -93.5 |
| 10 m | 28.1261 | 27 | -78.5 | -106.3 | 37 | -72.4 | -101.5 |

On 12 m and 10 m, reaching exactly 60 mA in the model required slightly more bias than the stock trimmer could supply. At maximum nominal trim, 12 m reached 59.6 mA and 51.6 mW, and 10 m reached 59.3 mA and 37.2 mW. Actual trim range depends on the fitted transistor.

## Bench priorities

- **Check the 17 m second harmonic at 36.2122 MHz.** Its simulated level was −31.7 dBm (−48.2 dBc) at 30 mA, the strongest harmonic across all 18 runs. The shared 15/17 m filter provides 33.8 dB of attenuation at the 17 m second harmonic and 45.8 dB at the 15 m second harmonic.
- **Compare RF gain with drain input power and temperature.** Doubling drain current bought 5.5 dB of carrier power on 160 m and 1.5 dB on 10 m. At 60 mA, each draws 300 mW from the 5 V drain supply. The modeled carrier efficiencies were 56% and 12%, respectively. Capture the gate waveform with each host and measure Q11 temperature over a full WSPR frame to assess upper-band operation.
- **Measure the assembled filters with a VNA.** Across the 128 tolerance corners, the weakest 17 m H2 attenuation was 27.0 dB, compared with 33.8 dB nominal. On 20 m the greatest carrier insertion loss was 3.10 dB, compared with 1.29 dB nominal.
- **Check peak drain voltage on 160 m.** The highest simulated peak was 10.8 V at 60 mA from a 5 V rail. Capture the drain waveform and measure J13 power into a 50 Ω dummy load at the same operating point.

## Model and interpretation

The transient model follows the RF path in board source revision `cae490d`, with a 5 V drain rail, 3.3 V 50% duty GPIO source, assumed 25 Ω host output resistance, 2 ns rise/fall, 100 nF input and output coupling, 47 Ω gate stopper, 100 nF choke supply bypass, and 50 Ω termination at J13. A DC source with approximate 24 kΩ bias-feed resistance represents the trimmer and R12. The run adjusts DC bias until average choke current matches the requested sense current. The bias voltage in the CSV denotes the equivalent trimmer wiper voltage. A value above 2.857 V requires more than the nominal stock divider can supply.

Q11 uses a published BS170 VDMOS model as a surrogate for the fitted onsemi MMBF170LT1G. Its internal gate resistance and capacitances strongly influence the upper-HF estimates. The choke has an assumed 0.5 Ω winding resistance. Each filter coil has a constant series resistance chosen for Q = 45 at the carrier. All capacitors are ideal. The model omits self-resonance, board and connector coupling, detector loading, thermal feedback, and differences between Pi and Pico GPIO drivers. Very low harmonic levels describe the modeled conducted path. Parasitic feedthrough can dominate on hardware. [BS170 model parameters](https://ltwiki.org/index.php?title=BS170)

[Transmitter spectrum](spectrum.csv) gives the carrier and H2–H10 in MHz, mW, dBm, and dBc for every run, plus drain voltage extrema and carrier efficiency relative to DC drain-branch input. The source frequencies are WsprryPi WSPR RF centers. The model samples the final 16 complete periods of a 96-period ngspice transient, then transfers each discrete drain-voltage harmonic through C13 and the loaded linear filter. This avoids the numerical floor of a direct FFT at the output in the deep stopband. Every case also checks the fundamental against the direct J13 waveform (0.03 dB limit). Doubling run length and samples per cycle changes H1–H3 by less than 0.02 dB across the 18 cases. This is a numerical consistency check. Absolute accuracy depends on the physical component and GPIO models.

[Filter response](filter-response.csv) gives matched 50 Ω insertion loss at the carrier, H2, and H3, input return loss at the carrier, and the upper 3 dB crossing relative to a through connection. The tolerance columns give extrema among the 128 endpoint combinations of three independent ±10% inductors and four independent ±5% capacitors with fixed carrier Q. These are assumed tolerances. The corner results are for the filter alone. A transmitter dBc result also depends on the harmonic content arriving from Q11.

## Reproduction

Use Python 3 with NumPy and shared ngspice (45.2 used here). Set `NGSPICE_LIB` to the shared library path if system discovery cannot locate it. Run `python3 simulate.py` and `python3 filter_response.py` from this directory. Both CSV files are regenerated beside the scripts.
