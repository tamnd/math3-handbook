"""N5, Chapter 8, fig:harm-poisson-kernel.

The Poisson kernel P_r(t) = (1 - r^2)/(1 - 2r cos t + r^2) for -pi <= t <= pi and r = 0.5, 0.8, 0.95. The peaks
P_r(0) = (1 + r)/(1 - r) are 3, 9 and 39.

The method: the program checks the peaks and that each curve has the mean 1 (trapezoid rule, 2000 points).
"""

import math

from mhb.figlib import HALF, figure

RS = [0.5, 0.8, 0.95]


def kernel(r, t):
    return (1 - r * r) / (1 - 2 * r * math.cos(t) + r * r)


assert [round(kernel(r, 0), 9) for r in RS] == [3, 9, 39]
for r in RS:
    m = sum(kernel(r, 2 * math.pi * k / 2000) for k in range(2000)) / 2000
    assert abs(m - 1) < 1e-12
ALT = ("A graph over t from -pi to pi of three bell-shaped curves centred at t = 0. The lowest and widest peaks at 3, "
       "the next at 9 and the tallest and narrowest at 39. Away from 0 all three are close to 0.")
STYLE = [("series1", "solid"), ("series2", "dashed"), ("series3", "dotted")]


@figure("n5-harm-poisson-kernel", size=(HALF, 2.1), aspect="auto", alt=ALT)
def poisson_kernel(a):
    a.view(-4.0, 4.0, -4.5, 43)
    a.axes(-3.4, 3.4, 0, 41, xlabel="t", ylabel="", xticks=[-math.pi, 0, math.pi],
           xticklabels=[r"-\pi", "0", r"\pi"], yticks=[3, 9, 39], origin=(-3.4, 0), zero="", over=0.25)
    for r, (c, d) in zip(RS, STYLE):
        a.function(lambda t, r=r: kernel(r, t), -math.pi, math.pi, n=600, color=c, width=0.9, dash=d)
    a.label((0.7, 5.0), "r = 0.5", pos="right", size="scriptsize", color="series1")
    a.label((0.3, 9.5), "r = 0.8", pos="right", size="scriptsize", color="series2")
    a.label((0.12, 37), "r = 0.95", pos="right", size="scriptsize", color="series3")
