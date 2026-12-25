"""N20, Chapter 10, fig:vrfd-monotonicity. The quotient of the area in B(x, r) and pi r^2 for three stationary surfaces.

Plane: 1. Catenoid x1^2 + x2^2 = cosh^2 x3 with x = (1, 0, 0): the integral over the height of the part of each circle in the ball.
Three half-planes with angles of 120 degrees and x on one of them at the distance 1 from the edge: segments of discs. The program
compares the catenoid with the values of the table in the text and the half-planes with a count on a grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def catenoid(r, n=20001):
    z = np.linspace(-r, r, n)
    z = (z[1:] + z[:-1]) / 2
    c = np.cosh(z)
    w = 2 * np.arccos(np.clip((c * c + 1 + z * z - r * r) / (2 * c), -1, 1))
    return float((c * c * w).sum() * 2 * r / (n - 1) / (math.pi * r * r))


for r, v in ((0.1, 1.001), (1, 1.113), (2, 1.455), (5, 1.749), (10, 1.875), (20, 1.948)):
    assert abs(catenoid(r) - v) < 6e-4, (r, catenoid(r))


def segment(s, d):
    """The area of the part of a disc of radius s beyond a line at the distance d from its center."""
    return s * s * math.acos(d / s) - d * math.sqrt(s * s - d * d) if s > d else 0.0


def halves(r):
    area = math.pi * r * r - segment(r, 1)
    if r > 1:
        area += 2 * segment(math.sqrt(r * r - 0.75), 0.5)
    return area / (math.pi * r * r)


g = (np.arange(4000) + 0.5) / 4000
for r in (1.5, 4.0):
    s, t = np.meshgrid(r * 3 * g, r * (2 * g - 1), indexing="ij")
    cell = (3 * r / 4000) * (2 * r / 4000)
    own = ((s - 1) ** 2 + t * t < r * r).sum() * cell
    other = ((s * s + s + 1) + t * t < r * r).sum() * cell
    assert abs((own + 2 * other) / (math.pi * r * r) - halves(r)) < 2e-3
for f in (catenoid, halves):
    v = [f(r) for r in np.linspace(0.05, 12, 200)]
    assert all(q >= p - 1e-6 for p, q in zip(v, v[1:]))
assert halves(1) == 1 and 1.4 < halves(10) < 1.5 and abs(halves(1e4) - 1.5) < 1e-3
ALT = ("Three curves over r from 0 to 10. The curve of the plane is the horizontal line at height 1. The curve of the "
       "catenoid rises at once, reaches about 1.45 at r = 2 and then bends towards 2. The curve of the three half-planes stays at 1 up to r = 1 "
       "and then rises towards one and a half. Dashed lines mark the heights three halves and 2.")


@figure("n20-vrfd-monotonicity", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 10, 0.8, 2, xlabel="r", ylabel="", xticks=[1, 2, 4, 6, 8, 10], yticks=[1, 1.5, 2], origin=(0, 0.8), over=0.1)
    for y in (1.5, 2):
        c.segment((0, y), (10, y), color="muted", width=0.5, dash="dashed")
    r = np.concatenate([np.linspace(0.02, 3, 90), np.linspace(3.1, 10, 40)])
    c.path([(0, 1), (10, 1)], color="series1", width=1.3)
    c.path([(0, 1)] + [(x, catenoid(x, 4001)) for x in r], color="series2", width=1.3)
    c.path([(0, 1), (1, 1)] + [(x, halves(x)) for x in r if x > 1], color="series3", width=1.3, dash="densely dashed")
    c.text((8, 1), "plane", pos="below", color="series1", gap=3)
    c.text((7, catenoid(7)), "catenoid", pos="below", color="series2", gap=6)
    c.text((6, halves(6)), "three half-planes", pos="below", color="series3", gap=6)
