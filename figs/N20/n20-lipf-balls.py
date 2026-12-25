"""N20, Chapter 2, fig:lipf-balls. Discs that keep a common point when their centers move closer to each other.

Three unit discs around the corners of a triangle with the sides sqrt 3 have the center as the only common point. The centers
move to (0, 0), (1.5, 0) and (0, 0.8), and no distance becomes larger. The program checks the distances, that the first three
discs have only one common point, and that (0.75, 0.4) has the distance 0.85 from the new centers.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = [np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in (210, 330, 90)]
Y = [np.array(p) for p in ((0.0, 0.0), (1.5, 0.0), (0.0, 0.8))]
M = np.array([0.75, 0.4])
for i in range(3):
    j = (i + 1) % 3
    assert math.isclose(np.linalg.norm(X[i] - X[j]), math.sqrt(3))
    assert np.linalg.norm(Y[i] - Y[j]) < math.sqrt(3)
    assert math.isclose(np.linalg.norm(Y[i] - M), 0.85)
assert np.allclose(sum(X), 0)
assert np.allclose(sorted(np.linalg.norm(Y[i] - Y[(i + 1) % 3]) for i in range(3)), [0.8, 1.5, 1.7])


def reach(p, u, centers):
    """The largest t for which p + t u is in all unit discs around the centers; p is in all of them."""
    out = []
    for c in centers:
        w = p - c
        b = float(w @ u)
        out.append(-b + math.sqrt(max(b * b - float(w @ w) + 1, 0)))
    return min(out)


DIRS = [np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 361)[:-1]]
assert max(reach(np.zeros(2), u, X) for u in DIRS) < 1e-9
COMMON = [M + reach(M, u, Y) * u for u in DIRS]
for p in COMMON:
    assert max(np.linalg.norm(p - c) for c in Y) <= 1 + 1e-9
ALT = ("Two panels. (a) Three circles of equal radius around the corners of an equilateral triangle. They meet in one point, "
       "the center of the triangle. (b) Three circles of the same radius around the corners of a triangle with a right angle. "
       "The region common to all three discs is shaded, and a dot in it is the midpoint of the longest side.")


@figure("n20-lipf-balls", size=(FULL * 0.95, 2.4), panels=2, share=True, alt=ALT)
def draw(one, two):
    for c, pts, name in ((one, X, "x"), (two, Y, "y")):
        for p in pts:
            c.circle(p, 1, color="muted", width=0.9)
        c.path([tuple(p) for p in pts], color="ink", width=0.6, closed=True)
        c.points([tuple(p) for p in pts], r=1.9)
    one.label(X[0], "x_1", pos="below left")
    one.label(X[1], "x_2", pos="below right")
    one.label(X[2], "x_3", pos="above")
    one.point((0, 0), color="accent", r=2.4)
    one.label((0, 0), "0", pos=30, color="accent", gap=7)
    two.region(COMMON, color="accent", k=0.65, edge="accent", width=1.2)
    two.label(Y[0], "y_1", pos="left", gap=4)
    two.label(Y[1], "y_2", pos="below right")
    two.label(Y[2], "y_3", pos="left", gap=4)
    two.point(M, r=2.4)
