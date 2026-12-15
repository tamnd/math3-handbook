"""N3, Chapter 1, fig:ms-opening.

The points of the plane at distance at most 1 from the origin, for three distances on one grid: the taxicab distance
(a square on its corner), the Euclidean distance (a disc) and the maximum distance (a square). The point q = (0.6, 0.6)
lies in two of the three sets and not in the third.

The method: each boundary is a closed polygon or circle; the program checks that each drawn boundary point is at
distance 1 from the origin in its own distance, that the three sets are nested, and the three distances of q.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIAMOND = [(1, 0), (0, 1), (-1, 0), (0, -1)]
SQUARE = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
CIRCLE = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
assert all(abs(x) + abs(y) == 1 for x, y in DIAMOND)
assert all(max(abs(x), abs(y)) == 1 for x, y in SQUARE)
assert all(abs(math.hypot(x, y) - 1) < 1e-12 for x, y in CIRCLE)
for t in np.linspace(0, 2 * math.pi, 361):
    x, y = math.cos(t), math.sin(t)
    assert max(abs(x), abs(y)) <= 1 + 1e-12 <= abs(x) + abs(y) + 2e-12
Q = (0.6, 0.6)
assert abs(sum(map(abs, Q)) - 1.2) < 1e-12 and abs(math.hypot(*Q) - 0.8485) < 1e-4 and max(Q) == 0.6
ALT = ("A grid of the plane from -1.5 to 1.5 with the origin marked. Three nested shapes are drawn around the origin: "
       "a square standing on a corner with corners at (1, 0), (0, 1), (-1, 0) and (0, -1), labelled d_1; the disc "
       "of radius 1, labelled d_2; and the square with corners at (1, 1), (-1, 1), (-1, -1) and (1, -1), labelled "
       "d_infinity. The point q = (0.6, 0.6) is marked: it lies inside the disc and the outer square but outside "
       "the square on its corner.")


@figure("n3-ms-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    R = 1.5
    c.view(-R - 0.1, R + 0.1, -R - 0.1, R + 0.1)
    c.grid(-R, R, -R, R, step=0.5)
    c.path([(-R, 0), (R, 0)], color="muted", width=0.5)
    c.path([(0, -R), (0, R)], color="muted", width=0.5)
    c.region(SQUARE, color="series1", k=0.9)
    c.path(SQUARE, color="series1", width=1.0, closed=True)
    c.path(CIRCLE, color="series2", width=1.0, dash="dashed", closed=True)
    c.path(DIAMOND, color="series3", width=1.0, dash="dotted", closed=True)
    c.label((1, -1), r"d_\infty", pos="below right", color="series1")
    c.label((math.cos(-0.9), math.sin(-0.9)), r"d_2", pos="below right", color="series2")
    c.label((0.5, -0.5), r"d_1", pos="above left", color="series3")
    c.point((0, 0), "0", pos="below left")
    c.point(Q, "q", pos="above right")
    c.label((1, 0), "1", pos="below right", size="footnotesize")
    c.label((0, 1), "1", pos="above left", size="footnotesize")
