"""N2, Chapter 11, fig:cov-gaussian-polar.

The bell surface z = exp(-x^2 - y^2) over the square [-2, 2]^2, drawn by the lines x = const and y = const, with the
circles r = 0.5, 1, 1.5 on it in the accent colour.

The method: the program checks the volume pi (1 - exp(-R^2)) over the disc of radius R against the midpoint rule in
polar coordinates, and that the disc of radius 2 holds 98 per cent of the total volume pi.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return math.exp(-x * x - y * y)


def disc_volume(R, n=2000):
    r = (np.arange(n) + 0.5) * R / n
    return 2 * math.pi * float((r * np.exp(-r * r)).sum()) * R / n


for R in (0.5, 1.0, 2.0):
    assert abs(disc_volume(R) - math.pi * (1 - math.exp(-R * R))) < 1e-6
assert round(100 * (1 - math.exp(-4))) == 98
L = np.linspace(-2, 2, 17)
S = np.linspace(-2, 2, 81)
ALT = ("A bell-shaped surface in space over a square in the x, y plane, drawn as a mesh of curves. It has height 1 "
       "over the origin and falls to almost 0 near the edges of the square. Three circles of radius 0.5, 1 and 1.5, "
       "drawn on the surface in colour, are horizontal: each lies at a constant height.")


@figure("n2-gaussian-polar", size=(3.4, 2.4), view=(-55, 24), alt=ALT)
def gaussian(c):
    c.axes3((2.6, 2.6, 1.4))
    for t in L:
        c.path([(t, s, f(t, s)) for s in S], color="muted", width=0.35)
        c.path([(s, t, f(s, t)) for s in S], color="muted", width=0.35)
    a = np.linspace(0, 2 * math.pi, 121)
    for r in (0.5, 1.0, 1.5):
        z = math.exp(-r * r)
        c.path([(r * math.cos(t), r * math.sin(t), z) for t in a], color="accent", width=0.9)
