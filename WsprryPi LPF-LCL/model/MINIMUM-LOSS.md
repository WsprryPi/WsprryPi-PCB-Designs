# Five-element tuning for WSPR and QRSS

Study date: 2026-11-22. Extension of the [comparative circuit study](README.md), moved into the independent WsprryPi LPF-LCL project. Calculations use the local [reference workbook snapshot](reference/LPF-Values.xlsx); the original C-first filter topology and values remain unchanged by the Adafruit SMA replacement. All responses assume real 50 Ω source and load.

Place the highest-frequency transmission maximum of the five-element, 1 dB Chebyshev ladder at the center of the combined WSPR/QRSS frequency envelope for each workbook row. This removes ideal mismatch loss near the operating frequencies for a modest reduction in harmonic rejection. It retains the L–C–L–C–L circuit and three coils.

![Five-element minimum-loss tuning compared with edge tuning](minimum-loss-comparison.png)

## Tuning method

For the five-element prototype, attenuation is:

`A(f) = 10 log10[1 + (10^0.1 − 1) × T5(f/fp)^2]`

The highest positive root of `T5` is `cos(π/10) = 0.9510565163`. Set:

`f0/fp = 0.9510565163`, or `fp = 1.051462224 × f0`.

Here `f0` is the desired minimum-loss frequency, and `fp` is the 1 dB passband edge. Multiply **every L and C by 0.9510565163**, relative to an edge-tuned design using the same `f0`. The circuit remains a 1 dB-ripple Chebyshev filter, but the operating frequency is at an ideal transmission maximum. The lower positive root at `0.587785 × fp` would move the edge much farther upward and sacrifice more rejection, so the highest root is selected.

The equation follows the Chebyshev response in Michael Steer's [The Chebyshev Lowpass Approximation](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_IV%3A_Modules_%28Steer%29/02%3A_Filters/2.05%3A_The_Chebyshev_Lowpass_Approximation). Root selection, scaling, and all numerical results here are local calculations.

## Harmonic tradeoff

Both cases below are synthesized for the same operating frequency `f0`; components are ideal. This isolates the tuning change from the small frequency differences between workbook columns B/C and the previous column-D edge calculation.

| Quantity | Edge at f0 | Highest transmission maximum at f0 |
| --- | ---: | ---: |
| Filter attenuation at f0 | 1.000 dB | 0.000 dB |
| Filter attenuation at 2f0 | 45.306 dB | 42.767 dB |
| Filter attenuation at 3f0 | 64.666 dB | 62.347 dB |
| Filter attenuation at 4f0 | 77.725 dB | 75.470 dB |
| Filter attenuation at 5f0 | 87.670 dB | 85.443 dB |
| Additional second-harmonic suppression relative to carrier | 44.306 dB | 42.767 dB |
| Additional third-harmonic suppression relative to carrier | 63.666 dB | 62.347 dB |

Absolute attenuation falls **2.539 dB at 2f0** and **2.319 dB at 3f0**. Because carrier transmission improves by 1 dB, suppression relative to the carrier falls only **1.539 dB** and **1.319 dB**, respectively. An ideal square-wave source would give approximately **−71.89 dBc third harmonic** after minimum tuning, versus **−73.21 dBc** with edge tuning. Actual source harmonic levels, impedances, and nonlinearity remain independent inputs.

## WSPR and QRSS coverage

[retune_lpf.py](retune_lpf.py) parses the literal WSPR windows in workbook column B and QRSS windows in column C. Each row's target is the midpoint between the lowest and highest listed frequencies across both modes. A frequency-range entry is treated as a range, not as a single center. No QRSS frequency is invented for the blank 2200 m or 2 m entries.

The resulting study covers 15 WSPR rows and 13 QRSS rows. The largest ideal attenuation anywhere in the listed mode windows is **0.000142 dB**, in the relatively wide combined 630 m envelope. A 201-point sweep checks each mode window and its second and third harmonics. At these narrow offsets around the root, the maximum fundamental attenuation occurs at a window endpoint. Candidate E24 capacitor pairs, with exact tuned inductors and no part tolerances, give a maximum **0.000747 dB** fundamental attenuation across all listed mode windows.

These are workbook-listed frequencies, not a fresh verification of allocations, full amateur bands, or all possible QRSS frequencies. Existing labels such as `30 & 40m` are retained as workbook build identifiers. For that row, the minimum is centered on its listed **30 m** WSPR/QRSS windows; this does not also place 40 m at a transmission maximum. Sharing populated filters across separated bands still requires checking the lower band's harmonic rejection.

### Example: 20 m WSPR and QRSS

The workbook lists WSPR at **14.097000–14.097200 MHz** and QRSS at **14.096800–14.097000 MHz**. Center the minimum at **14.097000 MHz**, giving a passband edge of **14.822463 MHz**.

| Element | Target |
| --- | ---: |
| L1 = L5 | 1.146155 µH |
| L3 | 1.611108 µH |
| C2 = C4 | 234.3134 pF |

A nominal E24 pair of **160 pF + 75 pF** at each capacitor position gives 235 pF. With exact target inductances, this models **0.000734 dB** attenuation at the target and no more than **0.000747 dB** across the combined 20 m windows. These small numbers describe ideal mismatch loss, not achievable total insertion loss or a required tuning precision.

### Per-row targets

Use three separate cores of the listed type. Wind L1 and L5 alike, then wind L3 to its own count. Each pass through the center of the toroid counts as one turn. The [downloadable component table](minimum-loss-values.csv) also gives capacitor pairs, frequency windows, and modeled harmonic attenuation.

| Workbook build | Target minimum | L1 = L5 | L3 | C2 = C4 | Candidate toroid | Turns on L1 and L5 (each) | Turns on L3 | Wire (AWG) |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 2200 m | 137.500 kHz | 117.51 µH | 165.18 µH | 24.023 nF | T37-3 | 99 | 117 | 34 |
| 630 m | 475.900 kHz | 33.951 µH | 47.724 µH | 6.9408 nF | T37-2 | 92 | 109 | 30 |
| 160 m | 1.838000 MHz | 8.7907 µH | 12.357 µH | 1.7971 nF | T37-2 | 47 | 56 | 30 |
| 80 m | 3.570000 MHz | 4.5259 µH | 6.3618 µH | 925.24 pF | T37-2 | 34 | 40 | 28 |
| 60/80 m | 5.288650 MHz | 3.0551 µH | 4.2944 µH | 624.57 pF | T37-2 | 28 | 33 | 28 |
| 40 m | 7.040000 MHz | 2.2951 µH | 3.2261 µH | 469.19 pF | T37-6 | 28 | 33 | 28 |
| 30/40 m | 10.140100 MHz | 1.5934 µH | 2.2398 µH | 325.75 pF | T37-6 | 23 | 27 | 28 |
| 22 m | 13.555475 MHz | 1.1919 µH | 1.6755 µH | 243.67 pF | T37-6 | 20 | 24 | 28 |
| 20/22 m | 14.097000 MHz | 1.1462 µH | 1.6111 µH | 234.31 pF | T37-6 | 20 | 23 | 28 |
| 17 m | 18.106000 MHz | 892.38 nH | 1.2544 µH | 182.43 pF | T37-6 | 17 | 20 | 28 |
| 15/17 m | 21.096000 MHz | 765.90 nH | 1.0766 µH | 156.58 pF | T37-6 | 16 | 19 | 28 |
| 12 m | 24.926000 MHz | 648.21 nH | 911.17 nH | 132.52 pF | T37-6 | 15 | 17 | 28 |
| 10/12 m | 28.125950 MHz | 574.46 nH | 807.50 nH | 117.44 pF | T37-2 | 12 | 14 | 28 |
| 6 m | 50.294400 MHz | 321.26 nH | 451.58 nH | 65.676 pF | T37-17 | 15 | 17 | 28 |
| 2 m | 144.490000 MHz | 111.82 nH | 157.19 nH | 22.861 pF | T25-17 | 10 | 11 | 28 |

Wire gauges refer to enameled copper magnet wire. The core and wire selections for 630 m through 2 m come from the “Hand-Wound Inductors” sheet in the [original filter workbook](reference/LPF-Values.xlsx). The 2200 m row uses the winding described below. Starting counts are the nearest whole turn to `√(L/A_L)`, with L in nH. The nominal inductance factors in nH/turn² are 4.0 for T37-2, 12.0 for T37-3, 3.0 for T37-6, 1.5 for T37-17, and 1.2 for T25-17. [T37-2](https://datasheets.micrometals.com/T37-2-DataSheet.pdf) · [T37-3](https://datasheets.micrometals.com/T37-3-DataSheet.pdf) · [T37-6](https://datasheets.micrometals.com/T37-6-DataSheet.pdf) · [T37-17](https://datasheets.micrometals.com/T37-17-DataSheet.pdf) · [T25-17](https://datasheets.micrometals.com/T25-17-DataSheet.pdf)

Measure each winding with its final lead length and adjust to the listed inductance. The modeled attenuation assumes those target inductances. On 80 m, for example, 34 and 40 turns give nominal values of 4.624 and 6.400 µH before adjustment. At 6 m and 2 m, verify the assembled response at the carrier and harmonics because lead inductance and winding self-capacitance become significant.

The 630 m windings still need a fit check. At 92 and 109 turns of AWG 30, both exceed the T37-2 single-layer count of 42 and approach its full-winding figure of 117. [T37-2 winding data](https://datasheets.micrometals.com/T37-2-DataSheet.pdf)

### 2200 m winding fit

Use three **Micrometals T37-3** cores and **AWG 34 single-build enameled copper wire** for the prototype. The nominal 99-turn end coils give 117.612 µH each, and the 117-turn center coil gives 164.268 µH. The targets at 137.5 kHz are 117.51 and 165.18 µH. Micrometals specifies the inductance factor at 10 kHz with ±10% tolerance. At its lower limit, the center coil may need about 124 turns. The original T37-2 would need 203 turns at nominal on that same coil, exceeding its published full-winding count of 181 for AWG 32. [T37-3 datasheet](https://datasheets.micrometals.com/T37-3-DataSheet.pdf) · [T37-2 winding data](https://datasheets.micrometals.com/T37-2-DataSheet.pdf)

- **Space in the hole.** The coated T37-3 has a minimum 4.83 mm bore. Elektrisola lists a maximum finished diameter of 0.183 mm for single-build AWG 34. Allowing 300° of winding arc and reserving 60° for the leads, the first two layers have room for approximately 66 and 61 close-wound turns. The estimate divides each layer’s wire-center arc length by the finished wire diameter, using diameters of 4.83 − 0.183 mm and 4.83 − 3 × 0.183 mm. That gives 127 turns, with only three to spare at the low inductance-factor limit. Gaps and crossovers consume some of that margin. [Core dimensions](https://datasheets.micrometals.com/T37-3-DataSheet.pdf) · [Wire dimensions](https://www.elektrisola.com/Attachments/TechnicalDataBySize/ELEKTRISOLA_EnCuWire_NEMAmetric_Datasheet_eng.pdf)
- **Space on the board.** Two wire layers add 0.732 mm across each overall dimension. Using the maximum coated core dimensions, the wound body is approximately **10.64 mm diameter × 4.49 mm thick**, inside the **11.92 × 5.02 mm** upright footprint courtyard. The capacitor rows are on the 0.25 mm placement grid. Clearances for the two LF windings are below. [Inductor footprint](../libraries/footprints/WsprryPi%20LPF-LCL.pretty/L_Axial_Horiz_Torroid_Vert_12mm_D5mm_P10.2mm.kicad_mod) · [Board layout](../WsprryPi%20LPF-LCL.kicad_pcb)
- **RF check.** Measure L and Q of the finished coils at 137.5 kHz, then check assembled insertion loss, harmonic rejection, and temperature at the intended output power. The fine wire and multilayer winding add resistance and self-capacitance. The published ideal filter response excludes these effects. Physical fit and power handling remain unverified.

### Capacitor clearance at L3

On the saved PCB, L3 is centered at Y = 99.00 mm. CA2/CB2 are at Y = 94.25 mm and CA4/CB4 are at Y = 104.00 mm, giving center-to-row distances of **4.75 mm** and **5.00 mm**. At these X positions, the upper and lower board edges are Y = 92.686447 mm and 105.556447 mm. The distances come from the board. The gaps below are assembly estimates for upright, centered bodies and exclude lead bends, tilt, and mounting tolerances. [Board layout](../WsprryPi%20LPF-LCL.kicad_pcb)

| L3 winding | Estimated winding thickness | Gap to 1.6 mm capacitor, upper / lower | Gap to 3.5 mm capacitor, upper / lower |
| --- | ---: | ---: | ---: |
| 2200 m, T37-3, 117 turns AWG 34, two layers | 4.492 mm | 1.70 / 1.95 mm | 0.75 / 1.00 mm |
| 630 m, T37-2, 109 turns AWG 30, three layers at the capacitor | 5.464 mm | 1.22 / 1.47 mm | 0.27 / 0.52 mm |
| 630 m, same winding with a fourth layer locally | 6.032 mm | 0.93 / 1.18 mm | **0.02 mm overlap** / 0.23 mm |

For each side, subtract half the winding thickness and half the capacitor thickness from the center-to-row distance. For 630 m, 0.284 mm maximum single-build wire on a 3.76 mm maximum coated core gives the two thickness estimates. Using the same 300° close-winding assumption as above, the first three layers accommodate approximately 41, 36, and 31 turns. The 109th turn or a lead crossover can enlarge the winding locally. Check where it falls relative to the upper capacitor. [T37-2 dimensions](https://datasheets.micrometals.com/T37-2-DataSheet.pdf) · [AWG 30 wire dimensions](https://www.elektrisola.com/Attachments/TechnicalDataBySize/ELEKTRISOLA_EnCuWire_NEMAmetric_Datasheet_eng.pdf)

A centered **1.6 mm** capacitor leaves **0.76 mm** to either board edge. A centered **3.5 mm** body overhangs by about **0.19 mm** on each row. Check the installed capacitor thickness and available carrier clearance when selecting parts.

### End winding clearance

L1 and L5 sit at X = 126.50 and 147.00 mm, respectively, each 10.25 mm along X from L3. With the end coils perpendicular to L3, the estimated gap on either side is the 10.25 mm spacing less half the end winding’s thickness and half the center winding’s diameter.

| Winding case | End winding thickness | L3 diameter | Gap from either end winding to L3 |
| --- | ---: | ---: | ---: |
| 2200 m, two layers on all coils | 4.492 mm | 10.642 mm | 2.68 mm |
| 630 m, three layers on all coils | 5.464 mm | 11.614 mm | 1.71 mm |
| 630 m, fourth layer at the outer diameter of L3 | 5.464 mm | 12.182 mm | 1.43 mm |

Each calculated gap exceeds the corresponding L3 clearance to either 1.6 mm capacitor body in the table above. For the 630 m end windings, the nearest header pad edges are 2.45 mm from the estimated L1 body and 2.91 mm from L5. The nearer long board edge remains about 0.50 mm from either 11.614 mm diameter end winding. These estimates assume centered coils and exclude lead bends and solder fillets. [Board layout](../WsprryPi%20LPF-LCL.kicad_pcb)

## Real component loss and tuning sensitivity

With the existing illustrative model `Rcoil = ωL/Q`, ideal capacitors, and fixed target values:

| Coil assumption | Edge-tuned attenuation at f0 | Minimum-tuned attenuation at f0 |
| --- | ---: | ---: |
| Ideal | 1.000 dB | 0.000 dB |
| Q = 100 | 1.547 dB | 0.457 dB |
| Q = 50 | 2.072 dB | 0.904 dB |

The tuning aligns the **ideal mismatch-loss minimum**. Finite loss shifts the actual transmission maximum somewhat; these values are not an optimization for a measured winding. The normalized results apply to all scaled builds only under the artificial assumption of identical coil Q at every band's operating frequency. They are not component-Q predictions.

A coherent error in all L and C values also shifts the minimum. At f0, common scaling of all components by −1% or +1% gives ideal attenuation **0.024 or 0.029 dB**; −5% or +5% gives **0.387 or 0.939 dB**. Independent component tolerances can also change shape and matching, and are not bounded by this common-scaling illustration. Winding/lead parasitics, capacitor ESR/ESL, coupling, and layout remain outside this model.

This tuning is a useful starting point for separate per-band WSPR/QRSS populations. The next hardware step is to tune and measure the actual assembled filter with 50 Ω ports, then verify the response on its intended amplifier.

## Reproduction and checks

```sh
python3 '/path/to/WsprryPi LPF-LCL/model/retune_lpf.py'
python3 '/path/to/WsprryPi LPF-LCL/model/plot_lpf.py' --minimum-loss
```

Outputs: [minimum-loss-results.json](minimum-loss-results.json), the CSV linked above, and the displayed PNG. The JSON includes the workbook SHA-256, parsed frequency text, both mode windows, exact and rounded responses, finite-Q cases, and common-scaling sensitivity.

Checks: all 15 target points have ideal attenuation within **1.93 × 10⁻¹⁵ dB** of zero and input impedance within **1.93 × 10⁻¹³ Ω** of 50 Ω. Both neighboring frequencies at ±0.1% have higher ideal attenuation. Fundamental-through-fifth-harmonic responses match the independent analytic Chebyshev formula within **2.14 × 10⁻¹⁴ dB**. Frequency parser checks cover centered and explicit-range forms. The original model's reconciliation checks were rerun. The new figure was visually inspected, local Markdown links were checked, and `git diff --check` passed.

These numerical checks are separate from the independent LPF-LCL design's [ERC/DRC and layout validation](../VALIDATION.md). Physical fit and RF results remain unverified.
