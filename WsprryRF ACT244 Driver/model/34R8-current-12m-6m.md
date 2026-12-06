## Current PCB rerun on 12 m and 6 m

Board SHA-256 `395ff58e6830c887686b1319fc666ea4e0f858ba17d9478c8448375dbc6cc46a`. KiCad 10.0.6 board geometry, regulated 5.0 V at U1, original driver and winding models, and the existing WSPR/QRSS filter decks. The 116 retained cases on these two bands include the original resistor and capacitor corners, selected element mismatches and time-step checks. The four input-source threshold simulations used the current clock routing. The 12 m archive uses aligned switching. The 6 m archive includes aligned and source-dependent switching.

| Band | Compact-model cases | Minimum filtered mW | Maximum pin mA |
|---|---:|---:|---:|
| 12 m | 48 | 108.292 | 36.640 |
| 6 m | 68 | 105.903 | 38.226 |

The RF extraction retains 160 copper segments, including the capacitor ground stubs. The sweep combines series segments into 29 branches, distributes their capacitance between endpoints, and retains branch mutual inductance for coupled cases. The `full` rows are individual-segment cross-checks. The original nominal controls reproduce the corresponding archived powers and peaks. The frequencies, eight pin peaks, resistor values and capacitor totals appear in the CSV. The deck filenames inherit historical experiment labels. The component values inside each deck govern the simulation.

Geometry swaps use one aligned nominal case on each band. In `cause-xy`, x selects U1-to-array copper and y selects all remaining RF copper. In `raw-xy`, x selects the array-to-C1 tree and y selects the remaining RF copper. Each letter is `o` for earlier or `c` for current. Swaps omit mutual inductance across the swap boundary. The 6 m diagnostic uses the archived independent-trace case. The 12 m diagnostic retains mutual coupling within each group. These are modeled pin-current peaks including switching edges. Winding parasitics, ground pours and the supply network have not been characterized on hardware.

[Per-pin results](34R8-current-12m-6m.csv) · [Simulation decks and extracted geometry](34R8-current-12m-6m-decks.tar.xz)
