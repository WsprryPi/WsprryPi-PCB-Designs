# Dual Host testing

`results/erc.rpt` and `results/drc.rpt` record the KiCad checks on the consolidated project. The RF results, simulated-board checksum, and 1,056 archived ngspice decks describe the earlier board at commit `ca5c04e`. The case identifier in each results row names its archived deck. Two cases used smaller transient timesteps, recorded in `timestep-factors.json`.

To replay a case, use Python 3, NumPy 2 or newer, and a shared ngspice library. The script can use KiCad’s bundled library on macOS. Set `NGSPICE_LIBRARY` to select another installation. From the project directory, run the following command with the desired case ID. It prints simulated and recorded filtered power and all eight peak output currents.

```sh
python3 testing/replay.py 581da6a804bcc034c22b
```
