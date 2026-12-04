# Pi Zero and Pico 2 W Carrier Template

A two-layer, 65 × 30 mm KiCad carrier for either a Raspberry Pi Zero or a Raspberry Pi Pico 2 W. Both hosts mate on the underside. The independent 40-pin interfaces are unwired so each derived project can define its own GPIO and power connections.

![Rounded carrier baseline with the Pico fitted and enlarged views of the two lower mounting lands](recessed-usb-baseline.png)

## Start a design

Set KiCad’s user template directory (`KICAD_USER_TEMPLATE_DIR`) to the repository root, or copy this entire directory into your user template directory. In the KiCad project manager, choose **File → New Project from Template**, select **Pi Zero and Pico 2 W Carrier Template**, and give the new project its own name. Keep the local libraries and their tables with the project.

| Assembly | Fit on the underside | Leave empty |
| --- | --- | --- |
| Pi Zero | U1, one 2×20 female socket at 2.54 mm pitch | Both U2 rows |
| Pico 2 W | U2, two 1×20 female sockets at 2.54 mm pitch, 17.78 mm between rows | U1 |

![Same-scale plan views of the Pi Zero fitted on the left and the Pico 2 W fitted on the right. The dashed outline marks the carrier edge, and the gold region shows the Pico antenna keepout over the notch.](fitted-carriers.png)

Connector bodies are approximate.

H1 supplies the Pi socket’s board-only 3D preview. U2 carries both Pico socket models. The default 3D view shows all three generic socket bodies. Select the socket parts, mating height, and matching host pins for the chosen assembly. Add the selected sockets to the assembly BOM. Wire the required pins, update the PCB from the schematic, and rerun ERC and DRC on the derived project.

## Mechanical baseline

Coordinates are millimetres from the upper-left corner, with X increasing rightward and Y downward in the top view. The PCB outline owns both cutouts. The Pico footprint carries the two-layer antenna rule area, so it stays with the sockets during a library update.

| Feature | Nominal geometry |
| --- | --- |
| Carrier | 65 × 30 × 1.6 mm, upper outer corners R3 mm |
| Pi mounting holes | Ø2.75 mm non-plated, centered at X = 3.50 and 61.50, Y = 3.50 and 26.50. Each has a Ø6.20 mm clear land. |
| Pi header | Pin 1 at (8.37, 7.31), pin 2 at (8.37, 4.77) |
| Pico header | Pin 1 at (8.54, 10.12), pin 40 at (8.54, 27.90) |
| USB opening | The receptacle face is at X = 6.005 mm. The rounded recess leaves at least 1.15 mm on either side of the 7.7 mm receptacle reference at its face. Along the plug approach, the lower clearance narrows to 0.35 mm above the lower-left land. |
| Antenna opening | The 9 × 14 mm keepout spans X = 49.17 to 58.17 and Y = 12.01 to 26.01. The opening extends to the right edge around the lower-right mounting land. |
| Lower mounting lands | Each exposed upper shoulder follows an R3.33 mm arc concentric with its mounting hole, leaving 0.23 mm around the Ø6.20 mm land. At each outside edge a 0.17 mm tangent straight joins the shoulder to the R3.33 mm bottom corner. |
| Upper cutout lips | R0.90 mm at the outer ends of the USB and antenna openings. |
| Inside fillets | The USB wall is vertical at X = 6.005 mm and has a nominal R0.10 mm tangent blend at the lower-left mounting relief. The antenna opening also uses an R0.50 mm transition at the lower-right relief. The other inside fillets are R1.0 mm. |

## Validation

KiCad 10.0.6 ERC reports 86 errors for the unwired schematic (71 unconnected pins, 13 undriven power inputs, and two undriven signal inputs). DRC reports zero rule violations and nine unrouted connections among the Pi interface’s repeated power and ground pads.

CLI schematic-parity DRC reports 80 “No corresponding pin found in schematic” warnings. A separate comparison of the exported schematic netlist against the PCB matched all 80 reference, pin, and net assignments and both schematic instance paths. Native editor parity remains unverified. The PCB and schematic exports were visually inspected. The 24 locked outline segments and arcs form one closed perimeter.

Physical fit, cable-overmold clearance, mounting hardware, fabrication tolerance at the 0.23 mm margin, tooling for the R0.10 mm inside radius, and installed antenna performance remain unverified. The template carries no application routing or HAT identification circuit.

## Sources

The Pi interface derives from the repository’s RPi Zero HAT Template, and the Pico interface derives from its Pico 2W Shield Template. Both local library tables resolve through `${KIPRJMOD}`. Model licenses and attribution are included with the [Pi socket](zero-hat-template.3dshapes/README.md) and [Pico sockets](pico-shield.3dshapes/README.md). Repository-owned material uses the [included license](LICENSE.md).
