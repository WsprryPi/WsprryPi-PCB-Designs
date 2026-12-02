# WsprryPi LPF-LCL validation

## End inductor placement and ground stitching, 2026-12-02

L1 moved 1.25 mm toward J2 and L5 moved 0.75 mm toward J3, giving both a 10.25 mm horizontal spacing from L3. All 101 ground stitching via centers lie within the saved ground fills on both copper layers. The back ground pour is continuous. Eight tented via centers fall within the back silkscreen band-ID box. The front and back copper and silkscreen plots were visually inspected. Physical winding fit and RF performance remain unverified. [End winding clearance](model/MINIMUM-LOSS.md#end-winding-clearance)

KiCad 10.0.6 checked the saved board with SHA-256 `75401137b8192a461b5ecaa37febf37bf61dc89a65875b2df9673ed9fe1952d7`. ERC reported zero violations. DRC with all severities and schematic parity reported zero violations, unconnected items, or parity issues on both the saved fills and an independent in-memory refill. The project checker passed with a fresh schematic netlist, including the placement grid, board outline, headers, SMA geometry, local libraries, capacitor mounting pitches, and five-element filter connectivity.

## Capacitor row placement, 2026-12-02

KiCad 10.0.6 checked the saved PCB (SHA-256 `6997eef7571a00be919f4282a4e69f0b3e9b14eb051f610741a5d8c02466cd08`) with the upper and lower capacitor rows at Y = 94.25 and 104.00 mm. The first refill identified a 0.1625 mm gap between a ground via and the upper RF track against the 0.20 mm clearance rule. Moving that via from Y = 95.63 to 95.75 mm cleared the finding. DRC passed with saved zone refill and again on reopening the saved board, with zero violations, unconnected items, or schematic parity issues. ERC passed with zero violations. The project checker passed against a fresh netlist, including the placement grid, fixed interfaces, capacitor pitches, and filter connectivity. The front layout plot was visually inspected. The [winding fit notes](model/MINIMUM-LOSS.md#capacitor-clearance-at-l3) give the calculated component clearances. Physical fit remains unverified.

## Adafruit SMA update, 2026-11-22

Date: **2026-11-22**. Connector replacement on the development design, based on repository HEAD `79b16fbc4cead7a90698ba5cb952b9d7eec6038f`. Both independent LPF projects now use **Adafruit 1865**. Source/library/rule hashes for the SMA update are in [source-hashes.json](validation/source-hashes.json).

Rechecked for commit on **2026-11-23** using KiCad **10.0.6 outside the sandbox**. Current saved boards were refilled, checked with schematic parity, and visually reviewed. Reports and source hashes were refreshed. The original board's saved Samtec/Adafruit mismatch was repaired to retain the requested Adafruit connector selection. Recorded edge-rule control tests date from 2026-11-22.

## Changes and preserved geometry

J2/J3 schematic values, purchasing fields, local footprint assignments, PCB lands, and model references now select Adafruit 1865. Independent libraries each contain its custom footprint and illustrative local VRML preview. The generic passive coaxial symbols remain appropriate: pin 1 RF and pin 2 ground. Obsolete Samtec footprint/model assets have been removed.

The 45.96 × approximately 12.873 mm outline, 1.60 mm stackup, complete header footprint/hole geometry, all filter footprints/placement, and project settings were compared with a pre-change snapshot and are unchanged. SMA axes remain at Y = 99.12 mm. New edge-datum origins are J2 at (114.00, 99.12) mm, −90°, and J3 at (159.96, 99.12) mm, +90°. Copper launch endpoints were repaired to the new center-pad locations. The filter topology, band values, parallel-capacitor strategy, and numerical models are unchanged. The saved removal of the two unused end-capacitor keepouts is retained; both populated capacitor-pair keepouts remain.

[connector-change.json](validation/connector-change.json) records the outline/header/filter/stackup/settings comparisons and local-rule controls.

## Local edge-pad rule

The project-local `.kicad_dru` file sets **0 mm minimum edge clearance only for pads of J2/J3**, in either object order. Global copper-edge clearance remains **0.50 mm**, with the project file byte-identical to its pre-change snapshot. Net clearances, hole/via rules, severities, and unrelated checks were not changed.

The Adafruit-derived lands preserve the published 1.27 mm RF width, 1.524 mm ground width, and ±2.54 mm ground offsets. Their 4.014 mm length gives a **0.05 mm physical copper setback** from the board edge while retaining the source land's inland end. This avoids intersection with the drawn Edge.Cuts stroke. There are no paste apertures; fingers are hand soldered on both faces.

Temporary copies tested the rule behavior without changing either working design:

| Control | Result |
| --- | --- |
| Current board with local rule | Zero DRC violations |
| Same LCL board with rule file removed | Exactly 10 copper-edge-clearance violations, one per SMA pad |
| Same LCL board with J2 renamed J99 | Exactly 5 copper-edge-clearance violations on J99; J3 still allowed |

The identical rule text is used in both projects. [No-override report](validation/rule-controls/no-override.json) and [other-reference report](validation/rule-controls/other-reference.json) retain the control evidence. These are deliberate failing test copies, not current design errors. No new DRC/ERC exclusions were added.

## KiCad checks and visual inspection

All KiCad operations used **10.0.6 outside the sandbox**.

| Check | Current result |
| --- | --- |
| ERC, including exclusions | Zero errors, warnings, or exclusions. |
| DRC after saved zone refill, all severities | Zero violations |
| Unconnected items | Zero |
| Schematic parity | Zero issues |
| Local models | Three STEP files plus one illustrative SMA VRML file, all resolving locally |
| Header/filter/outline/settings comparison | Preserved |

[ERC JSON](validation/erc.json) and [DRC JSON](validation/drc.json) are the final reports. Zone refill was saved during the connector-layout check; the final parity/DRC run also checked the polished schematic fields. `ignored_checks` is empty. The CLI emitted a Fontconfig cache-version warning but completed its CAD checks and exports.

Both final schematics and both PCB faces were visually inspected. Supplier descriptions and purchasing metadata are hidden on the drawing; the connector value/purchasing fields identify Adafruit 1865. [Front copper/silkscreen](docs/board-front.png) and [mirrored back copper/silkscreen](docs/board-back.png) are reference previews. Native KiCad sources remain authoritative.

The [LCL geometry/connectivity checker](scripts/check_project.py) also passes: the original outline/header contract, new Adafruit edge-datum geometry, local model paths, component/connection grids, both capacitor-spanning options, and exported five-element netlist are verified in [geometry-and-connectivity.json](validation/geometry-and-connectivity.json). The historical Samtec interface contract remains as the outline/header baseline; it is not used to demand the old SMA lands.

## Corrected findings retained

[History](validation/history/) retains representative intermediate failed reports and the LCL project's earlier creation records. During this replacement, initial pad-angle/field mismatches and edge-touching lands were corrected; saved boards now have the intended horizontal lands, matching library geometry, and a small physical setback. The final zero-violation result uses the requested pad-only rule, not a broader global relaxation. Pre-replacement LCL Samtec reports/hashes remain labeled `samtec-*` for provenance; they do not describe the current SMA implementation.

## Reproduce and remaining work

With this project directory as the working directory, execute KiCad outside the sandbox:

```sh
kicad-cli sch erc --severity-all --format json -o generated/erc.json 'WsprryPi LPF-LCL.kicad_sch'
kicad-cli pcb drc --schematic-parity --refill-zones --save-board --severity-all --format json -o generated/drc.json 'WsprryPi LPF-LCL.kicad_pcb'
```

The [Adafruit product](https://www.adafruit.com/product/1865), [published drawing](https://cdn-shop.adafruit.com/product-files/1865/C2387-001_datasheet.pdf), and public-domain [Eagle library](https://github.com/adafruit/Adafruit-Eagle-Library) were checked. The 1.6 mm product selection matches the nominal saved stackup; actual slot/fabrication tolerances, solder access, and fit remain unverified. The preview model is illustrative repository-owned geometry, not supplier CAD.

Confirm fabrication acceptance of near-edge lands, connector/body clearance in the carrier/enclosure, and actual assembly fit. VNA response, launch impedance, harmonic rejection, amplifier loading, component heating, power handling, and RF performance remain unmeasured on the exact assembly/configuration. CAD checks do not establish those results.

Local Markdown links, source/export ignore behavior, and `git diff --check` were checked. Commit and publication status are tracked by Git.
