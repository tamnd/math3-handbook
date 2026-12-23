"""D7, Chapter 2, fig:esst-blowup. An octahedron from 8 triangles with one vertex in each of three classes.

The method: three classes sit at the corners of a triangle. The left panel has three vertices in each class and one
triangle with one vertex in each class. The right panel has two vertices in each class. The program checks that the 8
triples with one vertex in each class cover exactly the 12 pairs of vertices from different classes.
"""

import math
from itertools import combinations, product

from mhb.figlib import FULL, figure

CENTER = [(1.6 * math.cos(t), 1.6 * math.sin(t)) for t in (math.pi / 2, math.pi * 7 / 6, -math.pi / 6)]


def place(size, step):
    out = {}
    for i, (x, y) in enumerate(CENTER):
        t = math.atan2(y, x) + math.pi / 2
        for j in range(size):
            s = (j - (size - 1) / 2) * step
            out[i, j] = (x + s * math.cos(t), y + s * math.sin(t))
    return out


A, B = place(3, 0.42), place(2, 0.62)
TRIPLES = list(product(*[[(i, 0), (i, 1)] for i in range(3)]))
COVER = {frozenset(p) for t in TRIPLES for p in combinations(t, 2)}
PAIRS = [(u, v) for u, v in combinations(B, 2) if u[0] != v[0]]
assert len(TRIPLES) == 8 and len(PAIRS) == 12 and COVER == {frozenset(p) for p in PAIRS}

ALT = ("Left, three round classes with the colors 1, 2 and 3 and three vertices each, and one triangle with a vertex "
       "in each class. Right, three classes with two vertices each. All 12 pairs of vertices from different classes "
       "are joined, and one of the 8 triangles is shaded.")


@figure("d7-esst-blowup", size=(FULL, 2.5), panels=2, aspect="equal", alt=ALT)
def blowup(a, b):
    for c, pos, cap in ((a, A, "one good triangle"), (b, B, "8 triples, 12 pairs")):
        for i, (x, y) in enumerate(CENTER):
            c.circle((x, y), 0.72, color="muted", width=0.7)
            c.label((x * 1.52, y * 1.52), str(i + 1), pos="center", size="footnotesize")
        c.caption = cap
    tri = [A[0, 2], A[1, 1], A[2, 0]]
    a.region(tri, color="accent")
    a.polygon(tri, color="accent", width=1.3)
    b.region([B[0, 0], B[1, 0], B[2, 0]], color="accent")
    for u, v in PAIRS:
        b.segment(B[u], B[v], color="ink", width=0.8)
    for c, pos in ((a, A), (b, B)):
        for p in pos.values():
            c.point(p, r=2.0)
