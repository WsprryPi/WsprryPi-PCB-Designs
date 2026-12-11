# Shopping list for nine LPF-LCL boards

Order **34 radial C0G (NP0) capacitors and 27 powdered-iron toroids** for one revision 0.1.0 board per band row below. Each paired-band row uses one PCB. Quantities cover the installed parts with no spares.

## Capacitors to order

The DigiKey part numbers identify the selected radial parts for the board’s 2.50 mm capacitor footprints. Select cut tape where indicated.

| Capacitance | Order qty | DigiKey part number |
|---|---:|---|
| 4.7 pF | 2 | C315C479D5G5TA-ND |
| 33 pF | 6 | 399-C315C330J2G5TA7303CT-ND |
| 56 pF | 2 | 399-14032-ND |
| 75 pF | 4 | 399-13529-ND |
| 82 pF | 4 | 399-C315C820G1G5TA-ND |
| 150 pF | 2 | 399-4153-ND |
| 160 pF | 2 | 399-13557-ND |
| 270 pF | 2 | 478-5211-ND |
| 620 pF | 2 | 399-C326C621JAG5TA-ND |
| 1.8 nF (1,800 pF) | 4 | 399-14033-ND |
| 6.8 nF (6,800 pF) | 2 | 399-C315C682J1G5TA-ND |
| 22 nF (22,000 pF) | 2 | 399-C320C223J1G5TA-ND |
| **Total** | **34** | |

**On the 2200 m board, dry-fit the 22 nF and 1.8 nF capacitors together at each shunt before soldering.** With their bodies centered, two maximum-length parts can interfere by 0.08 mm. If they touch, seat one slightly higher and check that both clear the center toroid (L3). The slight board-edge overhang of up to about 0.03 mm is acceptable for this build. RF performance with these selections remains unverified. [22 nF dimensions](https://www.digikey.com/en/products/detail/kemet/C320C223J1G5TA/6654534) · [1.8 nF dimensions](https://www.digikey.com/en/products/detail/kemet/C320C182J1G5TA/6562444) · [Winding and clearance calculations](model/MINIMUM-LOSS.md)

## Toroids and magnet wire to order

CWS Bytemark lists all four T37 mixes together. Search the page for T37-17 to reach the four ordering rows. [CWS Bytemark RF iron-powder cores](https://www.cwsbytemark.com/index.php?cPath=206_215&main_page=index)

| Powdered-iron core | Order qty | CWS Bytemark datasheet |
|---|---:|---|
| T37-2 | 12 | [T37-2 PDF](https://www.cwsbytemark.com/images/T37-2RF.pdf) |
| T37-3 | 3 | [T37-3 PDF](https://www.cwsbytemark.com/images/T37-3RF.pdf) |
| T37-6 | 9 | [T37-6 PDF](https://www.cwsbytemark.com/images/T37-6RF.pdf) |
| T37-17 | 3 | [T37-17 PDF](https://www.cwsbytemark.com/images/T37-17RF.pdf) |
| **Total** | **27** | |

| Enameled copper magnet wire | Coils | Starting turns, total | Suggested purchase length |
|---|---:|---:|---:|
| 28 AWG | 18 | 361 | 10 m |
| 30 AWG, single-build | 6 | 443 | 12 m |
| 34 AWG, single-build | 3 | 315 | 8 m |

Wire lengths are purchase estimates allowing 20 mm per turn and 100 mm per coil for leads and handling, rounded up. For nine fully populated boards, also allow nine PCBs, eighteen 1×4 male headers (2.54 mm pitch), and eighteen Adafruit 1865 edge-launch SMA connectors. [Board connector details](README.md#preserved-mechanical-interface)

## Population by board

Fit the listed capacitor pair at **each** shunt, CA2/CB2 and CA4/CB4. On 160 m, fit one 1.8 nF capacitor at CA2 and one at CA4, leaving both CB positions open. Wind three separate cores per board. Each pass through the center counts as one turn.

| Band | Capacitors at each shunt | Nominal sum (pF) | Core | Wire (AWG) | Starting turns L1 / L3 / L5 |
|---|---|---:|---|---:|---|
| 2200 m | 22 nF + 1.8 nF | 23,800 | T37-3 | 34 | 99 / 117 / 99 |
| 630 m | 6.8 nF + 150 pF | 6,950 | T37-2 | 30 | 92 / 109 / 92 |
| 160 m | 1.8 nF | 1,800 | T37-2 | 30 | 47 / 56 / 47 |
| 60 & 80 m | 620 pF + 4.7 pF | 624.7 | T37-2 | 28 | 28 / 33 / 28 |
| 30 & 40 m | 270 pF + 56 pF | 326 | T37-6 | 28 | 23 / 27 / 23 |
| 20 & 22 m | 160 pF + 75 pF | 235 | T37-6 | 28 | 20 / 23 / 20 |
| 15 & 17 m | 82 pF + 75 pF | 157 | T37-6 | 28 | 16 / 19 / 16 |
| 10 & 12 m | 82 pF + 33 pF | 115 | T37-2 | 28 | 12 / 14 / 12 |
| 6 m | 33 pF + 33 pF | 66 | T37-17 | 28 | 15 / 17 / 15 |

The 2200 m shunt is 0.93% below the 24,023 pF design target, and the 10 & 12 m shunt is 1.7% below its 117 pF target. The 630 m substitution preserves the original 6,950 pF nominal sum. Use the model’s inductance targets to adjust each finished coil with its final lead length, then verify the response of the assembled filter. [Minimum-loss component table](model/minimum-loss-values.csv)
