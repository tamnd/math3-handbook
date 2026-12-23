"""G9, Chapter 2, fig:trnv-fold-cusp. A fold and a cusp.

(a) The surface Y = y^2 in the space of (x, y, Y) and its projection along the y-direction to a screen. The line through
the point (0.35, 0.49) of the screen meets the surface at y = -0.7 and y = 0.7. (b) The critical set x = 3y^2 of the map
f(x, y) = (x, y^3 - xy). (c) Its image 4X^3 = 27Y^2. The program checks that the determinant of the derivative vanishes on
the drawn curve, that its image satisfies the equation, and counts the preimages of the two marked points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

YS = np.linspace(-0.82, 0.82, 121)
FOLD = np.array([[3 * y * y, y] for y in YS])
IMAGE = np.array([[x, y ** 3 - x * y] for x, y in FOLD])
assert np.allclose(3 * FOLD[:, 1] ** 2 - FOLD[:, 0], 0)
assert np.allclose(4 * IMAGE[:, 0] ** 3, 27 * IMAGE[:, 1] ** 2)


def preimages(p):
    return sum(abs(z.imag) < 1e-9 for z in np.roots([1, 0, -p[0], -p[1]]))


THREE, ONE = (1.55, 0.0), (-0.45, 0.0)
assert preimages(THREE) == 3 and preimages(ONE) == 1

ALT = ("Three panels. On the left, a surface bent like a channel in front of an upright screen. The upper part of the screen "
       "is shaded and marked 2, the lower part is marked 0, and a dashed line goes through the surface twice to a dot on the "
       "screen. In the middle, a parabola that opens to the right. On the right, a curve with a cusp that points to the "
       "left, with the number 3 inside and the number 1 outside.")
BACK = 1.75


@figure("g9-trnv-fold-cusp", size=(FULL, 2.2), panels=3, share=False, ratios=(1.25, 1, 1), alt=ALT)
def fold_cusp(a, b, c):
    a.camera = cam = Camera(-62, 24)
    light = cam.eye + 0.9 * cam.up + 0.9 * cam.right
    light /= np.linalg.norm(light)
    a.path([(-0.9, BACK, -0.55), (0.9, BACK, -0.55), (0.9, BACK, 1.05), (-0.9, BACK, 1.05)], color="muted", width=0.5,
           closed=True)
    a.path([(-0.9, BACK, 0), (0.9, BACK, 0), (0.9, BACK, 1.05), (-0.9, BACK, 1.05)], color=None, closed=True,
           fill=tint("series1", 0.85))
    a.path([(-0.9, BACK, 0), (0.9, BACK, 0)], color="series2", width=1.5)
    p = lambda y: (0.35, y, 0.49)
    a.label((0.05, BACK, 0.85), "2", pos="center")
    a.label((0.55, BACK, -0.28), "0", pos="center")
    items = []
    ys = np.linspace(-1, 1, 25)
    for y0, y1 in zip(ys[:-1], ys[1:]):
        q = np.array([(-0.9, y0, y0 * y0), (0.9, y0, y0 * y0), (0.9, y1, y1 * y1), (-0.9, y1, y1 * y1)])
        m = (y0 + y1) / 2
        n = np.array([0, -2 * m, 1]) / math.hypot(1, 2 * m)
        items.append((cam.depth(q.mean(axis=0)), q, tint("series1", 0.8 - 0.42 * abs(n @ light))))
    for _, q, fill in sorted(items, key=lambda it: it[0]):
        a.path(q, color=fill, width=0.2, closed=True, fill=fill, opacity=0.85)
    a.path([(-0.9, 0, 0), (0.9, 0, 0)], color="series2", width=1.5)
    a.path([p(-1.25), p(BACK)], color="ink", width=0.8, dash="dashed")
    for y in (-0.7, 0.7, BACK):
        a.point(p(y), color="ink")
    for ax, name in ((b, ("x", "y")), (c, ("X", "Y"))):
        ax.view(-1.0, 2.45, -1.75, 1.75)
        ax.path([(-0.9, 0), (2.25, 0)], color="muted", width=0.6, arrow="->")
        ax.path([(0, -1.55), (0, 1.5)], color="muted", width=0.6, arrow="->")
        ax.label((2.25, 0), name[0], pos="below", size="footnotesize", gap=4)
        ax.label((0, 1.45), name[1], pos="left", size="footnotesize", gap=4)
    b.curve([tuple(q) for q in FOLD], color="series2")
    b.label((1.35, math.sqrt(0.45)), "S(f)", pos="above", color="series2", gap=5)
    c.region([tuple(q) for q in IMAGE], color="series1", k=0.8)
    c.curve([tuple(q) for q in IMAGE], color="series2")
    c.label((1.55, 0), "3", pos="above", gap=3)
    c.label((-0.5, 0), "1", pos="above", gap=3)
    for ax in (b, c):
        ax.point((0, 0), color="ink")
