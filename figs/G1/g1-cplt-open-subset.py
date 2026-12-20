"""G1, Chapter 11, fig:cplt-open-subset. The metric of an open set near its boundary.

Panel (a): the unit disc U with its boundary circle F, and the points x_n at radius 1 - 2^{-n} on one radius,
n = 1, ..., 4. Panel (b): the function g = 1/d(x, F) = 2^n at these points, plotted against the radius r on a
scale of 1/8; the curve 1/(1 - r) climbs towards the dashed line r = 1. The program checks the values g(x_n) = 2^n.
"""

import math

from mhb.figlib import FULL, figure

RS = [1 - 2.0 ** -n for n in range(1, 5)]
G = [1 / (1 - r) for r in RS]
assert all(abs(g - 2 ** n) < 1e-9 for n, g in enumerate(G, start=1))
SC = 1 / 8
ALT = ("Two panels. Left: a shaded disc U bounded by a circle F, with four points x_1 to x_4 on a horizontal radius, "
       "crowding towards the circle. Right: a graph over the radius from 0 to 1 of a curve that rises without bound "
       "towards a dashed vertical line at 1; the four points sit on it at heights 2, 4, 8 and 16.")


@figure("g1-cplt-open-subset", size=(FULL * 0.9, 2.2), panels=2, share=False, ratios=(1, 0.75), alt=ALT)
def open_subset(a, b):
    a.circle((0, 0), 1.0, color="accent", width=1.0)
    a.region([(math.cos(t * math.pi / 30), math.sin(t * math.pi / 30)) for t in range(60)], color="accent", k=0.88)
    a.label((-0.75, 0.75), "F", pos="above left", size="footnotesize", color="accent")
    a.label((-0.35, 0.3), "U", pos="center", size="footnotesize")
    for n, r in enumerate(RS, start=1):
        a.point((r, 0), r=1.4)
        if n <= 2:
            a.label((r, 0), f"x_{n}", pos="below", size="scriptsize")
    a.label((0.94, 0), r"\cdots", pos="above", size="scriptsize")
    a.view(-1.15, 1.15, -1.15, 1.15)
    b.segment((0, 0), (1.15, 0), color="ink", width=0.6)
    b.segment((0, 0), (0, 2.2), color="ink", width=0.6)
    b.segment((1, 0), (1, 2.2), color="muted", width=0.6, dash="dashed")
    b.label((1, 0), "1", pos="below", size="scriptsize")
    b.label((0, 0), "0", pos="below", size="scriptsize")
    b.label((1.08, 0), "r", pos="below", size="scriptsize")
    rmax = 1 - SC / 2.15
    pts = [(rmax * k / 100, SC / (1 - rmax * k / 100)) for k in range(101)]
    b.path(pts, color="accent", width=1.1)
    for n, (r, g) in enumerate(zip(RS, G), start=1):
        b.point((r, SC * g), r=1.5, color="accent")
        # the flat start of the curve runs left of 2^1, so that label goes above left
        b.label((r, SC * g), f"2^{n}", pos="above left" if n == 1 else "left", size="scriptsize")
    b.label((0.05, 2.1), "g", pos="right", size="scriptsize")
    b.view(-0.25, 1.25, -0.3, 2.3)
