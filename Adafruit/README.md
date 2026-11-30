# Adafruit KiCad library

This library provides two host-board footprints for the Adafruit PCF8574 I²C GPIO Expander Breakout, product 5545. Each symbol selects a footprint and a matching STEP assembly. Both assemblies carry a straight 1×10 male header soldered to the component side of the breakout, facing away from the host. Only the six JP1 contacts are soldered into, or plug into, the host. [Adafruit product page](https://www.adafruit.com/product/5545) · [Board and schematic source](https://github.com/adafruit/Adafruit-PCF8574-PCB/tree/a2fbf46bed447a1bd87b51f11169b275b9bc8fb0)

## Choose a mounting style

| Symbol | Six-pin host connection | Placement and routing beneath the breakout |
| --- | --- | --- |
| `PCF8574_5545_Socketed` | Male pins on the breakout plug into a female 1×6 socket soldered to the host. [Footprint](Adafruit.pretty/PCF8574_5545_Socketed.kicad_mod) · [STEP](Adafruit.3dshapes/PCF8574_5545_Socketed.step) | The socket body has a local courtyard and component keepout. Low-profile parts and copper can occupy the space under the rest of the breakout, including JP3, subject to vertical clearance. |
| `PCF8574_5545_Soldered` | Six pins are soldered to both boards. The 2.54 mm insulating collar sets the nominal gap. [Footprint](Adafruit.pretty/PCF8574_5545_Soldered.kicad_mod) · [STEP](Adafruit.3dshapes/PCF8574_5545_Soldered.step) | A courtyard and component keepout cover the breakout. Tracks, vias, and pours can pass beneath it outside the JP3 solder-tail strip. Within that strip the footprint prohibits tracks, pads, vias reaching the facing surface, copper pours, and components. |

**The keepouts apply only to the host face toward the breakout.** They are defined on F.Cu and flip with the footprint when the breakout is mounted to the back. Opposite-face SMD parts and copper, and inner-layer traces, can pass beneath JP3. A through-hole pad or via entering the protected face falls within the restriction.

The direct-solder JP3 keepout is 26.40 × 3.54 mm. It covers the full nominal 25.40 × 2.54 mm header body plus 0.50 mm on each side. This is a host design allowance. The STEP model assumes a 1.60 mm breakout PCB and 3.00 mm header solder tails measured from the JP3 collar, giving 1.40 mm of tail projection below the breakout. The resulting nominal tail-to-host gaps are **1.14 mm direct** and **9.64 mm socketed**, before solder fillets, tilt, and flex. Check the assembled tails and solder against the actual host clearance. The copper keepout protects the contact area even if the solder mask wears.

## Install and place

1. In KiCad **Preferences → Configure Paths**, set `ADAFRUIT_DIR` to this directory.
2. Register the [symbol library](Adafruit.kicad_sym) and [footprints](Adafruit.pretty/) with the nickname `Adafruit`. For a project-local installation, copy the entries from the [symbol table](sym-lib-table) and [footprint table](fp-lib-table) into the project's tables.
3. Search the symbol chooser for `PCF8574_5545`. The square pad and footprint origin mark JP1 pin 1, VIN.

## Connector orientation

Viewed from the breakout component side with JP1 nearest you, JP1 counts left to right. JP3 counts right to left. The host schematic exposes JP1 and shows the JP3 pinout as a legend for external wiring.

| Connector | Pin numbers | Signals in pin-number order |
| --- | --- | --- |
| JP1, six host pads | 1–6 | VIN, GND, SCL, SDA, active-low INT, A0 |
| JP3, upward-facing male header | 1–10 | GND, P0, P1, P2, P3, P4, P5, P6, P7, VIN |

Adafruit's EAGLE file gives a 25.40 × 17.78 mm board with 2.54 mm corner radii. Both rows have 2.54 mm pitch and their centerlines are 12.70 mm apart. With JP1 pin 1 as the origin, JP3 pin 10 is 5.08 mm to the left and pin 1 is 17.78 mm to the right. The two 2.50 mm mounting holes belong to the breakout and appear in the fabrication drawing and model. The host has six 1.00 mm drills. [Adafruit fabrication drawing and schematic](https://learn.adafruit.com/adafruit-pcf8574/downloads) · [Adafruit pin descriptions](https://learn.adafruit.com/adafruit-pcf8574/pinouts)

## Models, validation, and attribution

The [STEP generator](model-source/build_pcf8574.py) uses CadQuery 2.8. The models include the board, holes, both headers, a host socket where fitted, the PCF8574, both STEMMA QT connectors, and representative passives. Component XY locations follow Adafruit's board file. The 8.50 mm socket, 2.54 mm collars, pin lengths, board thickness, and component envelopes are nominal modeling choices. Physical fit has not been measured.

KiCad 10.0.6 loaded both library parts and rendered their assembled models. A four-layer fixture with both variants and a back-mounted direct-solder copy passed ERC, DRC, and schematic-to-board parity with zero findings. A separate placement and copper test produced 12 expected rule-area findings and four courtyard overlaps. Front and back placement, through-vias, copper pours, and an inner-layer trace were exercised. The pour stayed clear of the direct-solder JP3 strip on the mounting face and filled underneath on the opposite face.

Limor Fried/Ladyada designed the original breakout for Adafruit Industries. These host footprints, symbols, and assembly models adapt the published board dimensions and connector layout. The PID 5545 assets are distributed under the original [Creative Commons Attribution-ShareAlike 3.0 Unported terms](licenses/Adafruit-PCF8574-license.txt). The [upstream notice and product description](licenses/Adafruit-PCF8574-original.md) are included.
