"""G12, Chapter 5, fig:lhaa-average.

The unit ellipse of the scalar product (1/4) x1 y1 + x2 y2, its images under the rotations by 120 and 240 degrees, and the
unit circle of the mean of the three scalar products.

The program averages the three matrices, checks 5/8 times the identity, the radius sqrt(8/5) = 1.265, and that the images
of the ellipse are the unit curves of the moved scalar products.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S = np.diag([0.25, 1.0])


def turn(d):
    a = math.radians(d)
    return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])


MOVED = [turn(d) @ S @ turn(d).T for d in (0, 120, 240)]
assert np.allclose(sum(MOVED) / 3, 5 / 8 * np.eye(2))
R = math.sqrt(8 / 5)
assert abs(R - 1.265) < 0.0005
T = np.linspace(0, 2 * math.pi, 181)[:-1]
CURVES = []
for d, m in zip((0, 120, 240), MOVED):
    pts = (turn(d) @ np.stack([2 * np.cos(T), np.sin(T)])).T
    assert np.allclose(np.einsum("ij,jk,ik->i", pts, m, pts), 1)
    CURVES.append(pts)
ALT = ("Three ellipses with the same center, turned by 120 degrees from one to the next, and a circle of a size between "
       "their short and long half-axes.")


@figure("g12-lhaa-average", size=(0.62 * FULL, 2.9), alt=ALT)
def picture(c):
    c.path([(-2.3, 0), (2.45, 0)], color="ink", width=0.5, arrow="->", layer=0)
    c.path([(0, -2.1), (0, 2.3)], color="ink", width=0.5, arrow="->", layer=0)
    c.label((2.45, 0), "x_1", pos="below", gap=3)
    c.label((0, 2.3), "x_2", pos="right", gap=3)
    for i, pts in enumerate(CURVES):
        c.path(pts, closed=True, color="ink" if i == 0 else "muted", width=1.1 if i == 0 else 0.8,
               dash="solid" if i == 0 else "dashed")
    c.circle((0, 0), R, color="accent", width=1.4)
    c.tick((2, 0), (0, 1))
    c.label((2, 0), "2", pos="below right", gap=2.4, size="footnotesize")
