"""N2, Chapter 3, fig:cur-inscribed-polygons.

One arch of the cycloid gamma(t) = (t - sin t, 1 - cos t), 0 <= t <= 2 pi, with the inscribed polygons for the
partitions into m = 2, 4 and 8 equal parameter steps.

The method: the program computes the polygon lengths l(gamma, P_m) = 7.448, 7.820, 7.951, checks that they increase
and stay below the arc length 8, which it checks with the integral of the speed 2 sin(t/2) by a fine midpoint rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def gamma(t):
    return np.array([t - math.sin(t), 1 - math.cos(t)])


ARCH = [gamma(t) for t in np.linspace(0, 2 * math.pi, 201)]
POLYS = {m: [gamma(2 * math.pi * i / m) for i in range(m + 1)] for m in (2, 4, 8)}
LENGTH = {m: sum(np.linalg.norm(q - p) for p, q in zip(P, P[1:])) for m, P in POLYS.items()}
N = 100000
L = sum(2 * math.sin((k + 0.5) * math.pi / N) for k in range(N)) * 2 * math.pi / N
assert abs(L - 8) < 1e-8
assert LENGTH[2] < LENGTH[4] < LENGTH[8] < 8
assert [round(LENGTH[m], 2) for m in (2, 4, 8)] == [7.45, 7.82, 7.95]
ALT = ("Three copies of one arch of a cycloid, side by side. In the first an inscribed polygon with 2 sides goes from "
       "the left foot to the top and down to the right foot; in the second the polygon has 4 sides, and in the third "
       "8 sides, which nearly follow the arch. Below each panel is the length of its polygon: 7.45, 7.82 and 7.95.")


@figure("n2-inscribed-polygons", size=(FULL, 1.45), panels=3, alt=ALT)
def inscribed(*cs):
    for c, m in zip(cs, (2, 4, 8)):
        c.view(-0.2, 2 * math.pi + 0.2, -0.15, 2.2)
        c.segment((-0.2, 0), (2 * math.pi + 0.2, 0), color="muted", width=0.5)
        c.curve(ARCH, color="muted", width=0.8)
        c.path(POLYS[m], color="accent", width=1.1)
        for p in POLYS[m]:
            c.point(p, r=1.3, color="accent")
        c.caption = f"m = {m}, length {LENGTH[m]:.2f}"
