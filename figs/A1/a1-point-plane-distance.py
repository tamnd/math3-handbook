"""A1, Chapter 1, fig:point-plane-distance.

The distance from q = (1,1,1) to the plane 2x + 3y + 6z = 6 is 5/7, measured along the normal.

The method: the foot is f = q - ((n . q - 6) / |n|^2) n = (39/49, 34/49, 19/49); the program checks that f lies
on the plane, that q - f is parallel to n, and that the distance |n . q - 6| / |n| is 5/7.
"""

from fractions import Fraction as F

import numpy as np

from mhb.figlib import figure

P, Q, R = np.array([3, 0, 0]), np.array([0, 2, 0]), np.array([0, 0, 1])
N = (2, 3, 6)
X = (1, 1, 1)
T = F(sum(a * b for a, b in zip(N, X)) - 6, sum(a * a for a in N))          # 5/49
FOOT = tuple(x - T * a for x, a in zip(X, N))
assert T == F(5, 49) and FOOT == (F(39, 49), F(34, 49), F(19, 49))
assert sum(a * b for a, b in zip(N, FOOT)) == 6
assert F(abs(sum(a * b for a, b in zip(N, X)) - 6)) / 7 == F(5, 7) and sum(a * a for a in N) == 49
N, X, FOOT = np.array(N, float), np.array(X, float), np.array([float(t) for t in FOOT])


def right_mark(c, at, d1, d2, size=0.2):
    """The small square of a right angle at `at` between the directions d1 and d2, drawn in space."""
    a = at + size * d1 / np.linalg.norm(d1)
    b = a + size * d2 / np.linalg.norm(d2)
    c.path([a, b, at + size * d2 / np.linalg.norm(d2)], width=0.5)     # on top: the mark touches the arrow


ALT = ("Axes x, y, z and a shaded triangle with corners p = P, Q and R on the axes. Above it is q = (1, 1, 1). An "
       "arrow q minus p runs from P to q, and a bold segment marked 5/7 drops from q to a dot on the plane, with a "
       "right-angle mark.")


@figure("a1-point-plane-distance", size=(3.5, 2.5), view=(35, 14), alt=ALT)
def distance(c):
    c.axes3((3.9, 2.6, 2.0))
    c.polygon3([P, Q, R], k=0.85, opacity=0.85, edge="accent")
    c.arrow3(P, X)
    c.label(P + 0.45 * (X - P), r"\mathbf{q} - \mathbf{p}", pos="below", halo=True)
    c.segment3(FOOT, X, color="accent", width=1.2)
    right_mark(c, FOOT, N, P - FOOT)
    c.label((FOOT + X) / 2, r"\tfrac57", pos="right", color="accent")
    c.point(X)
    c.label(X, r"\mathbf{q} = (1,1,1)", pos="above right", halo=True)
    c.point(FOOT, r=1.4)
    c.point(P, r"\mathbf{p} = P", pos="below")
    c.point(Q, "Q", pos="below right")
    c.point(R, "R", pos="left")
