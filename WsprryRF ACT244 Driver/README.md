# WsprryRF ACT244 Driver

[Open the KiCad project](WsprryRF%20ACT244%20Driver.kicad_pro) · [Schematic](WsprryRF%20ACT244%20Driver.kicad_sch) · [PCB](WsprryRF%20ACT244%20Driver.kicad_pcb)

The regulated 5.0 V ACT244 carrier uses eight individual 34.8 Ω ±1% 0402 resistors, R31–R38, one at each U1 output. The balanced 4–2–1 branches feed C1. Its 26.8700 mm, 0.65 mm wide top-layer meander stays 0.525 mm outside the T1 core outline. C7 and C8 are 9.00 ±0.05 pF each across the transformer primary. R8 is the 0 Ω jumper feeding U1 and its local bypass capacitors.

## Assembly

The [factory SMD BOM](BOM.csv) and [top-side placements](placements.csv) cover the same 16 positions in seven BOM lines. R31–R38 use Fenghua RC-02K34R8FT, rated 62.5 mW. The JLCPCB catalog reported stock for all seven lines on December 5, 2026, including 7,139 resistors and 142 capacitors for C7/C8. [Stock snapshot](stock-check.csv) · [JLCPCB resistor listing](https://jlcpcb.com/partdetail/C453655)

Hand-fit J1 and J3 (Adafruit 1865 edge-launch SMA), J2 (2.54 mm two-pin power header) and T1. The hand-fit components are excluded from the factory BOM and placements.

## Winding T1

Use a Fair-Rite 2843001502 binocular core and insulated magnet wire. Start with ten primary turns and fifteen secondary turns. One turn passes through one bore and returns through the other. Wind the first ten turns with two wires together, then add five turns to the secondary in the same direction. Keep the windings isolated. The corresponding dotted ends go to pads 2 and 4. Primary pad 1 and secondary pad 3 each connect to the board ground. [Core drawing and specifications](https://fair-rite.com/product/multi-aperture-cores-2843001502/)

Measure primary inductance at 137.5 kHz with the secondary open before installation. **120 µH is the model target.** The suggested turn counts establish the ratio. The actual inductance depends on the core and winding. Record the measured inductance and characterize the same winding at 6 m before relying on the modeled margin.

## Routed model and validation

The saved main PCB has 90 ground vias, each 0.60 mm in diameter with a 0.30 mm drill. All 1,075 archived scenarios passed the detailed ground-aware sweep. The lowest filtered power was 101.038 mW on 6 m. The highest output-pin current was 23.816 mA on U1 pin 5 on 2200 m. The 2200 m archive covers WSPR only. The 22 m ISM window is supplemental. Bench qualification remains open. [Full 90-via sweep](model/full-90-via/README.md) · [Per-pin cases](model/full-90-via/cases.csv) · [Earlier 1.35 mm keepout study](40m-rf-pour-keepout/wider-keepout-four-band/full-1.35mm/README.md)

KiCad 10.0.6 reported zero DRC violations, zero unconnected items, zero schematic parity issues, and zero ERC violations. [DRC and parity report](validation/drc.rpt) · [Schematic ERC report](validation/erc.rpt)
