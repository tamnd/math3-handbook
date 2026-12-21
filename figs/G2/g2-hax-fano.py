"""G2, Chapter 1, fig:hax-fano. The Fano plane.

The seven points are the centre 0 of a triangle, its corners 1, 2, 3 and the midpoints 4, 5, 6 of the opposite sides.
The seven lines are the three sides, the three medians and the circle through the midpoints. The numbers are those of
the Go model in Section 1.7. The program checks that two points lie on exactly one line, that two lines meet in
exactly one point, and that the midpoints lie on the inscribed circle.
"""

import math
from itertools import combinations

from mhb.figlib import figure

P = {1: (0.0, 0.0), 2: (2.0, 0.0), 3: (1.0, math.sqrt(3))}
P[4] = tuple((P[2][i] + P[3][i]) / 2 for i in range(2))
P[5] = tuple((P[1][i] + P[3][i]) / 2 for i in range(2))
P[6] = tuple((P[1][i] + P[2][i]) / 2 for i in range(2))
P[0] = (1.0, math.sqrt(3) / 3)
LINES = [{0, 1, 4}, {0, 2, 5}, {0, 3, 6}, {1, 2, 6}, {2, 3, 4}, {1, 3, 5}, {4, 5, 6}]
for p, q in combinations(P, 2):
    assert sum(1 for l in LINES if p in l and q in l) == 1
for l, m in combinations(LINES, 2):
    assert len(l & m) == 1
R = math.dist(P[0], P[4])
assert all(abs(math.dist(P[0], P[k]) - R) < 1e-12 for k in (4, 5, 6))

ALT = ("An equilateral triangle with its three medians, which meet at the centre, and the circle inscribed in the "
       "triangle, which passes through the midpoints of the sides. The corners are numbered 1, 2, 3, the midpoints "
       "4, 5, 6 and the centre 0. The six segments and the circle are the seven lines of the Fano plane.")

POS = {0: 60, 1: "below left", 2: "below right", 3: "above", 4: "above right", 5: "above left",
       6: "below"}


@figure("g2-hax-fano", size=(2.4, 2.2), alt=ALT)
def fano(c):
    c.circle(P[0], R, color="series2", width=1.0)
    for a, b in ((1, 2), (2, 3), (1, 3), (1, 4), (2, 5), (3, 6)):
        c.segment(P[a], P[b], color="series1")
    for k, p in P.items():
        c.point(p, str(k), pos=POS[k], halo=k == 0)
