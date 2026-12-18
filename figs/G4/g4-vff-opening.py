"""G4, Chapter 5, fig:vff-opening.

Three panels. (a) The unit sphere S^2 with the rotation field X(x, y, z) = (-y, x, 0) drawn as arrows at points of
four circles of latitude; it vanishes at the two poles. (b) The torus of revolution with the radii 2 and 0.75 and
the field d/du + 0.5 d/dv of the angle coordinates of @eq:smf-torus, which has no zero. (c) The flat torus as the
unit square with opposite sides glued, with the constant field (1, sqrt 2) as arrows and one integral curve for
t in [0, 6], whose pieces start to fill the square.

The program checks that each arrow of (a) is tangent to the sphere, that the field of (b) is nowhere zero on a grid
of the torus (its length is at least 1.25), and that the curve of (c) meets more than half of the cells of a
10 x 10 grid.
"""

import math

import numpy as np

from g4kit import Scene, grid, partials, sphere, torus
from mhb.figlib import FULL, figure

LATS = [math.radians(d) for d in (-50, -15, 20, 55)]
SP = [(sphere(u, v), np.array([-sphere(u, v)[1], sphere(u, v)[0], 0.0])) for v in LATS
      for u in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
for p, x in SP:
    assert abs(p @ x) < 1e-12
TP = []
for u in np.linspace(0, 2 * math.pi, 16, endpoint=False):
    for v in np.linspace(0, 2 * math.pi, 8, endpoint=False):
        xu, xv = partials(torus, u, v)
        w = xu + 0.5 * xv
        assert np.linalg.norm(w) > 1.25 - 1e-9
        TP.append((torus(u, v), w))
R2 = math.sqrt(2)
CURVE = [np.array([t % 1.0, (R2 * t) % 1.0]) for t in np.linspace(0, 6, 2401)]
assert len({(int(p[0] * 10), int(p[1] * 10)) for p in CURVE}) > 50


def pieces(pts):
    out, run = [], [pts[0]]
    for p, q in zip(pts[:-1], pts[1:]):
        if np.linalg.norm(q - p) > 0.5:
            out.append(run)
            run = []
        run.append(q)
    out.append(run)
    return [r for r in out if len(r) > 1]


S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
T = grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 48, 24)
ALT = ("Three panels. On the left, a sphere covered with arrows that circle around its vertical axis, longer near "
       "the equator and shorter near the poles. In the middle, a doughnut with arrows that wind around it in a slanted "
       "direction. On the right, a square with many parallel slanted arrows and the slanted pieces of one line "
       "crossing it.")


@figure("g4-vff-opening", size=(FULL, 2.0), panels=3, view=(-60, 28), ratios=(1, 1.35, 1), share=False, alt=ALT)
def opening(a, b, c):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.35, 0.88))
    for p, x in SP:
        s.arrow(p * 1.01, p * 1.01 + 0.32 * x, color="series1", width=0.6)
    s.draw()
    s = Scene(a)
    s.dot(np.array([0, 0, 1.01]), r=0.04)
    s.draw()
    a.label((0, 0, -1.05), "S^2", pos="below", gap=8, halo=True)
    s = Scene(b)
    s.surface(T, color="series3", edge="series3", width=0.04, k=(0.35, 0.88))
    for p, w in TP:
        s.arrow(p, p + 0.22 * w / np.linalg.norm(w), color="series1", width=0.6)
    s.draw()
    b.label((0, -2.75, -0.75), "T^2", pos="below")
    c.view(-0.08, 1.08, -0.08, 1.08)
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6, closed=True)
    for r in pieces(CURVE):
        c.path(r, color="series2", width=0.7)
    d = np.array([1, R2]) / math.sqrt(3)
    for i in range(5):
        for j in range(5):
            p = np.array([0.1 + 0.2 * i, 0.1 + 0.2 * j])
            c.arrow(p - 0.06 * d, p + 0.06 * d, color="series1", width=0.6)
