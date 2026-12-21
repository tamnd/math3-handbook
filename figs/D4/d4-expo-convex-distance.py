"""D4, Chapter 7, fig:expo-convex-distance. The convex distance from a point to a set in a product of two spaces.

The method: the space is {1, ..., 5} x {1, ..., 5}, the set is A = {(1, 3), (3, 1), (5, 5)} and the point is
x = (3, 3). For y in A the vector of the coordinates where y differs from x is (1, 0), (0, 1) and (1, 1). The convex
distance d_T(x, A) is the least length of a point of the convex hull of these vectors. The program finds it by a
search over the weights in steps of 1/200, checks that it is 1/sqrt(2) = 0.7071 at the weights (1/2, 1/2, 0), and
that the Hamming distance from x to A is 1.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure

A = [(1, 3), (3, 1), (5, 5)]
X = (3, 3)
U = [tuple(int(a != b) for a, b in zip(y, X)) for y in A]
STEPS = 200
BEST = min((math.hypot(sum(w * u[0] for w, u in zip(ws, U)), sum(w * u[1] for w, u in zip(ws, U))), ws)
           for i in range(STEPS + 1) for j in range(STEPS + 1 - i)
           for ws in [(i / STEPS, j / STEPS, (STEPS - i - j) / STEPS)])
assert U == [(1, 0), (0, 1), (1, 1)]
assert abs(BEST[0] - 1 / math.sqrt(2)) < 1e-12 and BEST[1] == (0.5, 0.5, 0.0)
assert min(sum(a != b for a, b in zip(y, X)) for y in A) == 1

ALT = ("Two panels. Left: a 5 by 5 grid of points, the product of two spaces with 5 points each. The set A has the "
       "three points (1, 3), (3, 1) and (5, 5), and the point x is (3, 3). Right: the vectors (1, 0), (0, 1) and "
       "(1, 1) of the coordinates where the points of A differ from x, their convex hull, a triangle, and the "
       "shortest segment from the origin to the triangle, of length 1/sqrt(2), about 0.71. The Hamming distance "
       "from x to A is 1.")


@figure("d4-expo-convex-distance", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def convex_distance(left, right):
    for i, j in product(range(1, 6), repeat=2):
        if (i, j) not in A and (i, j) != X:
            left.point((i, j), color="light", r=1.2)
    for y in A:
        left.point(y, color="accent", r=2.0)
        left.segment(X, y, color="muted", width=0.4, dash="dashed")
    left.point(X, label="x", pos="below right", color="ink", hollow=True, r=2.0)
    left.label((5, 5), "A", pos="above right", size="footnotesize")
    left.label((3, 0.4), r"\Omega_1", pos="below", size="footnotesize")
    left.label((0.4, 3), r"\Omega_2", pos="left", size="footnotesize")
    right.axes(0, 1.25, 0, 1.25, xlabel="", ylabel="", xticks=[1], yticks=[1])
    right.region([(1, 0), (0, 1), (1, 1)], color="light", edge="muted", width=0.5)
    for u in U:
        right.point(u, color="accent", r=2.0)
    right.segment((0, 0), (0.5, 0.5), color="ink", width=1.0)
    right.point((0.5, 0.5), color="ink", r=1.4)
    right.label((0.3, 0.3), r"1/\sqrt{2}", pos="below right", size="footnotesize")
