"""Periodic steady-state RF detector comparison. Requires NumPy and libngspice."""
import argparse
import csv
import ctypes as ct
from pathlib import Path

import numpy as np

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--library", default="/Applications/KiCad/KiCad.app/Contents/Frameworks/libngspice.0.dylib")
parser.add_argument("--models", type=Path, required=True, help="Directory containing BAT54S.txt and MMBT3904.txt from Diodes Inc.")
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--steps", type=int, default=160)
parser.add_argument("--mhz", type=int, nargs="+", default=[1, 10, 60])
args = parser.parse_args()
lib = ct.CDLL(args.library)
logs = []
callback_type = ct.CFUNCTYPE(ct.c_int, ct.c_char_p, ct.c_int, ct.c_void_p)
callback = callback_type(lambda line, *_: logs.append(line.decode()) or 0)
lib.ngSpice_Init.argtypes = [ct.c_void_p] * 7
lib.ngSpice_Init(callback, None, None, None, None, None, None)
lib.ngSpice_Circ.argtypes = [ct.POINTER(ct.c_char_p)]
lib.ngSpice_Command.argtypes = [ct.c_char_p]


class Vector(ct.Structure):
    _fields_ = [("name", ct.c_char_p), ("type", ct.c_int), ("flags", ct.c_short),
                ("real", ct.POINTER(ct.c_double)), ("complex", ct.c_void_p), ("length", ct.c_int)]


lib.ngGet_Vec_Info.argtypes = [ct.c_char_p]
lib.ngGet_Vec_Info.restype = ct.POINTER(Vector)


def vector(name):
    v = lib.ngGet_Vec_Info(name.encode()).contents
    return np.ctypeslib.as_array(v.real, shape=(v.length,)).copy()


models = []
for part in ("BAT54S", "MMBT3904"):
    models.extend((args.models / (part + ".txt")).read_text().splitlines())

# Diodes Inc. nominal models from their BAS70 and 1N4148W SPICE downloads.
models += [
    ".model bas70 D(Is=99.5p Rs=.600 Bv=70 Ibv=10u Cjo=2p M=.333 N=1.70 Tt=7.20n)",
    ".model switching D(Is=10.4n Rs=51.5m Bv=75 Ibv=1u Cjo=2p M=.333 N=2.07 Tt=5.76n)",
    ".model red D(Is=1e-20 N=2 Rs=5)", ".model blue D(Is=1e-27 N=2 Rs=5)",
]


def simulate(kind, frequency, dbm, initial, cycles=12):
    period = 1 / frequency
    amplitude = np.sqrt(8 * 50 * 1e-3 * 10 ** (dbm / 10))
    lines = ["Detector comparison", f"Vs src 0 sin(0 {amplitude} {frequency})",
             "Rs src tap 50", "Rl tap 0 50", *models]
    caps = []

    def capacitor(name, left, right, value):
        lines.extend([f"Resr{name} {left} n{name} .05",
                      f"C{name} n{name} {right} {value} IC={initial[len(caps)]}"])
        caps.append(("n"+name, right, float(value[:-1])*1e-9))

    if kind in ("comparator", "both"):
        capacitor("2", "tap", "ac", "10n")
        lines += ["R3 ac a 1k", "R5 a 0 10k", "D1 a det bas70", "D3 det 0 switching", "R6 det 0 100k"]
        capacitor("3", "det", "0", "100n")
    if kind in ("transistor", "both"):
        lines += ["R8 tap pickup 100", "Dlow 0 com DI_BAT54S", "Dhigh com base DI_BAT54S",
                  "R9 base 0 1meg", "Q1 col base 0 DI_MMBT3904", "Vrail rail 0 3.3",
                  "R7 rail led 680", "Dled led col red"]
        capacitor("4", "pickup", "com", "10n")
        capacitor("5", "base", "0", "10n")
    if kind == "paul":
        lines += ["R37 tap pickup 100", "D3 0 clamp switching", "R10 clamp 0 100k",
                  "R36 clamp base 10k", "Q3 col base 0 DI_MMBT3904", "Vrail rail 0 5",
                  "Dled rail led blue", "R8 led col 10k"]
        capacitor("7", "pickup", "clamp", "100n")
        capacitor("34", "col", "0", "100n")
    lines += [".temp 27", ".options method=gear reltol=1e-5 abstol=1e-12 itl4=120",
              f".tran {period/args.steps} {cycles*period} 0 {period/args.steps} uic", ".end"]
    deck = (ct.c_char_p * (len(lines) + 1))(*[s.encode() for s in lines], None)
    lib.ngSpice_Command(b"destroy all")
    lib.ngSpice_Command(b"remcirc")
    logs.clear()
    lib.ngSpice_Circ(deck)
    lib.ngSpice_Command(b"run")
    time = vector("time")
    if time[-1] < (cycles-1e-5) * period:
        raise RuntimeError(logs[-20:])
    if cycles != 12:
        return np.array([vector(left)[-1] - (vector(right)[-1] if right != "0" else 0) for left, right, _ in caps])
    grid = np.r_[8*period, time[(time > 8*period) & (time < 12*period)], 12*period]
    mean = lambda x: np.trapezoid(x, grid) / (4*period)
    sample = lambda name: np.interp(grid, time, vector(name))
    tap = sample("tap")
    # Fourier extraction keeps DC and harmonics out of delivered power.
    fundamental = 2 * abs(mean(tap * np.exp(-2j*np.pi*frequency*grid)))
    power = fundamental**2 / 100
    loss = dbm - 10*np.log10(power*1000)
    # Measure slow-state drift at matching RF phases, averaged over a full cycle.
    phase = period * np.arange(64) / 64
    def drift(node):
        if node == "0":
            return 0.
        v = vector(node)
        return np.mean(np.interp(11*period+phase, time, v) - np.interp(7*period+phase, time, v))
    residual = np.array([value*(drift(left)-drift(right))/(4*period) for left, right, value in caps])
    metrics = {"loss_dB": loss, "load_mW": 1000*power}
    if kind in ("comparator", "both"):
        metrics["det_V"] = mean(sample("det"))
    if kind != "comparator":
        metrics["led_mA"] = -1000*mean(sample("vrail#branch"))
    return residual, metrics


class Solver:
    def __init__(self, kind, frequency):
        self.kind, self.frequency = kind, frequency
        self.states = {}

    def solve(self, dbm):
        start = {"comparator": [0, .1], "transistor": [-.1, .45],
                 "paul": [-.1, 2.3], "both": [0, .1, -.1, .45]}
        state = np.array(start[self.kind], dtype=float)
        if self.states:
            state = self.states[min(self.states, key=lambda d: abs(d-dbm))].copy()
        run = lambda x: simulate(self.kind, self.frequency, dbm, x)
        for _ in range(75):
            res, metrics = run(state)
            norm = np.max(np.abs(res))
            if norm < 2e-9:
                self.states[dbm] = state
                return metrics
            delta = .001
            jac = np.column_stack([(run(state + unit*delta)[0]-res)/delta for unit in np.eye(len(state))])
            update = np.linalg.solve(jac, -res)
            for scale in (1, .5, .25, .125, .0625, .03125, .015625, .0078125):
                trial = state + scale * update / max(1., np.max(np.abs(update)))
                if np.max(np.abs(run(trial)[0])) < norm:
                    state = trial
                    break
            else:
                if norm < 3e-8:
                    self.states[dbm] = state
                    return metrics
                state = simulate(self.kind, self.frequency, dbm, state, cycles=150)
        raise RuntimeError(("Charge balance did not converge", self.kind, self.frequency, dbm, res))


def threshold(solver, metric, target):
    lo, hi = 0., 0.
    while solver.solve(lo)[metric] >= target:
        lo -= 2
        assert lo > -40
    hi = lo + 2
    while solver.solve(hi)[metric] < target:
        lo, hi = hi, hi + 2
        assert hi < 26
    while hi-lo > .015:
        mid = (lo+hi)/2
        if solver.solve(mid)[metric] >= target:
            hi = mid
        else:
            lo = mid
    return hi


with args.output.open("w", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(["circuit", "MHz", "indicator", "turn_on_dBm", "loss_at_turn_on_dB", "loss_0dBm_dB", "loss_10dBm_dB"])
    for mhz in args.mhz:
        frequency = mhz * 1e6
        for kind in ("comparator", "transistor", "paul", "both"):
            solver = Solver(kind, frequency)
            loss0 = solver.solve(0)["loss_dB"]
            for drive in (2, 4, 6, 8, 10):
                loss10 = solver.solve(drive)["loss_dB"]
            for channel in (("comparator", "transistor") if kind == "both" else (kind,)):
                metric, target = ("det_V", 3.3/34) if channel == "comparator" else ("led_mA", .1)
                onset = threshold(solver, metric, target)
                row = [kind, frequency/1e6, channel, onset, solver.solve(onset)["loss_dB"], loss0, loss10]
                writer.writerow(row)
                output.flush()
                print(row, flush=True)
