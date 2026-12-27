"""P6, Chapter 8, fig:mrep-malliavin. The formula of Clark and Ocone for F = B_1^3 on the path of ex:mrep-cube.

The path: 1000 steps on [0, 1] from SplitMix64 with the seed 2028, the Source of examples/P6/representation.
(a) The derivative D_t F = 3 B_1^2, the same number for every t (dashed), and its conditional mean
E[D_t F | F_t] = 3 (B_t^2 + 1 - t), the integrand; the dots are the estimates of the function Conditional, with 2000
inner samples at each of t = 0.1, ..., 0.9 taken in turn from the Source with the seed 82. (b) The martingale
E[F | F_t] = B_t^3 + 3 (1 - t) B_t and the running left sums of the integrand, which follow it and end at 1.5335
against F = 1.5002.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _mrep import CUBE_SEED, INNER_SEED, cube, cube_martingale, left_sums, normals, path, thin

N, M = 1000, 2000
T = np.linspace(0, 1, N + 1)
B = path(CUBE_SEED, N)
H = cube(T, B)
MART = cube_martingale(T, B)
SUMS = left_sums(cube, B)
DF = 3 * B[-1] ** 2
DOTS = []
for j in range(1, 10):
    t, b = j / 10, float(B[100 * j])
    v = 3 * (b + math.sqrt(1 - t) * normals(INNER_SEED, M, M * (j - 1))) ** 2
    DOTS.append((t, float(v.mean()), float(v.std() / math.sqrt(M))))

assert math.isclose(DF, 3.9314, abs_tol=5e-5) and math.isclose(H[-1], DF)
assert all(abs(m - cube(t, B[round(10 * t) * 100])) < 4 * se for t, m, se in DOTS)
assert math.isclose(SUMS[-1], 1.5335, abs_tol=5e-5) and math.isclose(MART[-1], 1.5002, abs_tol=5e-5)
assert np.max(np.abs(SUMS - MART)) < 0.2 and -2.8 < MART.min() and MART.max() < 2.45

ALT = ("Two panels over the time interval from 0 to 1. The first one shows a dashed horizontal line at about 3.9, "
       "the derivative 3 B 1 squared, and a ragged curve, the integrand 3 times (B squared plus 1 minus t), which "
       "starts at 3, falls below 1, climbs to about 5.3 and ends on the dashed line; nine dots, the simulated "
       "conditional means at t = 0.1 to 0.9, sit on the curve. The second one shows two ragged curves that nearly "
       "coincide, the martingale B cubed plus 3 (1 minus t) B and the running sums of the integral, dashed, both from "
       "0. They dip below -2.5 near t = 0.37, climb past 2 near t = 0.97 and end near 1.5 at the label F.")


@figure("p6-mrep-malliavin", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def malliavin(a, b):
    a.axes(0, 1, 0, 6, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1, 3, 5], over=0.06, zero="")
    a.path([(0, DF), (1, DF)], color="muted", width=0.6, dash="dashed")
    a.label((0.02, DF), "D_tF", pos="above right", color="muted")
    a.curve(thin(T, H, 300), color="series2", width=0.5)
    for t, m, se in DOTS:
        a.point((t, m), r=1.4)
    b.axes(0, 1, -3, 3, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-2, 2], over=0.06, origin=(0, -3), zero="")
    b.path([(0, 0), (1, 0)], color="muted", width=0.3)
    b.curve(thin(T, MART, 300), color="series1", width=0.6)
    b.curve(thin(T, SUMS, 300), color="series2", width=0.45, dash="dashed")
    b.label((1, float(MART[-1])), "F", pos="right")
