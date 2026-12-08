# ACT244_RF_Dual_Host project library

All symbols, footprints and 3D models used by the saved board are registered under ACT244_RF_Dual_Host. [Asset manifest](MANIFEST.json) · [KiCad library license](KICAD-LIBRARY-LICENSE.md)

U41 uses KiCad's Texas PW0020A copper pattern and its dimensionally matching TSSOP-20 model (4.4 × 6.5 mm, 0.65 mm pitch). D61 uses the local Comchip DFN0603 (0201) footprint and body model. D62 and D63 use the XINGLIGHT side-view footprint with pad 1 cathode and pad 2 anode. T51 uses the four-lead BN43-1502 footprint and [local binocular model](ACT244_RF_Dual_Host.3dshapes/Transformer_BN43-1502_Flat_4Lead.wrl).

## J41 power header

J41 is a hand-fit straight 1×2 header on 2.54 mm pitch. Pin 1 (square pad) accepts regulated +5 V and pin 2 is GND. The local ACT244_RF_Dual_Host library includes the connector symbol, footprint and STEP model.

## Adafruit 1865 SMA connectors

J42 and J51 use the local SMA_Adafruit_1865_EdgeLaunch footprint converted from the public-domain SMA_EDGELAUNCH package in [Adafruit's Eagle library](https://github.com/adafruit/Adafruit-Eagle-Library). Adafruit attribution and source URL are present in the footprint description and manifest. Copper dimensions and no-paste settings follow the package. Eagle signal P maps to pad 1; all four ground tabs map to pad 2. The footprint origin marks the board edge, with pad centres 2.032 mm inward. Added front and back courtyards cover the connector envelope and lands.

The local STEP model is original project geometry under the MIT license, based on the [C2387-001 envelope drawing](https://cdn-shop.adafruit.com/product-files/1865/C2387-001_datasheet.pdf). It illustrates the body and contacts with a slot for a nominal 1.57 mm board. Threads and internal RF geometry are omitted. Actual fit and RF behaviour are unmeasured. The [connector notes](../../Logic%20RF%20Driver/CONNECTORS.md) describe the local copper-to-edge rule.
