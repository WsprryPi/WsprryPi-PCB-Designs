"""Place the top 5th-order Chebyshev transmission maximum over WSPR/QRSS.

Uses the source workbook's B/C frequency windows through model_lpf; no edits
to the workbook or CAD. Python standard library only.
"""
import csv
import hashlib
import json
import math
import re
from decimal import Decimal

from model_lpf import E24, HERE, REFERENCE, Z0, cap_pair, eng, network, prototype, workbook_rows

TOP_ZERO = math.cos(math.pi/10)
# Micrometals nominal inductance factors. Datasheets are linked in MINIMUM-LOSS.md.
CORE_AL_NH = {"T37-2": 4.0, "T37-3": 12.0, "T37-6": 3.0, "T37-17": 1.5, "T25-17": 1.2}


def nearest_e24_inductance(target_H):
    decade = 10 ** (math.floor(math.log10(target_H)) - 1)
    return min((value * decade for value in (*E24, 100)), key=lambda value: abs(value - target_H))


def frequency_window(text):
    """Workbook forms: center kHz +/- width Hz, or low - high kHz."""
    text = text.replace(",", "").strip()
    match = re.fullmatch(r"([\d.]+)\s*(kHz|MHz)\s*\+/-\s*([\d.]+)\s*Hz", text)
    if match:
        center = float(match[1]) * {"kHz": 1e3, "MHz": 1e6}[match[2]]
        halfwidth = float(match[3])
        return center-halfwidth, center+halfwidth
    match = re.fullmatch(r"([\d.]+)\s*-\s*([\d.]+)\s*(kHz|MHz)", text)
    if match:
        scale = {"kHz": 1e3, "MHz": 1e6}[match[3]]
        return float(match[1])*scale, float(match[2])*scale
    raise ValueError(f"Unrecognized frequency window: {text!r}")


def sample_window(values, window, harmonic=1, q=None):
    lo, hi = window
    losses = [network(values, "L", (lo+(hi-lo)*i/200)*harmonic, q)[0]
              for i in range(201)]
    return {"minimum_dB": min(losses), "maximum_dB": max(losses)}


def main():
    rows = []
    exact_zero_error = 0
    impedance_error = 0
    analytic_error = 0
    for source in workbook_rows():
        windows = {mode: frequency_window(source[col]) for mode, col in
                   (("WSPR", "B"), ("QRSS", "C")) if source.get(col)}
        envelope = [min(w[0] for w in windows.values()), max(w[1] for w in windows.values())]
        f0 = sum(envelope)/2
        fp = f0/TOP_ZERO
        edge = [g*Z0/(2*math.pi*f0) if i % 2 == 0 else g/(Z0*2*math.pi*f0)
                for i, g in enumerate(prototype(5, 1))]
        tuned = [v*TOP_ZERO for v in edge]
        pair = cap_pair(tuned[1])
        rounded = tuned.copy()
        rounded[1] = rounded[3] = sum(pair)
        attenuation = lambda values, q=None: [network(values, "L", f0*n, q)[0]
                                             for n in (1, 2, 3, 4, 5)]
        exact_zero_error = max(exact_zero_error, abs(attenuation(tuned)[0]))
        impedance_error = max(impedance_error, abs(network(tuned, "L", f0)[3]-Z0))
        assert network(tuned, "L", f0*.999)[0] > 1e-6
        assert network(tuned, "L", f0*1.001)[0] > 1e-6
        for n, loss in enumerate(attenuation(tuned), 1):
            x = n*TOP_ZERO
            t = math.cos(5*math.acos(x)) if x <= 1 else math.cosh(5*math.acosh(x))
            expected = 10*math.log10(1+(10**.1-1)*t*t)
            analytic_error = max(analytic_error, abs(expected-loss))
        rows.append({
            "band": source["A"], "source_frequency_text": {mode: source[col] for mode, col in
                (("WSPR", "B"), ("QRSS", "C")) if source.get(col)},
            "mode_windows_Hz": windows, "combined_envelope_Hz": envelope,
            "target_minimum_Hz": f0, "ripple_edge_Hz": fp,
            "edge_design_SI": edge, "minimum_design_SI": tuned,
            "rounded_cap_design_SI": rounded, "cap_pair_F": pair,
            "edge_attenuation_dB_f0_2f0_3f0_4f0_5f0": attenuation(edge),
            "minimum_attenuation_dB_f0_2f0_3f0_4f0_5f0": attenuation(tuned),
            "rounded_attenuation_dB_f0_2f0_3f0_4f0_5f0": attenuation(rounded),
            "exact_modes": {mode: {"fundamental": sample_window(tuned, window),
                                  "second_harmonic": sample_window(tuned, window, 2),
                                  "third_harmonic": sample_window(tuned, window, 3)}
                            for mode, window in windows.items()},
            "rounded_modes": {mode: sample_window(rounded, window) for mode, window in windows.items()},
            "Q_sensitivity": {str(q): {"edge_fundamental_dB": attenuation(edge, q)[0],
                                        "minimum_fundamental_dB": attenuation(tuned, q)[0],
                                        "minimum_mode_windows": {mode: sample_window(tuned, window, q=q)
                                                                 for mode, window in windows.items()}}
                              for q in (50, 100)},
            "common_LC_scaling_sensitivity": {str(scale): attenuation([v*scale for v in tuned])[0]
                                             for scale in (.95, .98, .99, 1.01, 1.02, 1.05)}
        })
    assert len(rows) == 15 and sum("QRSS" in r["mode_windows_Hz"] for r in rows) == 13
    assert frequency_window("475.700 kHz +/- 100 Hz") == (475600, 475800)
    assert frequency_window("13,555.275 - 13,555.675 kHz") == (13555275, 13555675)
    assert exact_zero_error < 1e-10 and impedance_error < 1e-9 and analytic_error < 1e-9
    worst = max(v["fundamental"]["maximum_dB"] for r in rows for v in r["exact_modes"].values())
    data = {"scope": "5-element L-first, 1 dB ripple, 50 ohm ports; minimum over listed WSPR/QRSS windows",
            "normalized_top_zero": TOP_ZERO, "edge_to_target_ratio": 1/TOP_ZERO,
            "workbook_sha256": hashlib.sha256((REFERENCE/"LPF-Values.xlsx").read_bytes()).hexdigest(),
            "checks": {"maximum_ideal_target_attenuation_magnitude_dB": exact_zero_error,
                       "maximum_input_match_error_ohms": impedance_error,
                       "maximum_analytic_harmonic_error_dB": analytic_error,
                       "maximum_ideal_loss_across_all_listed_modes_dB": worst,
                       "rows": len(rows), "QRSS_rows": 13}, "bands": rows}
    (HERE/"minimum-loss-results.json").write_text(json.dumps(data, indent=2)+"\n")
    # The reference winding sheet adds spaces and footnote marks to band labels.
    windings = {row["A"].replace(" ", "").rstrip("*†"): (row["B"], int(row["G"].removeprefix("AWG ")))
                for row in workbook_rows(sheet_number=2) if row.get("G")}
    # LCL-specific winding for the existing footprint. See the 2200 m fit calculation.
    windings["2200m"] = ("T37-3", 34)
    with (HERE/"minimum-loss-values.csv").open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow([
            "Band", "Minimum-loss target frequency (Hz)", "WSPR lower frequency (Hz)", "WSPR upper frequency (Hz)",
            "QRSS lower frequency (Hz)", "QRSS upper frequency (Hz)", "Target inductance for L1 and L5 (µH)",
            "Target inductance for L3 (µH)", "Target capacitance per shunt (pF)", "Capacitor CA (pF)", "Capacitor CB (pF)",
            "Nearest E24 inductance for L1 and L5 (µH)", "Nearest E24 inductance for L3 (µH)",
            "E24 inductor loss at fundamental (dB)", "E24 inductor attenuation at 2f (dB)",
            "E24 inductor attenuation at 3f (dB)", "Tuned inductor loss at fundamental (dB)",
            "Tuned inductor attenuation at 2f (dB)", "Tuned inductor attenuation at 3f (dB)",
            "Maximum loss across mode windows with exact components (dB)",
            "Maximum loss across mode windows with tuned inductors and selected capacitors (dB)",
            "Minimum 2f attenuation across mode windows with exact components (dB)",
            "Minimum 3f attenuation across mode windows with exact components (dB)",
            "Suggested core", "Core inductance factor (nH/turn²)", "Starting turns for L1 and L5 (each)",
            "Starting turns for L3", "Magnet wire gauge (AWG)",
            "E24 minus tuned loss at fundamental (dB)", "E24 minus tuned attenuation at 2f (dB)",
            "E24 minus tuned attenuation at 3f (dB)",
        ])
        for r in rows:
            v = r["minimum_design_SI"]
            cap_a, cap_b = r["cap_pair_F"]
            end_L = nearest_e24_inductance(v[0])
            middle_L = nearest_e24_inductance(v[2])
            shunt_C = cap_a + cap_b
            standard_parts = [end_L, shunt_C, middle_L, shunt_C, end_L]
            standard_losses = [network(standard_parts, "L", n * r["target_minimum_Hz"])[0] for n in (1, 2, 3)]
            core, wire_awg = windings[r["band"].replace(" ", "")]
            al = CORE_AL_NH[core]
            end_turns = round(math.sqrt(v[0] * 1e9 / al))
            middle_turns = round(math.sqrt(v[2] * 1e9 / al))
            tuned_losses = r["rounded_attenuation_dB_f0_2f0_3f0_4f0_5f0"]
            response_metrics = (
                *tuned_losses[:3],
                max(x["fundamental"]["maximum_dB"] for x in r["exact_modes"].values()),
                max(x["maximum_dB"] for x in r["rounded_modes"].values()),
                min(x["second_harmonic"]["minimum_dB"] for x in r["exact_modes"].values()),
                min(x["third_harmonic"]["minimum_dB"] for x in r["exact_modes"].values()),
            )
            row = [r["band"],r["target_minimum_Hz"], *r["mode_windows_Hz"]["WSPR"],
                   *r["mode_windows_Hz"].get("QRSS", ("", "")),
                   format(v[0] * 1e6, ".4g"), format(v[2] * 1e6, ".4g"), round(v[1] * 1e12),
                   f"{cap_a * 1e12:.1f}".removesuffix(".0"), f"{cap_b * 1e12:.1f}".removesuffix(".0") if cap_b else "",
                   format(end_L * 1e6, "g"),
                   format(middle_L * 1e6, "g"), *(round(loss, 6) for loss in standard_losses),
                   *(format(value, ".5f") for value in response_metrics),
                   core, al, end_turns, middle_turns, wire_awg,
                   *(f"{standard - tuned:.5f}" for standard, tuned in zip(standard_losses, tuned_losses[:3]))]
            # Expand Python's round-trip decimal representation without rounding small values to zero.
            writer.writerow(format(Decimal(str(value)), "f") if isinstance(value, float) else value
                            for value in row)
    print(json.dumps(data["checks"], indent=2))
    for r in rows:
        v = r["minimum_design_SI"]
        print(r["band"], r["target_minimum_Hz"], eng(v[0],"L"),eng(v[2],"L"),eng(v[1],"C"))
    return data


if __name__ == "__main__":
    main()
