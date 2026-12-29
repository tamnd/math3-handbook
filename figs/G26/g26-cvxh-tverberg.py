"""G26, Chapter 1, fig:cvxh-tverberg. Seven points in the plane split into three parts whose hulls meet.

The points are x_1 = (1, 5), x_2 = (2, 2), x_3 = (4, 1), x_4 = (6, 1), x_5 = (6, 4), x_6 = (5, 6), x_7 = (4, 7), the
corners of a convex heptagon. The program of the chapter (examples/G26/helly) finds the parts {x_1, x_4, x_6},
{x_2, x_5} and {x_3, x_7}, with the common point (4, 3). The program here checks that (4, 3) lies on both segments
and inside the triangle, and that the seven points are in convex position with no three on a line.
"""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import FULL, figure, tint

X = [(1, 5), (2, 2), (4, 1), (6, 1), (6, 4), (5, 6), (4, 7)]
Q = (4, 3)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


assert all(cross(*t) != 0 for t in combinations(X, 3))
assert all(cross(X[i], X[(i + 1) % 7], X[(i + 2) % 7]) > 0 for i in range(7))
T = [X[0], X[3], X[5]]
assert all(cross(T[i], T[(i + 1) % 3], Q) > 0 for i in range(3))
for i, j in ((1, 4), (2, 6)):
    assert cross(X[i], X[j], Q) == 0 and min(X[i][0], X[j][0]) <= Q[0] <= max(X[i][0], X[j][0])
POS = ("left", "below left", "below", "below right", "right", "above right", "above")

ALT = ("Seven points on a convex curve, numbered around it. The triangle on points 1, 4 and 6 is shaded. The segment "
       "from point 2 to point 5 and the segment from point 3 to point 7 cross at a marked point, and this point lies "
       "inside the triangle.")


@figure("g26-cvxh-tverberg", size=(FULL * 0.45, 2.1), alt=ALT)
def tverberg(c):
    c.view(0.0, 7.0, 0.2, 7.8)
    c.region(T, color="series1", edge="series1")
    c.segment(X[1], X[4], color="series2", width=1.2)
    c.segment(X[2], X[6], color="series3", width=1.2)
    for i, x in enumerate(X):
        c.point(x, rf"x_{i + 1}", pos=POS[i])
    c.point(Q, color="ink", hollow=True, r=2.4)
