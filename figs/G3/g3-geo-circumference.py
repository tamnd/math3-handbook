"""G3, Chapter 8, fig:geo-circumference.

The ratio C(r) / (2 pi r) of the length of a geodesic circle of radius r to the length of a circle of the plane, on
surfaces of constant curvature K = 1, 0 and -1: sin r / r, 1 and sinh r / r. The dashed curves are the first terms
1 - K r^2 / 6 of thm:geo-circumference.

The method: the ratio is g(r) / r, where g solves g'' + K g = 0 with g(0) = 0 and g'(0) = 1 (thm:geo-jacobi-polar).
The program solves that equation by the Runge-Kutta method and checks the closed forms to 1e-10. It also checks that
(ratio - (1 - K r^2 / 6)) / r^4 is near K^2 / 120 at r = 0.05, to 1e-4.
"""

import math

import numpy as np

from geokit import rk4
from mhb.figlib import FULL, figure

RMAX = 2.6
N = 2600
rs = np.linspace(0, RMAX, N + 1)
CLOSED = {1: np.sin, 0: lambda r: r, -1: np.sinh}
RATIO = {}
for K in (1, 0, -1):
    g = rk4(lambda y, K=K: np.array([y[1], -K * y[0]]), [0.0, 1.0], RMAX, N)[:, 0]
    assert np.abs(g - CLOSED[K](rs)).max() < 1e-10
    r = 0.05
    ratio = CLOSED[K](r) / r
    assert abs((ratio - (1 - K * r * r / 6)) / r ** 4 - K * K / 120) < 1e-4
    RATIO[K] = np.r_[1.0, g[1:] / rs[1:]]
ALT = ("A graph of three curves against the radius r, all starting at height 1. One stays level at 1, one rises "
       "faster and faster, and one falls toward 0. Dashed parabolas follow the rising and the falling curves near "
       "r = 0 and then leave them.")
COL = {1: "series2", 0: "series1", -1: "series3"}
NAME = {1: "K=1", 0: "K=0", -1: "K=-1"}


@figure("g3-geo-circumference", size=(FULL * 0.75, 2.2), aspect="auto", alt=ALT)
def circumference(a):
    a.axes(0, RMAX, 0, 2.4, xlabel="r", ylabel="C(r)/(2\\pi r)", xticks=(1, 2), yticks=(1, 2), zero="0")
    for K in (1, 0, -1):
        keep = RATIO[K] <= 2.4
        a.curve(np.c_[rs[keep], RATIO[K][keep]], color=COL[K], width=1.0)
        if K:
            approx = 1 - K * rs ** 2 / 6
            keep = (approx >= 0) & (approx <= 2.4)
            a.curve(np.c_[rs[keep], approx[keep]], color=COL[K], width=0.6, dash="dashed")
    a.label((RMAX, 1.0), NAME[0], pos="right", color=COL[0], size="footnotesize")
    a.label((RMAX, RATIO[1][-1]), NAME[1], pos="right", color=COL[1], size="footnotesize")
    k = int(np.argmax(RATIO[-1] > 2.4))
    a.label((rs[k], 2.4), NAME[-1], pos="left", color=COL[-1], size="footnotesize", halo=True)
