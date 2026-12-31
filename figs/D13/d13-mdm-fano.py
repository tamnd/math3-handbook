"""D13, Chapter 10, fig:mdm-fano. The seven points of the Fano matroid with the coordinates of prop:mdm-fano: the
corners 1, 2, 3 are the unit vectors, the midpoints 4, 5, 6 of the sides are (1,1,0), (1,0,1), (0,1,1), and the center
7 is (1,1,1). Checked: the six straight lines are the triples whose third column is the sum of the other two over the
integers, the circle is the triple 456 with determinant -2, and each other triple has determinant 1 or -1."""

import math
from itertools import combinations

from mhb.figlib import figure

COORD = {1: (1, 0, 0), 2: (0, 1, 0), 3: (0, 0, 1), 4: (1, 1, 0), 5: (1, 0, 1), 6: (0, 1, 1), 7: (1, 1, 1)}
LINES = [(1, 2, 4), (1, 3, 5), (2, 3, 6), (1, 6, 7), (2, 5, 7), (3, 4, 7)]


def det(u, v, w):
    return (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0])
            + u[2] * (v[0] * w[1] - v[1] * w[0]))


for t in combinations(range(1, 8), 3):
    d = det(*(COORD[i] for i in t))
    if t in LINES:
        assert d == 0 and any(all(COORD[t[k]][j] == sum(COORD[t[m]][j] for m in range(3) if m != k)
                                  for j in range(3)) for k in range(3))
    elif t == (4, 5, 6):
        assert d == -2
    else:
        assert d in (1, -1)

S3 = math.sqrt(3)
P = {1: (0.0, 0.0), 2: (2.0, 0.0), 3: (1.0, S3), 4: (1.0, 0.0), 5: (0.5, S3 / 2), 6: (1.5, S3 / 2),
     7: (1.0, S3 / 3)}
for a, b, c in LINES:
    (x1, y1), (x2, y2), (x3, y3) = P[a], P[b], P[c]
    assert abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)) < 1e-9
INR = S3 / 3
assert all(abs(math.dist(P[7], P[i]) - INR) < 1e-9 for i in (4, 5, 6))

ALT = ("A triangle with corners 1 (1,0,0) at the bottom left, 2 (0,1,0) at the bottom right and 3 (0,0,1) at the top. "
       "The midpoints of the sides are 4 (1,1,0) at the bottom, 5 (1,0,1) on the left and 6 (0,1,1) on the right. "
       "The center 7 is (1,1,1). The three sides and the three lines from a corner through the center are solid. "
       "A dashed circle passes through 4, 5 and 6.")

POS = {1: "below left", 2: "below right", 3: "above", 4: "below", 5: "left", 6: "right"}


@figure("d13-mdm-fano", size=(3.4, 2.4), aspect="equal", alt=ALT)
def fano(c):
    for a, b, d in LINES:
        pts = sorted((P[a], P[b], P[d]))
        c.segment(pts[0], pts[2], color="ink", width=0.9)
    c.circle(P[7], INR, color="accent", width=1.1, dash="dashed")
    for i in range(1, 7):
        x, y, z = COORD[i]
        c.point(P[i], label=f"{i} = ({x},{y},{z})", pos=POS[i], r=2.0)
    c.point(P[7], r=2.0)
    c.label(P[7], "7", pos=0, gap=7.5)
