"""C5, Chapter 11, fig:krn-opening. The two simulated rings of Chapter 7 (150 points on each circle of radius 1 and
3, noise 0.1 in the radius, seed 20261223). Left: in the plane no line separates them; the circle of radius 2 does.
Right: the feature map (x1, x2) -> (x1, x2, x1^2 + x2^2) lifts the points onto the paraboloid, and the plane z = 4
separates them, since z is at most 1.75 on the inner ring and at least 7.31 on the outer ring. The height is drawn
at a third of its size. The program checks the two bounds."""

import math

import numpy as np

from _kmc import mark
from _krn import ring_data
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

X, Y = ring_data()
Z = (X ** 2).sum(1)
assert round(Z[Y > 0].max(), 2) == 1.75 and round(Z[Y < 0].min(), 2) == 7.31
H = 1 / 3          # the drawn height of z
CUT = 4.0

ALT = ("Two panels. Left: the points of two circles in the plane, of radii 1 and 3, and a dashed circle of radius 2 "
       "between them. Right: the same points lifted onto a bowl-shaped surface, the inner circle low and the outer "
       "circle high, with a flat square at height 4 between the two groups, meeting the bowl in a circle.")


def circle3(r, z, n=96):
    return [(r * math.cos(t), r * math.sin(t), H * z) for t in np.linspace(0, 2 * math.pi, n + 1)]


@figure("c5-krn-opening", size=(FULL, 2.7), panels=2, alt=ALT)
def opening(a, b):
    a.view(-3.5, 3.5, -3.5, 3.5)
    for x, yy in zip(X, Y):
        mark(a, x, 0 if yy > 0 else 1, r=1.0)
    a.circle((0, 0), 2.0, color="ink", width=0.8, dash="dashed")
    a.caption = "the rings in the plane"
    b.camera = Camera(azimuth=-60, elevation=18)
    for r in (1.0, 2.0, 3.0):
        b.path(circle3(r, r * r), color="light", width=0.4)
    for t in np.linspace(0, 2 * math.pi, 9)[:-1]:
        b.path([(s * math.cos(t), s * math.sin(t), H * s * s) for s in np.linspace(0, 3.3, 30)], color="light",
               width=0.4)
    q = 3.4
    b.path([(-q, -q, H * CUT), (q, -q, H * CUT), (q, q, H * CUT), (-q, q, H * CUT)], color="muted", width=0.5,
           dash="dashed", closed=True)
    b.path(circle3(2.0, CUT), color="ink", width=0.8)
    for x, z, yy in zip(X, Z, Y):
        mark(b, (x[0], x[1], H * z), 0 if yy > 0 else 1, r=1.0)
    b.label((q, -q, H * CUT), "z = 4", pos="right", color="muted", size="scriptsize")
    b.caption = r"lifted by $(x_1, x_2) \mapsto (x_1, x_2, x_1^2 + x_2^2)$"
