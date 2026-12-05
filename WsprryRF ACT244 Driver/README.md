# WsprryRF ACT244 Driver

[Open the KiCad project](WsprryRF%20ACT244%20Driver.kicad_pro) · [Schematic](WsprryRF%20ACT244%20Driver.kicad_sch) · [PCB](WsprryRF%20ACT244%20Driver.kicad_pcb)

This regulated 5.0 V carrier uses two YAGEO YC124-FR-0734R8L arrays, one isolated 34.8 Ω ±1% resistor per ACT244 output. The straight connection between the banks feeds C1 from its midpoint. C7 and C8 are Murata GJM1555C1H9R0WB01D 0402 RF capacitors, 9.00 ±0.05 pF each. Both connect between T1 pad 2 and ground. The present board still has open connections on the T1 primary net. D3 is the green power indicator. D2 lights red when clock activity is present at J1. The detector samples the clock ahead of U1.

## Assembly and stock

The [SMD BOM](BOM.csv) and [top-side placement file](placements.csv) contain the same 21 factory-fitted positions. J1 and J3 are hand-soldered Adafruit 1865 edge-launch SMA connectors. J2 is the hand-fitted 2.54 mm two-pin power header. T1 is hand-wound and hand-fitted. Those four positions are excluded from both manufacturing files.

The [JLCPCB stock snapshot](stock-check.csv) on 2026-12-04 covered 18 of 20 placements from public stock, including 142 of the exact Murata capacitor for C7/C8. RN1/RN2 use the exact Yageo array and are marked for JLCPCB Global Sourcing. Its public stock was zero. Assembly requires two arrays per board in the ordering account’s parts library. [C7/C8 at JLCPCB](https://jlcpcb.com/partdetail/C3011675) · [RN1/RN2 at JLCPCB](https://jlcpcb.com/partdetail/C854811)

Adafruit listed the hand-fit 1865 SMA in stock without a quantity. DigiKey listed 33,357 Sullins PEC02SAAN headers and 2,960 Fair-Rite cores at the check. [Adafruit SMA](https://www.adafruit.com/product/1865) · [Header](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PEC02SAAN/859155) · [Core](https://www.digikey.com/en/products/detail/fair-rite-products-corp/2843001502/8593894)

## Winding T1

Use a Fair-Rite 2843001502 binocular core and insulated magnet wire. Start with ten primary turns and fifteen secondary turns. One turn passes through one bore and returns through the other. Wind the first ten turns with two wires together, then add five turns to the secondary in the same direction. Keep the windings isolated. The corresponding dotted ends go to pads 2 and 4. Primary pad 1 and secondary pad 3 each connect to the board ground. [Core drawing and specifications](https://fair-rite.com/product/multi-aperture-cores-2843001502/)

Measure primary inductance at 137.5 kHz with the secondary open before installation. **120 µH is the model target.** The suggested turn counts establish the ratio. The actual inductance depends on the core and winding. Record the measured inductance and characterize the same winding at 6 m before relying on the modeled margin.

## Routed model and validation

On the earlier modeled layout, all 442 simulation runs passed at regulated 5.0 V with the existing filters. The lowest filtered power was 100.594 mW on 6 m. The highest modeled current was 23.756 mA on U1 pin 18 on 12 m. The sweep used 34.452–35.148 Ω resistor limits and 17.90–18.10 pF total primary capacitance. It included selected resistor mismatches and two time-step checks. The 2200 m cases cover WSPR only. The 22 m cases are supplemental. The modeled winding and the 0.594 mW power margin on 6 m require bench verification. [All per-pin results](model/34R8-full-band.csv) · [442 simulation decks and included models](model/34R8-routed-decks.tar.xz)

RN1 and RN2 each have four isolated elements in the 2.0 × 1.0 mm YC124 package. Opposing lands form each resistor pair. Each U1 output has 15.33742 mm of routed copper to its array input. Each array output has 5.170115 mm of routed copper to C1 pad 1. These measurements apply to the saved layout. The archived 442-run sweep predates this revision.

R8 is a horizontal UNI-ROYAL 0603WAF0000T5E 0 Ω jumper feeding C3, C4 and U1 pin 20 from J2. The 0.30 mm RF_RAW trace crosses perpendicularly under R8 with 0.275 mm copper clearance on each side. C3 connects directly to U1 pin 20 over 1.415 mm of copper. Both bypass capacitors have ground stitching vias. [R8 at JLCPCB](https://jlcpcb.com/partdetail/C21189)

KiCad 10.0.6 reported zero ERC or schematic parity findings after this edit. The refilled board has six existing dangling tracks and six unconnected items across CLK_IN, +5 V, the clock detector and the T1 primary circuitry. The jumper feed and RF_RAW connection to C1 passed DRC.
