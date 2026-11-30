# Run from the model directory after sweep.py.
set terminal pngcairo size 1440,980 font "sans,16" background rgb "white"
set output "sweep.png"
set datafile separator comma
data = "../generated/tis-1w/sweep.csv"
reference = "../generated/tis-1w/comparison.csv"
dbm(w) = 10*log10(w*1000)

set logscale x
set xrange [0.1357:148]
set xtics ("0.137" 0.1375, "0.476" 0.4757, "1" 1, "3" 3, "10" 10, "30" 30, "60" 60, "145" 144.49)
set tics out nomirror
set grid ytics lc rgb "#dee6ed"
set border linecolor rgb "#82909d"
set object 1 rectangle from first 1, graph 0 to first 60, graph 1 behind \
    fillcolor rgb "#eff6fc" fillstyle solid 1 noborder
set multiplot
set lmargin at screen 0.085
set rmargin at screen 0.968
set bmargin at screen 0.49
set tmargin at screen 0.88
set title "Quad Logic Buffer Amp  |  TIS-1W comparison and extended sweep" font ",24" offset 0,1.4
set label 1 "TIS specified range" at 1.12, graph .925 tc rgb "#425f7b"
set ylabel "Fundamental power (dBm)"
set xtics ("" 0.1375, "" 0.4757, "" 1, "" 3, "" 10, "" 30, "" 60, "" 144.49)
set yrange [-2:38]
set key left bottom horizontal maxrows 2 samplen 2.6 spacing 1.25 opaque
plot data using ($1/1e6):($1<1e6 ? dbm($10) : 1/0):($1<1e6 ? dbm($11) : 1/0) \
        with filledcurves lc rgb "#f1d3b2" title "LF sensitivity cases", \
     data using ($1/1e6):(dbm($2)) with lines lw 3 lc rgb "#124b75" title "Nominal model", \
     reference using ($2/1e6):3 with points pt 7 ps 1.4 lc rgb "#0f746b" title "TIS spectrum marker", \
     data using ($1/1e6):($1>60e6 ? dbm($7) : 1/0) with lines dt 2 lw 2 lc rgb "#8a4c76" title "0 ns skew, refitted", \
     data using ($1/1e6):($1>60e6 ? dbm($8) : 1/0) with lines dt 3 lw 2 lc rgb "#aa5437" title "3 ns skew, refitted", \
     data using ($1/1e6):($1>60e6 ? dbm($9) : 1/0) with lines dt 4 lw 2 lc rgb "#647285" title "3.46 ns skew, refitted"

unset title
unset label 1
unset key
set bmargin at screen 0.13
set tmargin at screen 0.425
set yrange [0:0.95]
set ytics 0.2
set format y "%.1f"
set xtics ("0.138" 0.1375, "0.476" 0.4757, "1" 1, "3" 3, "10" 10, "30" 30, "60" 60, "145" 144.49)
set xlabel "RF frequency (MHz)"
set ylabel "Primary current (A RMS)"
set label 2 "0.85 A RMS at 215 kHz" at 0.31,0.85 tc rgb "#8a4e24"
set label 3 "50 Ω resistive load, full bridge, no output filter. Shading marks 1–60 MHz. Curves outside that range are extrapolations." \
    at screen 0.085,0.035 tc rgb "#3d4c59"
plot data using ($1/1e6):5 with lines lw 3 lc rgb "#124b75"
unset multiplot
