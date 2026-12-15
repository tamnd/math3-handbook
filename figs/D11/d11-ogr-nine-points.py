"""D11, Chapter 9, fig:ogr-nine-points. Thirty-two coloured edges on nine points with no triangle of one colour.

Left: five points at the corners of a regular pentagon; the five sides have the first colour and the five diagonals
the second, and there is no triangle of one colour. Right: nine points in five groups, the pairs {1, 2}, {3, 4},
{5, 6}, {7, 8} and the single point 9, placed at the corners of the pentagon. Two points of one group are not joined.
Two points of different groups get the colour of the pentagon edge between their groups. This gives 36 - 4 = 32
coloured edges and no triangle of one colour, the example for IMO 1992, Problem 3. The method: the program builds
both colourings, counts the edges, and checks every triple of points.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

GROUPS = [[1, 2], [3, 4], [5, 6], [7, 8], [9]]
G = {v: i for i, g in enumerate(GROUPS) for v in g}


def pent(i, j):
    return 1 if (i - j) % 5 in (1, 4) else 2


assert not any(pent(a, b) == pent(a, c) == pent(b, c) for a, b, c in itertools.combinations(range(5), 3))
COL = {(a, b): pent(G[a], G[b]) for a, b in itertools.combinations(range(1, 10), 2) if G[a] != G[b]}
assert len(COL) == 32
for t in itertools.combinations(range(1, 10), 3):
    ps = list(itertools.combinations(t, 2))
    if all(p in COL for p in ps):
        assert len({COL[p] for p in ps}) == 2
SER = {1: "series1", 2: "series2"}
CORNER = {i: (math.cos(math.radians(90 + 72 * i)), math.sin(math.radians(90 + 72 * i))) for i in range(5)}

ALT = ("Left: a regular pentagon with its five sides in one colour and its five diagonals in a second colour. Right: "
       "nine numbered dots in five groups at the corners of a pentagon: two dots at each of four corners and one dot "
       "at the fifth. Dots in one group are not joined; dots in different groups are joined by an edge in the colour "
       "of the pentagon edge between their corners.")


@figure("d11-ogr-nine-points", size=(FULL, 2.4), panels=2, alt=ALT)
def nine_points(left, right):
    for i, j in itertools.combinations(range(5), 2):
        left.segment(CORNER[i], CORNER[j], color=SER[pent(i, j)], width=1.4)
    for i in range(5):
        left.point(CORNER[i], r=2.4)
    P = {}
    for i, g in enumerate(GROUPS):
        cx, cy = CORNER[i]
        tx, ty = -cy, cx
        for k, v in enumerate(g):
            s = 0.0 if len(g) == 1 else (-0.14 if k == 0 else 0.14)
            P[v] = (1.3 * cx + s * tx, 1.3 * cy + s * ty)
    for (a, b), k in COL.items():
        right.segment(P[a], P[b], color=SER[k], width=0.6)
    for g in GROUPS:
        if len(g) == 2:
            right.segment(P[g[0]], P[g[1]], color=tint("ink", 0.4), width=0.5, dash="dotted")
    for v, p in P.items():
        right.point(p, r=2.2)
        right.label((1.18 * p[0], 1.18 * p[1]), str(v), pos="center", size="footnotesize")
