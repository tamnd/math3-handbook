"""N8, Chapter 4, fig:fwrk-heat-kernel. The heat kernel on the circle for three times.

H_t(theta) = 1 + 2 sum_{n >= 1} e^{-n^2 t} cos(n theta), summed while e^{-n^2 t} >= 1e-18. The program checks the
peaks H_t(0) = 17.72454, 5.60499 and 1.77264 and the values H_t(pi) = 0.00000, 0.00000 and 0.30063 for t = 0.01, 0.1
and 1, that the mean over 4096 equally spaced points is 1, and that H_t >= 0 at these points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
TS = ((0.01, "series1", "solid", 17.72454, 0.0), (0.1, "series2", "dashed", 5.60499, 0.0),
      (1.0, "series3", "dotted", 1.77264, 0.30063))


def H(t):
    n = np.arange(1, 400)
    n = n[np.exp(-n * n * t) >= 1e-18]
    w = 2 * np.exp(-n * n * t)
    return lambda th: float(1 + np.sum(w * np.cos(n * th)))


GRID = -PI + 2 * PI * np.arange(4096) / 4096
for t, _, _, peak, end in TS:
    h = H(t)
    assert round(h(0), 5) == peak and round(h(PI), 5) == end
    vals = [h(x) for x in GRID]
    assert abs(sum(vals) / 4096 - 1) < 1e-9 and min(vals) > -1e-12

ALT = ("On the interval from -pi to pi: three bumps centred at 0, the heat kernel on the circle at t = 0.01, 0.1 and "
       "1. The first is a tall narrow spike of height 17.7, the second has height 5.6, and the third is a low broad "
       "wave of height 1.77 that is 0.30 at the ends. All three are positive, with mean 1.")


@figure("n8-fwrk-heat-kernel", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def heat_kernel(c):
    c.axes(-PI - 0.1, PI + 0.4, 0, 19, xlabel=r"\theta", ylabel="", xticks=[-PI, 0, PI],
           xticklabels=[r"-\pi", "0", r"\pi"], yticks=[1, 5.60499, 17.72454], yticklabels=["1", "5.60", "17.72"], over=0.3,
           zero="", origin=(-PI - 0.1, 0))
    for y in (5.60499, 17.72454):               # from the axis to the two high peaks
        c.path([(-PI - 0.1, y), (0, y)], color="muted", width=0.35)
    for t, col, dash, _, _ in TS:
        c.function(H(t), -PI, PI, n=1200, color=col, width=0.9, dash=dash)
    c.label((0.12, 14), "t = 0.01", pos="right", size="scriptsize", color="series1", gap=3)
    c.label((0.45, H(0.1)(0.45)), "t = 0.1", pos="right", size="scriptsize", color="series2", gap=4)
    c.label((2.2, H(1.0)(2.2)), "t = 1", pos="above", size="scriptsize", color="series3", gap=3)
