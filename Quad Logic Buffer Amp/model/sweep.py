"""Reproduce the TIS-1W reference comparison and 135.7 kHz–148 MHz sweep."""

import argparse
import csv
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

VDD = 5.0
RATIO = 2.0
COUPLING_F = 100e-9
COUPLING_ESL_H = 0.6e-9
WINDING_OHM = 0.2
EDGE_S = 0.85e-9
RING_HZ = 80e6
F_MIN, F_MAX = 135_700, 148_000_000

# Selected rows from Fair-Rite 2843001502.csv. MHz, single-turn Rs and Xs in ohms.
CORE = np.array([
    (1, .63412, 8.4349), (1.49, 2.2553, 12.897), (1.97, 4.7637, 16.356),
    (2.95, 9.904, 20.81), (4.96, 17.85, 25.87), (7.11, 24.022, 29.355),
    (10.2, 30.838, 33.247), (14, 37.925, 37.169), (20.1, 47.702, 41.626),
    (24.6, 53.96, 43.697), (30, 60.629, 45.252), (39.8, 70.351, 46.428),
    (50.6, 78.504, 46.308), (59.3, 83.547, 45.765), (69.6, 88.022, 45.018),
    (99.8, 95.741, 43.982), (127, 99.512, 44.803), (143, 101.11, 45.888),
    (182, 104.15, 49.624), (251, 108.3, 58.379), (345, 113.54, 72.852),
    (495, 123.69, 99.498), (710, 146.93, 143.64), (1020, 215.24, 222.85),
    (1520, 629.78, 213.08),
])

# Selected rows from Fair-Rite's 43-Material-publish.csv. MHz, mu-prime, mu-double-prime.
MATERIAL = np.array([
    (.1, 809.44, 7.7704), (.3, 808.55, 13.125), (.5, 812.48, 18.863),
    (.7, 830, 26), (.9, 840, 39.758), (1, 851.36, 48),
])

# Spectrum markers appear on guide pp. 5–6. Scope mVpp are before the
# -30 dB correction (pp. 8–9). Harmonics are visually read to about 1–2 dB.
TIS = (
    (1e6, 1.031467e6, 30.74, 618.84, -29, -10, 390),
    (10e6, 10.314667e6, 30.53, 531.52, -42, -10.5, 364),
    (30e6, 30.274667e6, 29.48, 522.56, -25, -15, None),
    (60e6, 60.088e6, 26.88, 503.76, -18, -21, 400),
)
BANDS = (
    ("2200m", 137500), ("630m", 475700), ("160m", 1838100), ("80m", 3570100),
    ("60m", 5288700), ("40m", 7040100), ("30m", 10140200), ("20m", 14097100),
    ("17m", 18106100), ("15m", 21096100), ("12m", 24926100), ("10m", 28126100),
    ("6m", 50294500), ("4m", 70092500), ("2m", 144490500),
)
LOG_CORE = np.log(CORE[:, 0])
LOG_MATERIAL = np.log(MATERIAL[:, 0])


@dataclass(frozen=True)
class Circuit:
    bridge_ohm: float
    leakage_h: float
    shunt_f: float
    skew_s: float
    core_scale: float = 1.0
    coupling_f: float = COUPLING_F


def magnetizing_impedance(hz):
    mhz = hz / 1e6
    log_mhz = np.log(mhz)
    low = mhz < 1
    resistance = np.interp(log_mhz, LOG_CORE, CORE[:, 1])
    reactance = np.interp(log_mhz, LOG_CORE, CORE[:, 2])
    resistance[low] *= mhz[low] * np.interp(log_mhz[low], LOG_MATERIAL, MATERIAL[:, 2]) / MATERIAL[-1, 2]
    reactance[low] *= mhz[low] * np.interp(log_mhz[low], LOG_MATERIAL, MATERIAL[:, 1]) / MATERIAL[-1, 1]
    return 4 * (resistance + 1j * reactance)


def harmonics(hz, circuit, orders, load=50.0):
    """Positive-frequency RMS scaling is applied after solving complex peak/2 coefficients."""
    freq = hz * orders
    s = 2j * np.pi * freq
    drive = (2 * VDD / (1j * np.pi * orders)) * (orders % 2)
    drive *= np.sinc(freq * EDGE_S) * np.cos(np.pi * freq * circuit.skew_s)

    load_z = 1 / (RATIO**2 / load + s * circuit.shunt_f)
    leakage_path = WINDING_OHM + s * circuit.leakage_h + load_z
    mag_z = circuit.core_scale * magnetizing_impedance(freq)
    transformer_z = 1 / (1 / mag_z + 1 / leakage_path)
    series_z = circuit.bridge_ohm + 1 / (s * circuit.coupling_f) + s * COUPLING_ESL_H
    current = drive / (series_z + transformer_z)
    winding_v = current * transformer_z
    output = RATIO * winding_v * load_z / leakage_path
    return output, current, drive


def watts_to_dbm(watts):
    return float(10 * np.log10(max(watts, 1e-30) * 1000))


def bisect(function, low, high):
    low_result = function(low)
    if low_result * function(high) > 0:
        raise ValueError("Calibration target is outside the parameter bracket")
    for _ in range(35):
        midpoint = (low + high) / 2
        if low_result * function(midpoint) > 0:
            low = midpoint
        else:
            high = midpoint
    return (low + high) / 2


def calibrate(skew_s):
    def trial(leakage_h):
        shunt_f = 1 / ((2 * np.pi * RING_HZ)**2 * leakage_h)
        template = Circuit(0, leakage_h, shunt_f, skew_s)
        _, freq, dbm, *_ = TIS[1]
        resistance = bisect(
            lambda ohm: watts_to_dbm(point_power(freq, replace(template, bridge_ohm=ohm))) - dbm,
            0.5, 5.0,
        )
        return replace(template, bridge_ohm=resistance)

    _, freq, dbm, *_ = TIS[-1]
    leakage = bisect(lambda h: watts_to_dbm(point_power(freq, trial(h))) - dbm, 13e-9, 80e-9)
    return trial(leakage)


def point_power(hz, circuit):
    output, _, _ = harmonics(hz, circuit, np.array([1]))
    return float(2 * abs(output[0])**2 / 50)


def evaluate(hz, circuit, load=50.0, harmonic_limit=4095):
    count = min(harmonic_limit, int(1.5e9 / hz))
    orders = np.arange(1, count + 1)
    output, current, drive = harmonics(hz, circuit, orders, load)
    power = 2 * abs(output)**2 / load
    return output, current, power, float(2 * np.vdot(current, drive).real / VDD)


def waveform(coefficients, samples=32768):
    spectrum = np.zeros(samples // 2 + 1, complex)
    spectrum[1:len(coefficients) + 1] = coefficients
    return np.fft.irfft(spectrum) * samples


def half_cycle_droop(wave):
    rises = np.flatnonzero((np.roll(wave, 1) < 0) & (wave >= 0))
    start = min(rises, key=lambda i: min(i, len(wave) - i))
    early, late = [wave[(start + round(p * len(wave))) % len(wave)] for p in (.05, .45)]
    return float(100 * (early - late) / early)


def write_csv(path, rows):
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        for row in rows:
            writer.writerow(f"{value:.8g}" if isinstance(value, float) else value for value in row)


def compare_bench(points_path, directory, circuit):
    """Compare recorded sensor-plane means with modeled unfiltered SMA power."""
    with points_path.open(newline="") as handle:
        points = list(csv.DictReader(handle))
    rows = [("band", "carrier_hz", "drive_ma", "status", "sensor_w",
             "model_sma_total_w", "sensor_minus_model_db")]
    for point in points:
        hz = int(point["carrier_hz"])
        measured_w = float(point["mean_W"])
        power = float(np.sum(evaluate(hz, circuit)[2]))
        delta_db = 10 * np.log10(measured_w / power) if point["status"] == "completed" else ""
        rows.append((point["frequency"], hz, int(point["drive_ma"]), point["status"],
                     measured_w, power, delta_db))
    write_csv(directory / "bench-comparison.csv", rows)


def run(directory, bench_points=None):
    directory.mkdir(parents=True, exist_ok=True)
    nominal = calibrate(2e-9)
    no_skew = calibrate(0)
    three_ns = calibrate(3e-9)
    null_at_2m = calibrate(0.5 / BANDS[-1][1])
    lf_low = replace(nominal, core_scale=.8, coupling_f=.95 * COUPLING_F)
    lf_high = replace(nominal, core_scale=1.2, coupling_f=1.05 * COUPLING_F)
    presets = [no_skew, three_ns, null_at_2m, lf_low, lf_high]
    print(nominal)
    for circuit in presets[:3]:
        print(circuit)

    freqs = np.unique(np.r_[np.geomspace(F_MIN, F_MAX, 1201), [f for _, f in BANDS], 1e6, 10e6, 30e6, 60e6, 100e6])
    sweep_header = (
        "frequency_hz", "fundamental_w", "total_w", "h3_dbc", "primary_rms_a",
        "rf_source_power_w", "no_skew_fundamental_w", "3ns_skew_fundamental_w",
        "2m_null_case_fundamental_w", "lf_low_fundamental_w", "lf_high_fundamental_w",
    )
    rows = {}
    for hz in freqs:
        _, current, power, rf_current = evaluate(hz, nominal)
        primary_rms = np.sqrt(2 * np.sum(abs(current)**2))
        rows[hz] = (hz, power[0], np.sum(power), 10 * np.log10(power[2] / power[0]),
                    primary_rms, VDD * rf_current, *(point_power(hz, case) for case in presets))
    write_csv(directory / "sweep.csv", [sweep_header, *rows.values()])
    write_csv(directory / "bands.csv", [("band", *sweep_header), *((band, *rows[hz]) for band, hz in BANDS)])

    # Map the source's net real RF power to an equivalent rail current. The
    # remaining no-load current at 10 MHz provides one empirical overhead term.
    overhead_a_per_hz = (0.065 - evaluate(10e6, nominal, np.inf)[3]) / 10e6
    comparison = [("nominal_hz", "marker_hz", "tis_fundamental_dbm", "model_fundamental_dbm",
                   "tis_h2_dbc_approx", "tis_h3_dbc_approx", "model_h3_dbc",
                   "tis_scope_vpp", "model_vpp", "tis_usb_ma", "model_usb_ma")]
    for hz, marker, dbm, scope_mv, h2, h3, usb_ma in TIS:
        _, _, spectrum, _ = evaluate(marker, nominal)
        output, _, _, rf_current = evaluate(hz, nominal)
        comparison.append((hz, marker, dbm, watts_to_dbm(spectrum[0]), h2, h3,
                           10 * np.log10(spectrum[2] / spectrum[0]),
                           scope_mv * 10**(30 / 20) / 1000, np.ptp(waveform(output)),
                           usb_ma, 1000 * (rf_current + hz * overhead_a_per_hz)))
    write_csv(directory / "comparison.csv", comparison)
    if bench_points is not None:
        compare_bench(bench_points, directory, nominal)

    for load in (25.0, np.inf):
        output, _, _, rf_current = evaluate(10e6, nominal, load)
        print(f"10 MHz / {load:g} ohm: {np.ptp(waveform(output)):.2f} Vpp, "
              f"{1000 * (rf_current + 10e6 * overhead_a_per_hz):.1f} mA")
    output, _, _, _ = evaluate(1e6, nominal)
    print(f"1 MHz droop: {half_cycle_droop(waveform(output)):.1f}%")
    print(f"DC overhead: {1e9 * overhead_a_per_hz:.2f} mA/MHz")
    for col, name in ((1, "fundamental"), (2, "total power"), (4, "primary RMS"), (5, "bridge source power")):
        peak = max(rows.values(), key=lambda row: row[col])
        print(f"Peak {name}: {peak[col]:.5g} at {peak[0]:.7g} Hz")
    for hz in [137500, 475700, 1e6, 10e6, 60e6, 100e6, BANDS[-1][1]]:
        output, current, _, _ = evaluate(hz, nominal)
        print(f"{hz:g} Hz: {np.ptp(waveform(output)):.2f} Vpp; "
              f"{np.max(abs(waveform(current))):.3f} A peak primary")
    for hz in (F_MIN, 215_000, 475_700, 1e6, 10e6, 60e6, BANDS[-1][1], F_MAX):
        output, current, power, rf_current = evaluate(hz, nominal)
        finer_output, _, finer_power, finer_current = evaluate(hz, nominal, harmonic_limit=8191)
        assert abs(np.ptp(waveform(output)) - np.ptp(waveform(finer_output, 65536))) < 0.02
        assert abs(np.sum(power) - np.sum(finer_power)) < 1e-5
        assert abs(rf_current - finer_current) < 1e-5
        assert np.sum(power) <= VDD * rf_current
        assert np.isclose(np.mean(waveform(current)**2), 2 * np.sum(abs(current)**2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "generated/tis-1w")
    parser.add_argument("--bench-points", type=Path, help="HP 437B sealed report points.csv")
    args = parser.parse_args()
    run(args.output, args.bench_points)
