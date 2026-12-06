# Tight resistor-array candidate on 12 m and 6 m

Source PCB SHA-256 `82b3ee0bf388a4b298200b8ddb091eb413e7bfcb7eb7e03fc2a331585e9c3246`. This is a model-only placement and routing candidate. The geometry archive contains the XY endpoints, widths and electrical extraction for the proposed branches. Rotate both banks 180 degrees and center them on x = 130.445 mm. Their U1-facing pad rows are at y = 96.95 and 106.11 mm. Direct 0.20 mm traces span 1.727–1.988 mm. Each balanced tree path measures 15.2491 mm from an array output to C1.

The C1-to-T1 primary connection uses the 11 original archived trace segments, totaling 14.95 nH before mutual coupling. The model retains coupling within the earlier route and within the candidate geometry, and omits mutual coupling between those two sets. Physically fitting the earlier route to these endpoints and checking clearances remains open. The present C7/C8 branches, their ground vias and the T1-to-J3 route are included. The clock threshold model uses the saved clock traces and R1 without a detector load. No LED or detector footprints are included.

At 5.0 V, each pin drives an isolated 34.8 Ω ±1% resistor. The 120 µH, 2:3 winding and existing L-C-L filter use the retained simulation models. The archive covers 48 earlier 12 m and 68 earlier 6 m cases at four WSPR/QRSS frequencies per band. Additional cases swap the capacitor extremes and screen each of the eight resistors at the low limit with the other seven high. These are selected corners and mismatch cases. They do not cover every simultaneous component, winding or driver variation. The numbers below include individual-segment cross-checks.

| Band | Simulations | Lowest filtered mW | Frequency Hz | Highest pin mA | U1 pin | Frequency Hz |
|---|---:|---:|---:|---:|---:|---:|
| 12 m | 76 | 105.6622 | 24925800 | 23.5214 | 3 | 24926000 |
| 6 m | 92 | 100.5538 | 50294300 | 23.2476 | 5 | 50294400 |

[Per-pin results](tight-arrays-earlier-primary-12m-6m.csv) · [SPICE decks and candidate geometry](tight-arrays-earlier-primary-12m-6m-decks.tar.xz)
