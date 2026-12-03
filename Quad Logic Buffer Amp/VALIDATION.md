# Validation

Quad Logic Buffer Amp is a placed, unrouted prototype. Its schematic and PCB have matching component and net assignments, with unresolved electrical and placement findings.

| Check | Current result |
| --- | --- |
| Active ERC findings | 0 |
| ERC exclusions | 2; the two paralleled inverter-output pairs |
| Board-rule findings | 0 |
| Unconnected PCB items | 206 |
| Schematic parity | 0 issues |
| Physical footprints | 65 |
| Routed tracks and vias | Zero |
| Library and model paths | Project-local paths resolve |
| Manifest model hashes | Match the local assets |

## Electrical findings

ERC reports zero active findings.

U8 pins 4/6 and U59 pins 4/6 have individual ERC exclusions for their paralleled output pairs. The reports retain these exclusions and the existing ignored rule categories. No rule thresholds or exclusions are relaxed for this review.

Paul Elliot identified the examined board as Rev 1. His main and LED Control sheets confirm that R12 pin 1 senses filtered VDD after L1. Both indicator anodes and R16’s supply end use USBV+ after Q6 and before R7. D5 uses green through R13 for normal power and red through R15 for a tripped PTC, with blue unused. D4 uses blue for RF activity. The Rev 1 schematic specifies a 1 A 1206 PTC and Paul identifies L1 as GZ1608D601TF (600 Ω at 100 MHz, 200 mA). The saved schematic and PCB implement these Rev 1 assignments. Paul confirmed on 2026-12-03 that the fitted 100 Ω R37 was an intentional change for reliable RF detection. Both CAD files specify 100 Ω. L2 retains the builder-confirmed BN43-1502 with 2:4 turns. KiCad 10.0.6 ERC and DRC with schematic parity ran outside the sandbox on 2026-12-02.

Routing is on hold. The transformer uses the BN43-1502 footprint with measured lead pitches of 6.5 mm across each pair and 17.5 mm between rows.

## PCB findings

The configured board-rule checks report no violations. The unrouted connections remain open.

## Files and checks

The project name, root KiCad filenames, hierarchy references, title variable, schematic export, and documentation links agree. Library identifiers retain their project-local names and `${KIPRJMOD}` paths. The root [ignore rules](../.gitignore) exclude local settings, locks, caches, backups, and generated output. Sources, reusable libraries, models, and the schematic reference PDF remain trackable.

Local review evidence is in `generated/project-review/`: `erc.json`, `drc.json`, and `asset-audit.json`. These reports are local generated output. The counts above describe the saved design; they do not establish electrical, RF, thermal, or physical qualification.
