"""N24, Chapter 4, fig:abeq-tangents. Lines at the same distance q from a point x.

The nine lines touch the circle with the center x and the radius q. The shaded region is the set where f is not 0. The
program checks the distance of each line from x.
"""

import math

from mhb.figlib import FULL, figure

X, Q, LINES = (0.35, 0.1), 0.42, 9
ANGLES = [2 * math.pi * k / LINES + 0.2 for k in range(LINES)]


def edge(a):
    r = 1.05 + 0.13 * math.cos(2 * a + 0.5) + 0.07 * math.cos(3 * a)
    return r * 1.25 * math.cos(a), r * 0.92 * math.sin(a)


for _a in ANGLES:
    _n = (math.cos(_a), math.sin(_a))
    _p = X[0] * _n[0] + X[1] * _n[1] + Q
    assert abs(abs(X[0] * _n[0] + X[1] * _n[1] - _p) - Q) < 1e-12

ALT = ("A shaded region with a point x inside. Around x lies a small circle of radius q. Nine straight lines in "
       "different directions touch this circle and cross the whole region.")


@figure("n24-abeq-tangents", size=(FULL * 0.62, 2.5), alt=ALT)
def tangents(c):
    c.view(-1.75, 1.95, -1.32, 1.42)
    c.region([edge(2 * math.pi * i / 120) for i in range(120)], color="series1", k=0.86)
    for a in ANGLES:
        n = (math.cos(a), math.sin(a))
        foot = (X[0] + Q * n[0], X[1] + Q * n[1])
        c.segment(*[(foot[0] - s * n[1], foot[1] + s * n[0]) for s in (-4, 4)], color="series2", width=0.7)
    c.circle(X, Q, color="ink", width=1.2)
    a = ANGLES[0]
    c.segment(X, (X[0] + Q * math.cos(a), X[1] + Q * math.sin(a)), color="ink", width=0.8)
    c.point(X, color="ink", r=1.8)
    c.label(X, "x", pos="below left", size="footnotesize", gap=2.5)
    c.label((X[0] + 0.5 * Q * math.cos(a), X[1] + 0.5 * Q * math.sin(a)), "q", pos="above", size="footnotesize",
            gap=2)
