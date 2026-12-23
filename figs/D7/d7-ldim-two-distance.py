"""D7, Chapter 8, fig:ldim-two-distance. The regular pentagon, the octahedron and a triangle, with their distances.

The method: the points of the second and the third set are e_i + e_j. The program computes all distances with exact
integers and draws one color for each distance. The octahedron is drawn in a parallel projection.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from itertools import combinations  # noqa: E402
from math import dist  # noqa: E402

from ldimkit import outside, ring  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def pairs(n):
    """The points e_i + e_j in n + 1 coordinates."""
    return {(i, j): [int(k in (i, j)) for k in range(1, n + 2)] for i, j in combinations(range(1, n + 2), 2)}


def squares(pts):
    return {(a, b): sum((x - y) ** 2 for x, y in zip(pts[a], pts[b], strict=True)) for a, b in combinations(pts, 2)}


OCTA, TRI = squares(pairs(3)), squares(pairs(2))
assert len(pairs(3)) == 6 and sorted(OCTA.values()) == [2] * 12 + [4] * 3
assert len(pairs(2)) == 3 and set(TRI.values()) == {2}
PENTA = ring(5)
LENGTHS = {round(dist(PENTA[a], PENTA[b]), 9) for a, b in combinations(PENTA, 2)}
assert len(LENGTHS) == 2
# disjoint pairs are opposite corners of the octahedron
CORNER = {(1, 2): (0, 1.25), (3, 4): (0, -1.25), (1, 3): (-1.15, 0.12), (2, 4): (1.15, -0.12), (1, 4): (0.42, 0.34),
          (2, 3): (-0.42, -0.34)}
assert all(OCTA[a, b] == 4 for a, b in (((1, 2), (3, 4)), ((1, 3), (2, 4)), ((1, 4), (2, 3))))
ALT = ("Left: a regular pentagon with its five sides marked and its five diagonals in gray. Middle: an octahedron with its "
       "twelve edges marked and three gray segments between opposite corners, with the pairs 12, 34, 13, 24, 14 and 23 at "
       "the corners. Right: a triangle with the corners 12, 13 and 23.")


@figure("d7-ldim-two-distance", size=(FULL, 1.95), panels=3, aspect="equal", alt=ALT)
def two(a, b, c):
    short = min(LENGTHS)
    for i, j in combinations(PENTA, 2):
        side = abs(dist(PENTA[i], PENTA[j]) - short) < 1e-6
        a.segment(PENTA[i], PENTA[j], color="accent" if side else "muted", width=1.3 if side else 0.8)
    for p in PENTA.values():
        a.point(p, r=2.1, color="ink")
    back = (1, 4)
    for (p, q), d in OCTA.items():
        hidden = back in (p, q) and d == 2
        b.segment(CORNER[p], CORNER[q], color="accent" if d == 2 else "muted", width=1.3 if d == 2 else 0.8,
                  dash="dashed" if hidden else "solid")
    where = {(1, 2): (0, 1.52), (3, 4): (0, -1.52), (1, 3): (-1.42, 0.14), (2, 4): (1.42, -0.14), (1, 4): (0.72, 0.62),
             (2, 3): (-0.72, -0.62)}
    for s, p in CORNER.items():
        b.point(p, r=2.1, color="ink")
        b.label(where[s], "".join(map(str, s)), pos="center", size="footnotesize")
    at = dict(zip([(1, 2), (1, 3), (2, 3)], ring(3).values(), strict=True))
    for p, q in TRI:
        c.segment(at[p], at[q], color="accent", width=1.3)
    for s, p in at.items():
        c.point(p, r=2.1, color="ink")
        c.label(outside(p, 1.24), "".join(map(str, s)), pos="center", size="footnotesize")
