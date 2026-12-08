# WsprryRF ACT244 Driver Dual Host

[Open the KiCad project](WsprryRF%20ACT244%20Driver%20Dual%20Host.kicad_pro) · [Schematic](WsprryRF%20ACT244%20Driver%20Dual%20Host.kicad_sch) · [PCB](WsprryRF%20ACT244%20Driver%20Dual%20Host.kicad_pcb)

This project copies the standalone WsprryRF ACT244 Driver. The fabrication files, validation reports, and simulation archive below document the source design.

The regulated 5.0 V carrier uses eight individual 34.8 Ω ±1% 0402 resistors, R43–R50, one at each U41 output. The balanced 4–2–1 branches meet at C51. Its 26.8700 mm, 0.65 mm wide top-layer meander stays outside the T51 core outline. C52 and C53 are 10 pF ±1% each across the transformer primary. R42 is the 0 Ω jumper that feeds U41 and bypass capacitors C41 and C42.

## Assembly and JLCPCB order files

The [factory SMD BOM](BOM.csv) and [KiCad placements](placements.csv) cover 27 top-side positions across 16 orderable parts. They include the complete clock detector, red transmit LED D62 with 10 kΩ R64, and green power LED D63 with 43 kΩ R65. Hand-fit J41 (two-pin power header), J42 and J51 (Adafruit 1865 edge-launch SMA connectors), and the T51 binocular transformer.

Upload [Gerbers.zip](jlcpcb/production_files/Gerbers.zip) for fabrication, then the [JLCPCB BOM](jlcpcb/production_files/BOM.csv) and [CPL](jlcpcb/production_files/CPL.csv) for top-side assembly. The CPL uses millimetres, the same absolute origin as the Gerbers and drills, and KiCad footprint angles with one correction. Run [the CPL exporter](export_jlcpcb_cpl.py) with `python3 export_jlcpcb_cpl.py` from this project folder. It reads the saved board positions and applies each schematic part’s `FT Rotation Offset` once. U41 (C6930) carries −90°, yielding 180° in the current JLCPCB CPL. In the top-side preview, U41 pin 1 aligns with the upper-right triangle beside C41. Compare JLCPCB’s placement preview with the [top assembly drawing](production/Top%20assembly.pdf), particularly U41 pin 1, Q61, the D61 cathode and the two side-view LEDs. Both LEDs face the left board edge. [Schematic PDF](production/Schematic.pdf) · [Routing and back silkscreen PDF](production/Routing%20and%20back%20silkscreen.pdf)

JLCPCB reported stock for all 16 lines on December 7, 2026. C52/C53 were the lowest-stock line, with 142 pieces available and two required per board. [Stock snapshot and catalog links](stock-check.csv)

## Winding T51

Use a Fair-Rite 2843001502 binocular core and insulated magnet wire. Start with ten primary turns and fifteen secondary turns. One turn passes through one bore and returns through the other. Wind the first ten turns with two wires together, then add five turns to the secondary in the same direction. Keep the windings isolated. The corresponding dotted ends go to pads 2 and 4. Primary pad 1 and secondary pad 3 each connect to the board ground. [Core drawing and specifications](https://fair-rite.com/product/multi-aperture-cores-2843001502/)

Measure primary inductance at 137.5 kHz with the secondary open before installation. **120 µH is the model target.** The suggested turn counts establish the ratio. The actual inductance depends on the core and winding. Record the measured inductance and characterize the same winding at 6 m before relying on the modeled margin.

## Routed model and validation

The [88-via board snapshot](model/full-88-via/simulated.kicad_pcb) includes the connected detector and both LEDs. All 1,075 WSPR/QRSS scenarios passed at both detector-diode capacitance limits with the Pi 5 at 2 mA drive and 5.0 V at the ACT244. The lowest fundamental power after the filter was 100.996 mW on 6 m. The highest output current was 23.961 mA on U41 pin 5 on 10 m. The 2200 m cases cover WSPR only. The 22 m ISM window is supplemental. Bench qualification remains open. [Full sweep and simulation decks](model/full-88-via/README.md) · [Per-pin results](model/full-88-via/cases.csv)

The order package was generated with KiCad 10.0.6 from PCB SHA-256 `0cab4c6c76ee461d1e97cb31d3b65fdc4dc73f91c91e90a14f448617c7a0dfed`. DRC with zone refill and schematic parity reported zero violations, zero unconnected items and zero parity issues. ERC reported zero errors and zero warnings. The RF results above belong to the separately archived model snapshot. [PCB DRC and parity report](validation/drc.rpt) · [Schematic ERC report](validation/erc.rpt)
