# Run from the model directory after sweep_lf.py.
set terminal pngcairo size 1440,980 font "sans,16" background rgb "white"
set output "lf-3-6.png"
set datafile separator comma
data = "../generated/lf-3-6/capacitance.csv"
cases = "../generated/lf-3-6/filtered-summary.csv"

set logscale x
set xrange [9.6:10400]
set tics out nomirror
set grid ytics lc rgb "#dee6ed"
set border linecolor rgb "#82909d"
set multiplot
set lmargin at screen 0.095
set rmargin at screen 0.965
set bmargin at screen 0.51
set tmargin at screen 0.872
set title "BN43-1502, 3:6 winding at 137.5 kHz" font ",24" offset 0,1.4
set ylabel "Fundamental power (W)"
set format x ""
set yrange [0:2.53]
set key top right horizontal maxrows 2 samplen 2.2 spacing 1.2 opaque
plot data using 1:(strcol(2) eq "50_ohm" ? $3 : 1/0) with lines lw 3 lc rgb "#8191a1" title "Full, direct 50 Ω", \
     data using 1:(strcol(2) eq "lpf" ? $3 : 1/0) with lines lw 3 lc rgb "#105f92" title "Full, L-first LPF", \
     data using 1:(strcol(2) eq "lpf" ? $10 : 1/0) with lines lw 3 lc rgb "#0f806e" title "Quarter power, L-first LPF"

unset title
set bmargin at screen 0.14
set tmargin at screen 0.45
set yrange [0:75]
set ylabel "Peak current per pin (mA)"
set format x "%g"
set xtics ("10" 10, "30" 30, "100" 100, "300" 300, "1000" 1000, "3000" 3000, "10000" 10000)
set xlabel "Effective series coupling capacitance (nF)"
set key bottom right horizontal maxrows 2 samplen 1.8 opaque
set label 1 "24 mA screening level" at 1020,30.5 tc rgb "#8d442f"
set label 2 "50 Ω termination. Per-pin current assumes equal sharing. Sensitivity markers apply to quarter power with the LPF." \
    at screen 0.095,0.045 tc rgb "#3d4c59"
plot 24 with lines dt 2 lw 2 lc rgb "#ad6140" notitle, \
     data using 1:(strcol(2) eq "50_ohm" ? $7 : 1/0) with lines lw 3 lc rgb "#8191a1" notitle, \
     data using 1:(strcol(2) eq "lpf" ? $7 : 1/0) with lines lw 3 lc rgb "#105f92" notitle, \
     data using 1:(strcol(2) eq "lpf" ? $11 : 1/0) with lines lw 3 lc rgb "#0f806e" notitle, \
     cases using 1:6 with points pt 7 ps 0.90 lc rgb "#80528e" title "Highest current in sensitivity cases"
unset multiplot
