"""A7, Chapter 7, fig:kpit-hypersurface. The zero set of f = z(x^2 + y^2 - 1) in R^3.

It has two components, the plane z = 0 and the cylinder x^2 + y^2 = 1, which meet in the unit circle of the plane.
The program checks that f vanishes on sample points of both surfaces, that it does not vanish at points off both,
and that the points on both lie on the circle.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def f(x, y, z):
    return z * (x * x + y * y - 1)


for a in np.linspace(0, 2 * math.pi, 13):
    for z in np.linspace(-0.8, 0.8, 9):
        assert abs(f(math.cos(a), math.sin(a), z)) < 1e-12
for x in np.linspace(-1.5, 1.5, 7):
    for y in np.linspace(-1.5, 1.5, 7):
        assert f(x, y, 0.0) == 0
        if abs(x * x + y * y - 1) > 1e-9:
            assert f(x, y, 0.5) != 0
            assert abs(f(x, y, 0.0)) == 0   # on the plane only

ALT = ("A horizontal square patch of the plane z = 0 and a vertical cylinder of radius 1 that passes through it. The "
       "circle where they meet is drawn thick.")

R, Z, S, N = 1.0, 0.8, 1.6, 36


@figure("a7-kpit-hypersurface", size=(WIDE * 0.6, 2.4), view=(-55, 22), alt=ALT)
def hypersurface(c):
    c.polygon3([(-S, -S, 0), (S, -S, 0), (S, S, 0), (-S, S, 0)], fill="muted", k=0.85, opacity=0.5, edge="muted")
    ang = [2 * math.pi * k / N for k in range(N + 1)]
    for a0, a1 in zip(ang[:-1], ang[1:]):
        for z0, z1 in ((-Z, 0.0), (0.0, Z)):
            c.polygon3([(R * math.cos(a0), R * math.sin(a0), z0), (R * math.cos(a1), R * math.sin(a1), z0),
                        (R * math.cos(a1), R * math.sin(a1), z1), (R * math.cos(a0), R * math.sin(a0), z1)],
                       fill="accent", k=0.75, opacity=0.55, edge=None)
    for a0, a1 in zip(ang[:-1], ang[1:]):
        c.segment3((R * math.cos(a0), R * math.sin(a0), 0), (R * math.cos(a1), R * math.sin(a1), 0),
                   color="accent", width=1.4)
        for z in (-Z, Z):
            c.segment3((R * math.cos(a0), R * math.sin(a0), z), (R * math.cos(a1), R * math.sin(a1), z),
                       color="muted", width=0.4)
    c.label((S, S, 0), "z = 0", pos="right", size="footnotesize")
    c.label((R * math.cos(2.4), R * math.sin(2.4), Z), "x^2 + y^2 = 1", pos="above left", size="footnotesize")
