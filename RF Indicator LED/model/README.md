# RF indicator sensitivity and loading

The test fixture uses a sinusoidal Thévenin source with 50 Ω series resistance and a separate 50 Ω termination. Each detector shunts the termination. The generator setting in dBm is the power the termination would receive with the detector removed. The comparison includes each standalone branch separately, both branches on their shared RF_IN node, and the fitted 100 Ω R37 version of Paul's Rev 1 detector. Paul's board actually samples the transformer primary. This fixture measures the effect of moving that detector to the same 50 Ω port. [Standalone schematic](../RF%20Indicator%20LED.pdf) · [Rev 1 LED Control schematic](../../Quad%20Logic%20Buffer%20Amp/references/OneWatt%20v1-LED%20Control.pdf)

The transistor LED turn-on criterion is 100 µA average at steady state. The comparator criterion is a rising mean DET voltage of 97.06 mV (3.3 V × 10 kΩ / 340 kΩ), equivalent to an ideal push-pull comparator switching its 680 Ω LED branch fully on. The comparator model omits offset, hysteresis, input bias and output-stage dynamics. Its 100 nF envelope capacitor is included. The schematic's TLV7011 value is assumed. An open-drain comparator substituted into this source-driven LED circuit would require a different output connection. The standalone LEDs have no final selected part, and different LED colors and viewing conditions give different visible thresholds. [Project component status](../README.md) · [TI comparator datasheet](https://www.ti.com/lit/ds/symlink/tlv7011.pdf)

| Fixture | Onset at 1 / 10 / 60 MHz (dBm) | Load power lost at +10 dBm, 1 / 10 / 60 MHz |
|---|---|---|
| BAS70 comparator alone | 6.7 / 6.8 / 8.7 | 0.49% / 0.54% / 1.87% |
| BAT54S transistor alone | 2.3 / 2.5 / 6.3 | 11.80% / 12.70% / 24.10% |
| Paul's Rev 1 alone | 6.1 / 10.1 / 11.3 | 0.59% / 0.60% / 0.84% |
| Both standalone branches | Transistor LED 2.3 / 2.5 / 6.4, comparator LED 7.0 / 7.2 / 9.9 | 12.16% / 13.11% / 25.40% |

Loading compares the fundamental RF power delivered to the termination before and after attaching the detector at fixed generator drive. It includes the effects of reactive loading and nonlinear current. The load-power deficit cannot be treated as heat dissipated by the detector. The results file gives loss at turn-on and at 0 and +10 dBm. [Results CSV](detector-comparison.csv)

## Model and reproduction

The transient netlists follow both standalone input networks including D3 from DET to GND. Paul's detector model includes R37, C7, the negative clamp, R10, R36, Q3, R8, C34 and the blue LED on a stiff 5 V supply. The retained simulator uses nominal Diodes Incorporated models for the Schottky diodes, switching diode and NPN. The 1N4148W model stands in for the standalone 1N4148. LED models are illustrative, with approximately 1.9 V red and 2.7 V blue at 100 µA. All capacitors use nominal capacitance and 50 mΩ series resistance. Temperature is 27 °C. Board parasitics, package inductance, production spread, optical brightness, startup and short bursts are outside this steady-state study. [BAS70 model](https://www.diodes.com/spice/download/484/BAS70.spice.txt) · [1N4148W model](https://www.diodes.com/spice/download/1589/1N4148W.spice.txt)

Run the comparison from this directory with Python, NumPy, and the ngspice shared library. Save the manufacturer downloads as BAT54S.txt and MMBT3904.txt in a model directory and pass its path below. Use --library for a different ngspice installation. [BAT54S model](https://www.diodes.com/spice/download/431/BAT54S.spice.txt) · [MMBT3904 model](https://www.diodes.com/spice/download/2869/MMBT3904.spice.txt)

```sh
python3 compare_detectors.py --models /path/to/models --steps 320 --output detector-comparison.csv
```

The solver adjusts the initial capacitor voltages to balance charge over RF cycles before measuring LED current and the load voltage's fundamental Fourier component. Repeating the 15 reported onsets at 160 and 320 maximum-step subdivisions per cycle changed the onset by at most 0.016 dB and the fixed-drive losses by less than 0.0005 dB. These figures describe numerical repeatability. The assembled detector thresholds and loading have yet to be measured.
