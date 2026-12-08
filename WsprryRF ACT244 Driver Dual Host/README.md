# WsprryRF ACT244 Driver Dual Host

This Pi/Pico carrier uses a 5 V ACT244 with 36.5 Ω at each of the eight outputs (R43–R50), 9 pF at C52, and 10 pF at C53.

The Pi 5 simulation used the 2 mA drive setting, a 120 µH, 2:3 transformer model, and a filtered 50 Ω load. All 1,056 cases across 71 frequencies on 14 bands passed. The highest peak pin current was 23.9463 mA on U41 pin 3 at 28.1257 MHz. The lowest fundamental output was 100.6464 mW at 50.2942 MHz. Hardware qualification remains open. [Board checksum](validation/board.sha256) · [Band summary](validation/band-extrema.csv) · [Per-case results](validation/cases.csv)

KiCad 10.0.6 reported zero physical DRC violations and zero unconnected pads. Four schematic-to-PCB warnings concern the U41 supply net name. ERC reported six unconnected pins across D61, D62, and S11. [DRC and parity](validation/drc.rpt) · [ERC](validation/erc.rpt)
