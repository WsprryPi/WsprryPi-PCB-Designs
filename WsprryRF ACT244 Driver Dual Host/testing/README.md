# Dual Host testing

`results/erc.rpt` and `results/drc.rpt` record the KiCad checks on the consolidated project.

## Full sweep at `a0d5520`

The [full sweep CSV](results/full-sweep-a0d5520.csv) records filtered fundamental power into 50 Ω and peak absolute current for each of the eight ACT244 output pins. All 1,056 Pi 5 2 mA cases passed. Minimum power was 105.890 mW at 50.2943 MHz on 6 m. Maximum pin current was 23.657 mA on pin 18 at 137.5 kHz on 2200 m.

The case IDs match the archived sweep for comparison. This run used the copper geometry at `a0d5520`, 33 Ω outputs, and C32 and C33 removed. The simulated PCB SHA-256 was `21ddb64d89053f55ac6769347b305c7301749c40a6c598467b18ca60b4db707f`.

## Archived sweep

The [original RF results](results/cases.csv), [board checksum](results/board.sha256), and 1,056 archived ngspice decks describe the earlier board at commit `ca5c04e`. The case identifier in each results row names its archived deck. Two cases used smaller transient timesteps, recorded in `timestep-factors.json`.

To replay a case, use Python 3, NumPy 2 or newer, and a shared ngspice library. The script can use KiCad’s bundled library on macOS. Set `NGSPICE_LIBRARY` to select another installation. From the project directory, run the following command with the desired case ID. It prints simulated and recorded filtered power and all eight peak output currents.

```sh
python3 testing/replay.py 581da6a804bcc034c22b
```

## Host drive comparison

The comparison used four GPIO drive profiles. `Pi2` and `Pi12` denote Pi 5 at 2 and 12 mA. `Pico2` and `Pico12` denote Pico 2 W at the same settings. Each host drove the modeled clock trace from its own header, with a 3.3 V clock, 2 ns source ramps, and a 1.4 V ACT244 switching threshold. The source and sink resistances approximate typical GPIO behavior from the RP1 specifications and RP2350 output curves. [Pi 5 GPIO specifications](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#voltage-specifications) · [RP2350 datasheet, Figure 154](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf#page=1341)

### RF cases

The 1,056-case Pi 5 sweep at 2 mA supplied the baseline. For each band below, the comparison selected the archive cases with the lowest filtered fundamental power into 50 Ω and the highest peak current on any of the eight ACT244 output pins. The 10 m check also included the next two highest-current archive IDs. Case IDs identify simulation decks, including timestep variants of the same circuit.

| Band | Lowest-power case | Highest-current case | Additional current checks |
| --- | --- | --- | --- |
| 6 m | `a012dfa279b79b9189d4` at 50.2942 MHz | `29c90f514dffa53aa8dd` at 50.2944 MHz | — |
| 10 m | `7afc9007507eb161519b` at 28.1257 MHz | `afb65125d38815d71f56` at 28.1257 MHz | `99ee65a1e5b906b37805` and `225ed5b4c8a68fbdd2a6`, both at 28.1257 MHz |
| 12 m | `0fb386852d8eb546bcd6` at 24.9258 MHz | `d95162f89123a69ae6b1` at 24.9260 MHz | — |

The RF CSV contains 38 rows for eight case IDs. The `run` column distinguishes eight `archive` baseline rows, 18 `original` runs of the six band-limiting cases at the three additional drive profiles, and 12 `refined` runs of the three 10 m current cases at all four profiles. The `step_factor` is relative to the corresponding deck’s transient timestep. On Pico 2 W at 12 mA, halving the timestep for the limiting 10 m case changed the peak on pin 3 from 23.990 to 23.980 mA. [Per-case RF power and pin currents](results/dual-host-drive-comparison.csv)

### Average change from 2 to 12 mA

For each host and band, take the highest recorded pin current and the lowest recorded power across its checked cases and runs at each drive setting. For each quantity, calculate `100 × (value at 12 mA / value at 2 mA − 1)` using the unrounded values. Each band receives equal weight in the per-host average, and each host receives equal weight in the overall average.

| Host | Peak ACT244 pin current | Minimum filtered output power |
| --- | ---: | ---: |
| Pi 5 | +0.205% | −0.014% |
| Pico 2 W | +0.154% | −0.012% |
| Both hosts | +0.180% | −0.013% |

### Clock coverage

The clock check covered all 16 archived frequencies on these bands (five on 6 m, six on 10 m, and five on 12 m) at all four host settings. Each of the eight modeled ACT244 inputs crossed the switching threshold once in each direction per steady-state cycle. The 64 clock rows report the minimum and maximum duty cycle across the inputs and the pin-to-pin skew on each edge. [Clock duty cycle and skew](results/dual-host-drive-clock-check.csv)
