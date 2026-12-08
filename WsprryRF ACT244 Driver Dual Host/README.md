# WsprryRF ACT244 Driver Dual Host

This Pi/Pico carrier uses a 5 V ACT244 with 36.5 Ω at each of the eight outputs (R43–R50), 9 pF at C52, and 10 pF at C53.

The sweep on the PCB at commit `ca5c04e` used the Pi 5 2 mA drive setting, a 120 µH, 2:3 transformer model, and a filtered 50 Ω load. All 1,056 cases across 71 frequencies on 14 bands passed. The highest peak pin current was 23.9463 mA on U41 pin 3 at 28.1257 MHz. The lowest fundamental output was 100.6464 mW at 50.2942 MHz. Hardware qualification remains open. [Simulated board checksum](validation/board.sha256) · [Band summary](validation/band-extrema.csv) · [Per-case results](validation/cases.csv)

The newer carrier wiring connects the host TX LED through R17 and the active-low button through S11. The CLK_IN and RF signal traces match the simulated revision. The full sweep predates the carrier edits.

KiCad 10.0.6 reported zero physical DRC violations, zero unconnected pads, and zero schematic parity issues on the merged board. Pico header U2 pin 33 (AGND) connects to GND. ERC reported zero errors and zero warnings. R17 uses the project-local 270 Ω symbol, 0805 footprint, and STEP model (LCSC C17590). [DRC and parity](validation/drc.rpt) · [ERC](validation/erc.rpt)

## Standalone board reference files

The root `BOM.csv`, `placements.csv`, and `stock-check.csv` came from the standalone WsprryRF ACT244 Driver and describe that board's parts and positions. The `model/full-88-via/` directory also belongs to the standalone board. For Dual Host RF results, use the [band summary](validation/band-extrema.csv) and [per-case results](validation/cases.csv). The sweep predates reannotation of the Dual Host schematic and PCB.
