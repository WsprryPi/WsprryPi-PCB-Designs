# KiCad Libraries License

The KiCad libraries are licensed under the [Creative Commons CC-BY-SA 4.0 License](https://creativecommons.org/licenses/by-sa/4.0/), with the following exception:

> To the extent that the creation of electronic designs that use "Licensed Material" can be considered to be "Adapted Material", then the copyright holder waives article 3 of the license with respect to these designs and any generated files which use data provided as part of the "Licensed Material".

Read more about [KiCad library licensing](https://www.kicad.org/libraries/license/).

Use of KiCad library data in a project does not by itself require the design or generated design files to be licensed under CC-BY-SA 4.0. Redistribution of KiCad libraries or parts of those libraries, including modified copies, remains subject to the same license and attribution requirements.

The KiCad libraries are provided in the hope that they will be useful, but without warranty of any kind, express or implied.

The SKRTLBE010 footprint adapts the KiCad 10.0.6 Button_Switch_SMD footprint SW_Push_1P1T-MP_NO_Horizontal_Alps_SKRTLAE010 by removing its guide holes and substituting a local housing model for the bossless SKRTLBE010. Original footprint copyright belongs to the KiCad Library Contributors under the terms above.

The dual-host symbol library contains the transmitter’s 12 standard symbol definitions from the Connector, Device, Switch, and power libraries supplied with KiCad 10.0.6. The consolidated library includes the original 14 KiCad footprint masters with model paths adapted for this project. The 12 STEP models supplied with those footprints are unmodified copies from that installation, with their embedded attribution intact. Copyright belongs to the KiCad Library Contributors and the authors identified in the files. The sources are the [KiCad symbols](https://gitlab.com/kicad/libraries/kicad-symbols), [footprints](https://gitlab.com/kicad/libraries/kicad-footprints), and [3D models](https://gitlab.com/kicad/libraries/kicad-packages3D).

The TAJB476K010RNJ symbol adapts KiCad’s polarized capacitor symbol with AVX part fields. The AVX-B footprint and model use KiCad’s EIA 3528-21 Kemet-B package geometry.

Q11 uses the KiCad Package_TO_SOT_SMD SOT-23 footprint and STEP model. The project RF symbol assigns gate, source, and drain to pads 1, 2, and 3 per the [onsemi MMBF170LT1G datasheet](https://www.onsemi.com/pdf/datasheet/mmbf170lt1-d.pdf).

## Pico shield socket 3D model

J12 carries the Pico electrical pads and two instances of the generic 1×20 socket model. Check actual lead length and mated height on the selected sockets.

Copyright (C) 2024, KiCAD, as recorded in the STEP file's preserved license notice. The model is provided under [CC BY-SA 4.0 with the KiCad library exception](https://www.kicad.org/libraries/license/). The repository MIT license does not replace these third-party terms. The upstream asset is [PinSocket_1x20_P2.54mm_Vertical.step](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Connector_PinSocket_2.54mm.3dshapes/PinSocket_1x20_P2.54mm_Vertical.step).

## Raspberry Pi HAT socket 3D model

J11 carries the electrical pads. A separate board-only footprint positions the 2×20 socket model on the Pi face.

Copyright KiCad Library Contributors. The model is provided under [CC BY-SA 4.0 with the KiCad library exception](https://www.kicad.org/libraries/license/). The repository MIT license does not replace these third-party terms.
