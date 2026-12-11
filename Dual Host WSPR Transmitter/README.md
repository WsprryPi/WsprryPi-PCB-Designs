# Dual Host WSPR Transmitter

A two-layer transmitter with a 65 × 30 mm carrier body and an 8 mm coax tie-down extension (73 × 30 mm overall) using the rounded Pi Zero / Pico 2 W carrier outline and the TAPR Versatile WSPR 20 m circuit. J11 mates to the Pi underneath. J12 mates to a Pico with downward-facing male headers on top. Both sockets may be installed. Connect and power **one host at a time** because the supply and signal nets are shared directly.

![Pico and Pi faces of the routed board](board-faces.png)

## Project libraries

Open the `.kicad_pro` file so KiCad loads the project library tables. To move the design to another computer, copy the entire project directory. All symbol definitions, footprint masters, and referenced STEP and VRML models resolve inside this directory through the [symbol table](sym-lib-table), [footprint table](fp-lib-table), and `${KIPRJMOD}` model paths.

The [dual-host symbol library](dual-host.kicad_sym), [footprints](dual-host.pretty), and [STEP models](dual-host.3dshapes) contain the standard KiCad components used here. The host interfaces, controls, and MMBF170LT1G symbol use the existing project libraries. The bare test-point footprints are intentionally model-free. See the [library attribution](KICAD-LIBRARY-LICENSE.md).

## Host connections

Pin numbers refer to physical connector pins. The host firmware must select the corresponding GPIO functions.

| Function | Pi Zero J11 | Pico 2 W J12 | Circuit |
| --- | --- | --- | --- |
| RF drive | 38, BCM20 | 29, GP22 | AC-coupled input to the MMBF170LT1G amplifier |
| TX indicator | 40, BCM21 | 22, GP17 | Active-high LED with 270 Ω resistor |
| Runtime button | 35, BCM19 | 24, GP18 | Switch to ground, enable the host input pull-up |
| Amplifier supply | 2 and 4, 5 V | 40, VBUS | Pico assembly takes power from Pico USB |
| Return | 6, 9, 14, 20, 25, 30, 34, 39 | 3, 8, 13, 18, 23, 28, 38 | Common ground |

The firmware uses BCM or GP numbers for pin settings. S11 pulls the button input low. TP11 and TP12 span the 1 Ω drain-current sense resistor R15, so 1 mV corresponds to 1 mA. TP13 provides the rectified RF spot reading relative to TP14 (ground).

## Factory assembly

For SMT assembly, use the [factory BOM](factory-bom.csv) with the [factory placement file](factory-positions.csv). Both cover the same 19 components, all on the Pico face (top). C11, C13, C14, and C15 each use the 100 nF ceramic C49678. C14 bypasses the supply end of L4 to ground. R18 is the 2.2 MΩ wiper pull-down (0805, C26113).

The [common-parts BOM](BOM.csv) also includes the hand-fit hardware. Install the 2×20 Pi socket J11 on the underside and the two 1×20 Pico sockets represented by J12 on top. The eight band-selected parts are hand-fit separately. TP11–TP14 are bare plated holes.

The schematic and board exclude all hand-fit parts and bare test points from position files. The normal KiCad position export therefore contains only factory placements. The JLCPCB placement file gives designator, X and Y in millimetres, counterclockwise rotation in degrees, and layer. The CPL and Gerbers use the same absolute origin. In the assembler preview, check C12, diode, and LED polarity and the orientation of Q11, S11, and RV11 against the board.

## Band-specific hand assembly

TAPR supplies the three series inductors and four shunt capacitors separately. Later kits also include the band-selected drain choke. All eight positions are plated through-hole on this board and excluded from the KiCad BOM and placement file. The band-specific schematic values are intentionally blank. The table gives the 20 m population. See the installation instructions on page 5 and Table 1 on page 6 for the other bands. [TAPR Versatile WSPR manual, v1.4](https://files.tapr.org/product_docs/WSPR/TAPR-VersatileWSPR%20-%20v1.4.pdf#page=5)

| Function | TAPR assembly markings | This PCB | 20 m value per part |
| --- | --- | --- | --- |
| Q11 drain choke | L1 | L4 | 4.7 µH |
| Series filter inductors, amplifier to output | L3, L4, L5 | L1, L2, L3 | 1 µH |
| Filter end capacitors | C4, C7 | C1, C4 | 150 pF |
| Filter inner capacitors | C5, C6 | C2, C3 | 330 pF |

The inductor footprint accepts a horizontal 5.3 × 2.2 mm axial body on 7.62 mm lead spacing. The radial capacitor footprint models a 5 × 2.5 mm body on 2.50 mm lead spacing. These are design assumptions. Measure the parts in the intended kit and check height under the Pico before assembly. The [common-parts BOM](BOM.csv) lists each fitted reference, its manufacturer part number, its JLCPCB/LCSC C-number, and JLCPCB library class and inventory where checked on December 4, 2026. Blank inventory entries indicate that no count is recorded. The KiCad schematic and board carry the same MPN and `LCSC Part #` fields. J12 uses two 1×20 female sockets per board under one KiCad reference. Its BOM quantity counts individual sockets.

J13 is the Hirose U.FL-R-SMT-1(80) vertical RF receptacle. C12 is a KYOCERA AVX TAJB476K010RNJ (C22036), 47 µF, 10 V, ±10%, in a 3528-21 B-case. Allow 2.1 mm maximum body height when checking clearance under the Pico. The STEP model represents the standard B-case package. [AVX TAJ datasheet](https://datasheets.kyocera-avx.com/TAJ.pdf) · [C12 at LCSC](https://www.lcsc.com/product-detail/C22036.html)

## Placement and controls

Factory-fit Q11 on the Pico face using the onsemi MMBF170LT1G (SOT-23, LCSC C28871). Pad 1 is gate, pad 2 is source, and pad 3 is drain. [onsemi datasheet](https://www.onsemi.com/pdf/datasheet/mmbf170lt1-d.pdf) RV11 and its fixed bias resistors sit between the two Pico socket rows. R11 feeds the 20 kΩ trimmer from the amplifier supply and is populated with an 11.5 kΩ ±1% UNI-ROYAL 0805W8F1152T5E (C17418). The U.FL output accepts a coax-to-BNC pigtail. Run the coax straight left from J13 across the tab. Thread a miniature tie through the two 3.2 × 1.2 mm routed slots and tighten it just enough to hold the jacket. The slots are sized for a nominal 2.5 mm-wide tie. Dry-fit the chosen tie and pigtail with the host installed. The board retains the vertical USB relief with a nominal R0.10 mm blend to the mounting-hole radius, antenna notch and four Pi mounting lands.

- **S11** is the bossless Alps Alpine SKRTLBE010. Its actuator faces the short right edge and is nominally flush (0.02 mm projection in the footprint). The local footprint adapts KiCad’s SKRTLAE010 pattern by removing the two guide holes. The local 3D shape represents the housing and actuator envelope. [Alps Alpine part and mechanical drawings](https://tech.alpsalpine.com/e/products/detail/SKRTLBE010/)
- **LED11** is a red Kingbright APA1606SURCK. Its lens faces the long edge beside the Pi header, nominally 0.10 mm inboard. The series resistor is 270 Ω. [Kingbright datasheet](https://www.kingbrightusa.com/images/catalog/spec/apa1606surck.pdf)
- **TP11–TP14** are bare plated through-hole probe points with exposed copper on both faces. TP11 and TP12 have 1.5 mm pads with 0.7 mm drills. TP13 and TP14 have 2.0 mm pads with 1.0 mm drills.
- **RV11** uses a project-local Bourns 3224J footprint and a nominal 3D model of its housing, J leads, and side-adjust screw. The screw faces the antenna opening. Dimensions follow the [Bourns 3224J package drawing](https://bourns.com/docs/product-datasheets/3224.pdf).

## Validation

KiCad 10.0.6 reported zero [ERC errors or warnings](validation/erc.txt) and zero [DRC violations, unconnected pads or schematic parity findings](validation/drc.txt). The [copper plots](copper.png) and board-face views show the SOT-23 layout. The [fabrication ZIP](fabrication/dual-host-v1.0.0-gerbers.zip) contains the Gerbers and separate plated and non-plated drill files. To regenerate both placement files, run Fabrication Toolkit with Auto Translate enabled, then run `python3 export_factory_cpl.py` from the project directory. C12’s +180° field compensates for the Toolkit’s polarized-capacitor rule, giving 180° in both files. The Toolkit’s SOT-23 rule gives Q11 a final rotation of 270°. In the top-side assembly preview, its positive stripe should face R15. Use the factory placement file with the factory BOM for the 19 top-side placements. The exported BOM excludes the eight band-selected parts and the four bare test pads.

Physical fit, trimmer and probe access with each host installed, RF output into 50 Ω, harmonics, filter loss and detector response remain unverified.

The [band simulation report](model/tapr-band-sweep/README.md) gives modeled carrier power and harmonics for all nine bands at 30 mA and 60 mA, along with filter tolerance results and the [TAPR v1.8 component table](references/TAPR-VW-UW-WSPR-v1.8.pdf).
