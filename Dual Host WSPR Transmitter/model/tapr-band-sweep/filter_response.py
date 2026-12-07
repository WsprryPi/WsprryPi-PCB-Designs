"""Compute matched filter transmission and input return loss, independent of the PA."""
import csv
from itertools import product
from pathlib import Path
import numpy as np
from simulate import bands

def response(mhz, band, scale=(1,)*7):
    _, carrier, end, inner, series, _ = band
    w = 2*np.pi*mhz*1e6
    z = (2*np.pi*carrier*series/45) + 1j*w*series*1e-6
    a,b,c,d = 1,0,0,1
    for index, cap in enumerate([end, inner, inner, end]):
        y = 1j*w*cap*scale[2*index]*1e-12
        a,c = a+b*y,c+d*y
        if index < 3:
            branch = z*scale[2*index+1]
            b,d = a*branch+b,c*branch+d
    denom = a+b/50+c*50+d
    return -20*np.log10(abs(2/denom)), -20*np.log10(abs((a+b/50-c*50-d)/denom))

with Path(__file__).with_name('filter-response.csv').open('w') as f:
    rows = csv.writer(f, lineterminator='\n')
    rows.writerow(['band_m','frequency_MHz','carrier_loss_dB','return_loss_dB','H2_loss_dB','H3_loss_dB','upper_3dB_MHz','corner_max_carrier_loss_dB','corner_min_H2_loss_dB'])
    for band in bands:
        freq = band[1]
        loss, rl = response(freq,band)
        high = np.linspace(freq,3*freq,10001)
        edge = high[np.flatnonzero(response(high,band)[0]>=3)[0]]
        corners = [tuple(1+v*(.05 if i%2==0 else .10) for i,v in enumerate(signs))
                   for signs in product((-1,1),repeat=7)]
        maxloss = max(response(freq,band,k)[0] for k in corners)
        minH2 = min(response(2*freq,band,k)[0] for k in corners)
        rows.writerow([band[0],freq,*[round(v,3) for v in (loss,rl,response(2*freq,band)[0],response(3*freq,band)[0],edge,maxloss,minH2)]])
