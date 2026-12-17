"""G3, Chapter 10, fig:ggb-seven-vertex.

The seven-vertex torus: the 14 triangles {i, i + 1, i + 3} and {i, i + 2, i + 3}, i mod 7. They are drawn on a strip
of the triangular lattice with the points (a, b), 0 <= a <= 7 and b = 0, 1, at the places a e_1 + b e_2 with
e_1 = (1, 0) and e_2 = (1/2, sqrt(3)/2). The point (a, b) carries the number a + 3b mod 7, so the up triangle with
the lower left corner (a, 0) is {a, a + 1, a + 3} and the down triangle to its right is {a + 1, a + 3, a + 4}.
The two ends of the strip carry the same numbers, and the top side carries the numbers of the bottom side three
places to the right. The 6 triangles that contain the vertex 0 are marked.

The method: the program checks that the 14 triangles are distinct, that each of the 21 pairs of vertices is an edge
of exactly two triangles, and that V - E + F = 7 - 21 + 14 = 0.
"""

import itertools
import math

from mhb.figlib import FULL, figure

H = math.sqrt(3) / 2
UP = [(a, (a, 0), (a + 1, 0), (a, 1)) for a in range(7)]
DOWN = [(a, (a + 1, 0), (a + 1, 1), (a, 1)) for a in range(7)]


def num(p):
    return (p[0] + 3 * p[1]) % 7


def place(p):
    return (p[0] + p[1] / 2, p[1] * H)


TRIS = [t[1:] for t in UP + DOWN]
SETS = [frozenset(num(p) for p in t) for t in TRIS]
assert len(set(SETS)) == 14 and all(len(s) == 3 for s in SETS)
assert set(SETS) == {frozenset({i % 7, (i + 1) % 7, (i + 3) % 7}) for i in range(7)} | {
    frozenset({i % 7, (i + 2) % 7, (i + 3) % 7}) for i in range(7)}
for e in itertools.combinations(range(7), 2):
    assert sum(set(e) <= s for s in SETS) == 2
assert 7 - 21 + 14 == 0
MARKED = [n for n, s in enumerate(SETS) if 0 in s]
assert len(MARKED) == 6
ALT = ("A long strip of 14 equilateral triangles, alternately pointing up and down, between two parallel lines. "
       "Each corner carries a number from 0 to 6; along the bottom they run 0, 1, 2, ..., 6, 0, and along the top "
       "3, 4, 5, 6, 0, 1, 2, 3. Six triangles are shaded: those with a corner numbered 0, at both ends of the strip "
       "and in the middle.")


@figure("g3-ggb-seven-vertex", size=(FULL, 1.25), alt=ALT)
def seven(a):
    for n, t in enumerate(TRIS):
        pts = [place(p) for p in t]
        if n in MARKED:
            a.region(pts, color="accent", k=0.55)
        a.path(pts, color="ink", width=0.6, closed=True)
    for x in range(8):
        for b in (0, 1):
            p = (x, b)
            a.point(place(p), r=1.3)
            a.label(place(p), str(num(p)), pos="below" if b == 0 else "above", size="footnotesize")
    for x in (0, 7):
        p, q = place((x, 0)), place((x, 1))
        a.arrow(p, (p[0] + 0.62 * (q[0] - p[0]), p[1] + 0.62 * (q[1] - p[1])), width=1.0)
