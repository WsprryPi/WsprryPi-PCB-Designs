"""Sweep the BN43-1502 3:6 winding and coupling capacitor near 2200 m."""

import argparse
from dataclasses import dataclass, replace
from functools import cache
from itertools import product
from pathlib import Path

import numpy as np

from sweep import VDD, bisect, calibrate, harmonics, waveform, write_csv

CARRIER_HZ = 137_500
LF_WINDOW_HZ = (135_700, CARRIER_HZ, 137_800)
LOAD_OHM = 50.0
PINS_PER_LEG = 16
PIN_SCREEN_MA = 24.0
# 3:6 instead of 2:4 on the same core, with the same 1:2 transformation.
TURNS_SCALE = (3 / 2)**2
# Nominal minimum-loss 2200 m values from WsprryPi LPF-LCL, in signal order.
LPF_VALUES = (117.50802969275307e-6, 24.022666507032442e-9, 165.17663044124004e-6,
              24.022666507032442e-9, 117.50802969275307e-6)
NOMINAL_Q = 100
CANDIDATES_NF = (10, 27, 33, 39, 47, 56, 62, 68, 75, 82, 100, 180, 390, 1000)
# Third-order 1 dB Chebyshev, with its positive reflection zero at 137.5 kHz.
TEE_VALUES = (101.4241e-6, 19.93009e-9, 101.4241e-6)
PI_VALUES = (TEE_VALUES[0] / LOAD_OHM**2, TEE_VALUES[1] * LOAD_OHM**2,
             TEE_VALUES[2] / LOAD_OHM**2)


@dataclass(frozen=True)
class Response:
    fundamental_w: float
    total_w: float
    bridge_rms_a: float
    bridge_peak_a: float
    bridge_fundamental_rms_a: float
    source_w: float

    @property
    def peak_ma_per_pin(self):
        return self.bridge_peak_a * 1000 / PINS_PER_LEG


@cache
def filter_load(hz, count, q, coil_scale, shunt_scale, values=LPF_VALUES, inductor_first=True):
    """Secondary input impedance and loaded voltage transfer of the LPF."""
    s = 2j * np.pi * hz * np.arange(1, count + 1)
    impedance = LOAD_OHM
    transfer = 1.0
    for index, value in reversed(list(enumerate(values))):
        if (index % 2 == 0) == inductor_first:
            before = impedance + value * coil_scale * (s + abs(s) / q)
            transfer = transfer * impedance / before
        else:
            before = 1 / (1 / impedance + s * value * shunt_scale)
        impedance = before
    return impedance, transfer


def measure(hz, circuit, q=None, coil_scale=1.0, shunt_scale=1.0,
            harmonic_limit=4095, samples=32768, *, filter_values=LPF_VALUES, inductor_first=True):
    count = min(harmonic_limit, int(1.5e9 / hz))
    orders = np.arange(1, count + 1)
    load, transfer = (LOAD_OHM, 1.0) if q is None else filter_load(
        hz, count, q, coil_scale, shunt_scale, filter_values, inductor_first,
    )
    voltage, current, drive = harmonics(hz, circuit, orders, load)
    power = 2 * abs(voltage * transfer)**2 / LOAD_OHM
    return Response(
        float(power[0]), float(np.sum(power)), float(np.sqrt(2 * np.sum(abs(current)**2))),
        float(np.max(abs(waveform(current, samples)))),
        float(np.sqrt(2) * abs(current[0])), float(2 * np.vdot(current, drive).real),
    )


def print_nominal_checks(raw_curve, filter_curve):
    for name, curve in (("direct 50 Ω", raw_curve), ("L-first LPF", filter_curve)):
        cap, minimum = min(curve, key=lambda pair: pair[1].bridge_peak_a)
        print(f"{name} minimum full-mode current: {minimum.bridge_peak_a:.3f} A peak at {cap:.2f} nF")
        limited = [(cap, m) for cap, m in curve if m.peak_ma_per_pin <= PIN_SCREEN_MA]
        if limited:
            cap, best = max(limited, key=lambda pair: pair[1].fundamental_w)
            print(f"{name} nominal full-mode optimum under screen: {cap:.2f} nF, "
                  f"{1000 * best.fundamental_w:.1f} mW, {best.peak_ma_per_pin:.2f} mA/pin")


def voltage_independent_limit(response):
    # For any periodic current bounded by Ipeak, the largest possible fundamental
    # RMS component is (2 sqrt(2)/pi) Ipeak, attained by a square wave.
    bridge_limit_a = PIN_SCREEN_MA / 1000 * PINS_PER_LEG
    fundamental_ratio = response.bridge_fundamental_rms_a / np.sqrt(response.fundamental_w)
    maximum_fundamental_a = 2 * np.sqrt(2) / np.pi * bridge_limit_a
    return fundamental_ratio, (maximum_fundamental_a / fundamental_ratio)**2


def compare_filter_topologies(directory, circuit, cap_values):
    target = measure(CARRIER_HZ, replace(circuit, coupling_f=56e-9), NOMINAL_Q).fundamental_w / 4
    rows = [("filter", "cap_nf", "equal_output_point", "reduced_fundamental_w",
             "reduced_bridge_rms_a", "reduced_peak_ma_per_pin", "reduced_peak_ma_per_pin_25th")]
    for label, values, inductor_first in (("5pole_L_first", LPF_VALUES, True),
                                         ("3pole_LCL", TEE_VALUES, True),
                                         ("3pole_CLC", PI_VALUES, False)):
        def response(nf, harmonic_limit=4095):
            return measure(CARRIER_HZ, replace(circuit, coupling_f=nf * 1e-9), NOMINAL_Q,
                           harmonic_limit=harmonic_limit, filter_values=values,
                           inductor_first=inductor_first)

        equal_nf = bisect(lambda nf: response(nf, 1).fundamental_w / 4 - target, 40, 65)
        z_in, _ = filter_load(CARRIER_HZ, 3, NOMINAL_Q, 1, 1, values, inductor_first)
        block = []
        for nf in np.unique(np.r_[cap_values, equal_nf]):
            result = response(nf)
            low_order = response(nf, 25)
            block.append((label, nf, nf == equal_nf, result.fundamental_w / 4,
                          result.bridge_rms_a / 2, result.peak_ma_per_pin / 2,
                          low_order.peak_ma_per_pin / 2))
        rows.extend(block)
        equal = next(row for row in block if row[2])
        print(f"{label} at {1000 * target:.1f} mW: {equal_nf:.2f} nF, "
              f"{equal[4]:.3f} A RMS, {equal[5]:.1f} mA peak/pin, "
              f"{equal[6]:.1f} mA peak/pin through H25, Z_in at H3 = {z_in[2]:.2f} Ω")
        needed, _ = voltage_independent_limit(response(equal_nf, 1))
        print(f"  Current for 1 W: {needed:.3f} A RMS at the fundamental; "
              f"lowest modeled quarter-power peak: {min(row[5] for row in block):.1f} mA/pin")
    write_csv(directory / "filter-topologies.csv", rows)


def run(directory):
    directory.mkdir(parents=True, exist_ok=True)
    base = calibrate(2e-9)
    rewound = replace(base, core_scale=TURNS_SCALE, leakage_h=base.leakage_h * TURNS_SCALE)
    cap_values = np.unique(np.r_[np.geomspace(10, 10000, 601), CANDIDATES_NF])
    raw_curve = []
    filter_curve = []
    rows = [("cap_nf", "load_case", "full_fundamental_w", "full_total_w", "full_bridge_rms_a",
             "full_bridge_peak_a", "full_peak_ma_per_pin", "full_bridge_fundamental_rms_a",
             "full_equivalent_source_w", "reduced_fundamental_w", "reduced_peak_ma_per_pin")]
    for label, q, curve in (("50_ohm", None, raw_curve), ("lpf", NOMINAL_Q, filter_curve)):
        for nf in cap_values:
            circuit = replace(rewound, coupling_f=nf * 1e-9)
            m = measure(CARRIER_HZ, circuit, q)
            curve.append((nf, m))
            rows.append((nf, label, m.fundamental_w, m.total_w, m.bridge_rms_a,
                         m.bridge_peak_a, m.peak_ma_per_pin, m.bridge_fundamental_rms_a,
                         m.source_w, m.fundamental_w / 4, m.peak_ma_per_pin / 2))
    write_csv(directory / "capacitance.csv", rows)
    print_nominal_checks(raw_curve, filter_curve)

    original = measure(CARRIER_HZ, base)
    print(f"2:4 baseline at 100 nF into 50 Ω: {original.fundamental_w:.3f} W, "
          f"{original.bridge_rms_a:.3f} A RMS, {original.bridge_peak_a:.3f} A peak")
    for label, q in (("direct 50 Ω", None), ("L-first LPF", NOMINAL_Q)):
        m = measure(CARRIER_HZ, rewound, q)
        amps_for_one_watt, upper_bound_w = voltage_independent_limit(m)
        print(f"{label} at 100 nF: {m.fundamental_w:.3f} W, {m.bridge_rms_a:.3f} A RMS, "
              f"{m.bridge_peak_a:.3f} A peak")
        print(f"  Fundamental bridge current for 1 W: {amps_for_one_watt:.3f} A RMS; "
              f"output upper bound at peak-current limit: {upper_bound_w:.3f} W")

    # Deterministic sensitivity grid. The scales are assumptions for exploration,
    # rather than guaranteed tolerances for the wound core or assembled board.
    cases = list(product(LF_WINDOW_HZ, (.8, .9, 1, 1.1, 1.2), (.95, 1, 1.05),
                         (1, TURNS_SCALE), (50, NOMINAL_Q), (.95, 1, 1.05), (.95, 1, 1.05)))
    corners = [("cap_nf", "frequency_hz", "magnetizing_scale", "coupling_cap_scale",
                "leakage_scale", "filter_q", "filter_l_scale", "filter_c_scale",
                "reduced_fundamental_w", "reduced_peak_ma_per_pin")]
    summary = [("cap_nf", "reduced_nominal_fundamental_w", "reduced_nominal_peak_ma_per_pin",
                "reduced_min_fundamental_w", "reduced_max_fundamental_w",
                "reduced_max_peak_ma_per_pin")]
    for nf in CANDIDATES_NF:
        nominal = measure(CARRIER_HZ, replace(rewound, coupling_f=nf * 1e-9), NOMINAL_Q)
        results = []
        for case in cases:
            hz, magnetic, cap, leakage, q, coils, shunts = case
            circuit = replace(rewound, core_scale=TURNS_SCALE * magnetic,
                              coupling_f=nf * 1e-9 * cap, leakage_h=base.leakage_h * leakage)
            m = measure(hz, circuit, q, coils, shunts)
            row = (nf, *case, m.fundamental_w / 4, m.peak_ma_per_pin / 2)
            results.append(row)
        corners.extend(results)
        powers = [row[-2] for row in results]
        peak = max(row[-1] for row in results)
        summary.append((nf, nominal.fundamental_w / 4, nominal.peak_ma_per_pin / 2,
                        min(powers), max(powers), peak))
    write_csv(directory / "filtered-sensitivity.csv", corners)
    write_csv(directory / "filtered-summary.csv", summary)

    freq_rows = [("cap_nf", "frequency_hz", "load_case", "full_fundamental_w",
                  "full_bridge_peak_a", "full_peak_ma_per_pin")]
    frequencies = np.unique(np.r_[np.geomspace(100e3, 1e6, 801), LF_WINDOW_HZ, 475_700])
    for nf, q in ((56, NOMINAL_Q), (62, NOMINAL_Q), (68, NOMINAL_Q),
                  (100, None), (180, None), (330, None), (1000, None)):
        circuit = replace(rewound, coupling_f=nf * 1e-9)
        label = "lpf" if q else "50_ohm"
        series = [(hz, measure(hz, circuit, q)) for hz in frequencies]
        freq_rows.extend((nf, hz, label, m.fundamental_w, m.bridge_peak_a, m.peak_ma_per_pin)
                         for hz, m in series)
        hz, maximum = max(series, key=lambda pair: pair[1].bridge_peak_a)
        print(f"{nf} nF {label}, 100 kHz–1 MHz: max full-mode peak {maximum.bridge_peak_a:.3f} A "
              f"at {hz / 1000:.2f} kHz")
    write_csv(directory / "frequency-check.csv", freq_rows)
    compare_filter_topologies(directory, rewound, cap_values)

    for nf, q in ((10, None), (33, NOMINAL_Q), (56, NOMINAL_Q), (68, NOMINAL_Q),
                  (100, None), (180, NOMINAL_Q), (1000, None)):
        circuit = replace(rewound, coupling_f=nf * 1e-9)
        coarse = measure(CARRIER_HZ, circuit, q)
        fine = measure(CARRIER_HZ, circuit, q, harmonic_limit=8191, samples=65536)
        assert abs(coarse.bridge_peak_a - fine.bridge_peak_a) < 5e-3
        assert abs(coarse.fundamental_w - fine.fundamental_w) < 1e-12
        assert 0 < fine.fundamental_w <= fine.total_w <= fine.source_w <= VDD * fine.bridge_rms_a
        assert fine.bridge_fundamental_rms_a <= fine.bridge_rms_a <= fine.bridge_peak_a


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "generated/lf-3-6")
    run(parser.parse_args().output)
