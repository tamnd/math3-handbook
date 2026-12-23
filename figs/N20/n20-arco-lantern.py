"""N20, Chapter 3, fig:arco-lantern. Two lanterns of Schwarz in the cylinder of radius 1 and height 1.

Each circle has 10 corners, and each circle is turned by half a step against the one below. The program computes the corners
and the areas of the triangles, and compares the sums with 2 m sin(pi/m) sqrt(1 + n^2 (1 - cos(pi/m))^2). It draws the
triangles that face the eye, from the back to the front, and the polygon at the top.
"""

import math

import numpy as np

from mhb.figlib import FILL, FULL, figure, tint

M = 10


def corner(i, j, n):
    s = math.pi * (2 * i + j) / M
    return np.array([math.cos(s), math.sin(s), j / n])


def triangles(n):
    """The 2 M n triangles, each with its normal vector turned outward."""
    out = []
    for j in range(n):
        for i in range(M):
            p, q = corner(i, j, n), corner(i + 1, j, n)
            r, s = corner(i, j + 1, n), corner(i + 1, j + 1, n)
            for t in ((p, q, r), (q, s, r)):
                v = np.cross(t[1] - t[0], t[2] - t[0])
                assert v[:2] @ (t[0] + t[1] + t[2])[:2] > 0
                out.append((np.array(t), v))
    return out


def area(n):
    return sum(np.linalg.norm(v) / 2 for _, v in triangles(n))


for n, value in ((10, 6.88), (30, 10.98)):
    formula = 2 * M * math.sin(math.pi / M) * math.hypot(1, n * (1 - math.cos(math.pi / M)))
    assert math.isclose(area(n), formula) and abs(formula - value) < 0.005
ALT = ("Two panels. Both show a polyhedron close to a cylinder, with a regular polygon of 10 sides at the top and a side made "
       "of bands of triangles. (a) 10 bands, and the side has shallow folds. (b) 30 bands of flat triangles, and the side has "
       "sharp folds, so that its area is much larger.")


@figure("n20-arco-lantern", size=(FULL * 0.95, 2.1), panels=2, view=(-55, 24), alt=ALT)
def draw(one, two):
    light = np.array([-0.35, -0.55, 0.76])
    for canvas, n in ((one, 10), (two, 30)):
        eye = canvas.camera.eye
        seen = sorted(((t.mean(axis=0) @ eye, t, v / np.linalg.norm(v)) for t, v in triangles(n) if v @ eye > 1e-9),
                      key=lambda x: x[0])
        for _, t, v in seen:
            canvas.path(t, closed=True, color="ink", width=0.4 if n == 10 else 0.25, layer=FILL,
                        fill=tint("accent", round(0.35 + 0.55 * max(v @ light, 0), 3)))
        canvas.path([corner(i, n, n) for i in range(M)], closed=True, color="ink", width=0.6, layer=FILL,
                    fill=tint("accent", 0.92))
