"""C1, Chapter 10, fig:osm-opening. The error at t = 1 of Euler's method, Heun's method and the classical
Runge-Kutta method for y' = y, y(0) = 1, with the steps h = 2^-1, ..., 2^-12. The program checks that the measured
orders log2(e(h) / e(h/2)) between h = 2^-6 and 2^-7 are 1, 2 and 4 to within 0.05, and that RK4 reaches an error
below 1e-13 with 1024 steps."""

import math

from _c1 import logaxes
from _osm import euler, heun, rk4, solve
from mhb.figlib import WIDE, figure

f = lambda t, y: y
KS = list(range(1, 13))
ERR = {}
for name, step in (("euler", euler), ("heun", heun), ("rk4", rk4)):
    ERR[name] = [abs(solve(step, f, 0, [1.0], 2.0 ** -k, 2 ** k)[-1][0] - math.e) for k in KS]
for name, p in (("euler", 1), ("heun", 2), ("rk4", 4)):
    q = math.log2(ERR[name][5] / ERR[name][6])
    assert abs(q - p) < 0.05, (name, q)
assert ERR["rk4"][9] < 1e-13, ERR["rk4"][9]

ALT = ("A plot of the error at t = 1 against the step h, both on scales of powers of ten, h from 10^-4 to 1 and the "
       "error from 10^-16 to 1. Three falling lines: Euler's method with slope 1, from 0.47 at h = 1/2 to 3 x 10^-4 "
       "at h = 1/4096; Heun's method with slope 2, down to 3 x 10^-8; and the classical Runge-Kutta method with slope "
       "4, from 10^-3 down to 10^-14 at h = 1/1024, where rounding stops it.")


@figure("c1-osm-opening", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, -4, 0, -16, 0, xlabel="h", ylabel="\\text{error}", yticks=[-16, -12, -8, -4, 0], over=0.15)
    for i, (name, lab) in enumerate((("euler", "\\text{Euler}"), ("heun", "\\text{Heun}"), ("rk4", "\\text{RK4}"))):
        pts = [(-k * math.log10(2), math.log10(e)) for k, e in zip(KS, ERR[name])]
        col = f"series{i + 1}"
        c.polyline(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, r=1.1, color=col)
        c.label(pts[0], lab, pos="right", size="footnotesize", color=col, gap=4)
