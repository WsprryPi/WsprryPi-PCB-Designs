"""TAPR v1.8 Table 1. Run using Python with numpy and shared ngspice (NGSPICE_LIB)."""
import csv
import ctypes as ct
from ctypes.util import find_library
import math
import os
import tempfile
from pathlib import Path

import numpy as np

# Band, MHz (WsprryPi center), end/inner pF, series/choke uH.
bands = [
    (160, 1.8381, 1500, 3300, 5.6, 15), (80, 3.5701, 1000, 2000, 2.2, 10),
    (40, 7.0401, 470, 1000, 1.5, 10), (30, 10.1402, 330, 680, 1, 10),
    (20, 14.0971, 150, 330, 1, 4.7), (17, 18.1061, 150, 270, .47, 3.3),
    (15, 21.0961, 150, 270, .47, 3.3), (12, 24.9261, 120, 220, .39, 2.2),
    (10, 28.1261, 120, 220, .39, 2.2),
]
library = os.environ.get('NGSPICE_LIB') or find_library('ngspice')
if not library:
    raise RuntimeError('Set NGSPICE_LIB to the shared ngspice library path.')
lib = ct.CDLL(library)
messages = []
@ct.CFUNCTYPE(ct.c_int, ct.c_char_p, ct.c_int, ct.c_void_p)
def record(line, ident, userdata):
    messages.append(line.decode())
    return 0
lib.ngSpice_Init(record, None, None, None, None, None, None)
def command(cmd):
    lib.ngSpice_Command(cmd.encode())

class Vector(ct.Structure):
    _fields_ = [('name', ct.c_char_p), ('kind', ct.c_int), ('flags', ct.c_short),
                ('real', ct.POINTER(ct.c_double)), ('complex', ct.c_void_p), ('length', ct.c_int)]
lib.ngGet_Vec_Info.restype = ct.POINTER(Vector)
def vector(name):
    v = lib.ngGet_Vec_Info(name.encode()).contents
    return np.ctypeslib.as_array(v.real, (v.length,)).copy()

R11 = 11500
R12 = 20000
R18 = 2_200_000


def wiper_equivalent(position, rail, pot, r11):
    lower = position * pot
    upper = r11 + pot - lower
    lower = lower * R18 / (lower + R18)
    bias = rail * lower / (upper + lower)
    return bias, lower * upper / (upper + lower)


def simulate(path, band, target, position, steps, periods=96, *, rail, pot, r11):
    bias, resistance = wiper_equivalent(position, rail, pot, r11)
    bias_feed = R12 + resistance
    _, mhz, end, inner, series, choke = band
    t = 1e-6 / mhz
    rcoil = 2 * math.pi * mhz * series / 45
    # Precharge the two coupling capacitors and the bypass to periodic mean estimates.
    path.write_text(f"""Dual Host RF stage
VCC vcc 0 {rail}
R15 vcc bypass 1
C14 bypass 0 100n ic={rail-target}
Rch bypass feed .5
L4 feed d {choke}u ic={target}
Vgpio src 0 pulse(0 3.3 0 2n 2n {t/2-2e-9} {t})
Rgpio src gpio 25
C11 gpio ac 100n ic={1.65-bias}
Vbias trim 0 {bias}
Rbias trim ac {bias_feed}
R13 ac g 47
M11 d g 0 0 FET
.model FET VDMOS(Vto=1.824 Rg=270 Rs=1.572 Rd=1.436 Rb=.768 Kp=.1233 Cgdmax=20p Cgdmin=3p Cgs=28p Cjo=35p Rds=1.2e8 Is=5p Bv=60 Ibv=10u Tt=161.6n)
C13 d a 100n ic={rail-1.5*target}
C1 a 0 {end}p
L1 a x {series}u
R1loss x b {rcoil}
C2 b 0 {inner}p
L2 b y {series}u
R2loss y c {rcoil}
C3 c 0 {inner}p
L3 c z {series}u
R3loss z out {rcoil}
C4 out 0 {end}p
Rload out 0 50
.save v(out) v(d) i(L4)
.options reltol=1e-5
.tran {t/steps} {periods*t} {(periods-17)*t} {t/steps} uic
.end
""")
    command('destroy all')
    messages.clear()
    command(f'source {path}')
    command('run')
    time = vector('time')
    if time[-1] < (periods-.01)*t or any('error' in m.lower() for m in messages):
        raise RuntimeError(messages)
    grid = (np.arange(16*steps)/steps+periods-16)*t
    out, drain, current = [np.interp(grid, time, vector(key)) for key in ('v(out)', 'v(d)', 'i(l4)')]
    # Propagate each drain FFT line through the linear C13 + LPF two-port.
    # This avoids extracting deep stopband lines from interpolation noise at J13.
    orders = np.arange(1, 11)
    omega = 2*np.pi*orders/t
    a, b = 1, 1/(1j*omega*100e-9)
    for i, cap in enumerate([end, inner, inner, end]):
        a = a + b*(1j*omega*cap*1e-12)
        if i < 3:
            b = b + a*(rcoil + 1j*omega*series*1e-6)
    drain_fft = np.fft.rfft(drain)/len(drain)
    powers = 2*abs(drain_fft[orders*16]/(a+b/50))**2 / 50
    output_fft = np.fft.rfft(out)/len(out)
    direct = 2*abs(output_fft[16])**2 / 50
    if abs(10*np.log10(direct/powers[0])) > .03:
        raise ValueError('Direct and reconstructed J13 fundamental disagree')
    return current.mean(), powers, drain.min(), drain.max()

def solve(path, band, target, circuit):
    low, high = 0.0, 1.0
    for _ in range(16):
        position = (low + high) / 2
        current, *_ = simulate(path, band, target, position, 160, **circuit)
        if current < target:
            low = position
        else:
            high = position
        if abs(current - target) < .000005:
            break
    first = simulate(path, band, target, position, 160, **circuit)
    refined = simulate(path, band, target, position, 320, 192, **circuit)
    if abs(refined[0] - target) > .00005:
        raise ValueError((band, target, circuit, refined[0]))
    check = 10*np.log10(refined[1][:3]/first[1][:3])
    return position, refined, check


def run():
    directory = Path(__file__).parent
    with tempfile.TemporaryDirectory() as tmp, (directory/'spectrum.csv').open('w') as out, (directory/'bias-sweep.csv').open('w') as bias_out:
        spectrum = csv.writer(out, lineterminator='\n')
        bias = csv.writer(bias_out, lineterminator='\n')
        spectrum.writerow('band_m,set_mA,sim_mA,bias_V,harmonic,MHz,mW,dBm,dBc,drain_min_V,drain_max_V,carrier_eff_pct,trim_pct,check_H1_dB,check_H2_dB,check_H3_dB'.split(','))
        bias.writerow('band_m,rail_V,pot_ohm,R11_ohm,setting,trim_pct,sim_mA,carrier_mW'.split(','))
        path = Path(tmp)/'case.cir'
        for band in bands:
            for rail, pot, r11 in ((5, 20000, R11), (4.75, 18000, R11), (4.75, 18000, round(R11*1.01))):
                circuit = dict(rail=rail, pot=pot, r11=r11)
                initial, *_ = simulate(path, band, .06, 1, 160, **circuit)
                full, full_powers, *_ = simulate(path, band, initial, 1, 320, 192, **circuit)
                bias.writerow([band[0], rail, pot, r11, 'full', 100, round(full*1000, 4), round(full_powers[0]*1000, 5)])
                for target in (.03, .06):
                    position, (current, powers, vmin, vmax), check = solve(path, band, target, circuit)
                    bias.writerow([band[0], rail, pot, r11, round(target*1000), round(position*100, 4), round(current*1000, 4), round(powers[0]*1000, 5)])
                    if rail == 5:
                        wiper, _ = wiper_equivalent(position, **circuit)
                        for n, power in enumerate(powers, 1):
                            vals = [band[0], round(target*1000), current*1000, wiper, n, n*band[1], power*1000,
                                    10*np.log10(power*1000), 10*np.log10(power/powers[0]), vmin, vmax,
                                    100*powers[0]/(rail*current), position*100, *check]
                            spectrum.writerow([f'{v:.9g}' for v in vals])
            out.flush()
            bias_out.flush()


if __name__ == '__main__':
    run()
