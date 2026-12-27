"""P7, Chapter 12, fig:cvlm-anderson. A normal density in the plane and a convex symmetric set, at its place and moved.
The program computes the two masses by a sum over a grid, and checks that a finer grid gives the same three digits.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

COV = np.array([[1.0, 0.45], [0.45, 0.7]])
HALF = [(1.5, 0.3), (0.9, 1.1), (-0.6, 1.2)]
SET = HALF + [(-x, -y) for x, y in HALF]
MOVE = (1.4, 0.8)
MOVED = [(x + MOVE[0], y + MOVE[1]) for x, y in SET]


def mass(corners, step):
    t = (np.arange(round(10 / step)) + 0.5) * step - 5
    x, y = np.meshgrid(t, t)
    inv = np.linalg.inv(COV)
    dens = np.exp(-(inv[0, 0] * x * x + 2 * inv[0, 1] * x * y + inv[1, 1] * y * y) / 2) / (2 * math.pi * math.sqrt(np.linalg.det(COV)))
    inside = np.ones_like(x, dtype=bool)
    for (x0, y0), (x1, y1) in zip(corners, corners[1:] + corners[:1]):
        inside &= (x1 - x0) * (y - y0) - (y1 - y0) * (x - x0) >= 0
    return float((dens * inside).sum()) * step * step


for (x0, y0), (x1, y1), (x2, y2) in zip(SET, SET[1:] + SET[:1], SET[2:] + SET[:2]):   # the set is convex
    assert (x1 - x0) * (y2 - y1) - (y1 - y0) * (x2 - x1) > 0
MASS = [mass(SET, 0.01), mass(MOVED, 0.01)]
assert abs(MASS[0] - 0.662) < 5e-4 and abs(MASS[1] - 0.343) < 5e-4, MASS
assert all(abs(a - mass(s, 0.005)) < 2e-4 for a, s in zip(MASS, (SET, MOVED)))
ROOT = np.linalg.cholesky(COV)
LEVELS = [[tuple(float(v) for v in ROOT @ (r * math.cos(t), r * math.sin(t))) for t in np.linspace(0, 2 * math.pi, 121)]
          for r in (0.5, 1.0, 1.5, 2.0)]

ALT = ("Four ellipses around 0 that lean to the right, and a tinted hexagon. (a) The hexagon has its centre at 0 and covers the inner "
       "ellipses. (b) The same hexagon has moved up and to the right, and an arrow goes from 0 to its new centre. It covers only a "
       "part of the inner ellipses.")


@figure("p7-cvlm-anderson", size=(FULL, 2.2), panels=2, alt=ALT)
def anderson(a, b):
    for c, corners in ((a, SET), (b, MOVED)):
        c.view(-2.6, 3.1, -2.1, 2.3)
        c.polygon(corners, fill=tint("accent", 0.8), color="accent", width=1.2)
        for pts in LEVELS:
            c.path(pts, color="muted", width=0.6)
        c.point((0, 0), r=1.4)
    a.label((-1.05, 0.85), "C", pos="center", color="accent")
    b.arrow((0, 0), MOVE, width=0.9)
    b.label((MOVE[0] - 1.05, MOVE[1] + 0.85), "C - \\theta", pos="center", color="accent")
    a.caption = "at its place"
    b.caption = "moved"
