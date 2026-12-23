"""P8, Chapter 5, fig:lsi-opening. The function |x1 + x2 + x3| on the cube and its means over one coordinate.

Panel (a) draws the cube {-1, 1}^3 with the value at each vertex. Panel (b) draws the mean of the two values at the
middle of each edge. The program computes the values, the variance 3/4 and the sum 3/2 of the Efron-Stein inequality.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

V = list(itertools.product((-1, 1), repeat=3))
F = {v: abs(sum(v)) for v in V}
EDGES = [(v, tuple(-c if j == i else c for j, c in enumerate(v)), i) for v in V for i in range(3) if v[i] < 0]
assert len(EDGES) == 12 and sorted(F.values()) == [1] * 6 + [3, 3]
THICK = [e for e in EDGES if F[e[0]] != F[e[1]]]
assert len(THICK) == 6 and all(F[p] + F[q] == 4 for p, q, _ in THICK)
assert np.isclose(np.var(list(F.values())), 0.75)
# Each edge belongs to two of the eight vertices, and the variance on it is ((a - b)/2)^2.
assert np.isclose(sum(2 * ((F[p] - F[q]) / 2) ** 2 for p, q, _ in EDGES) / 8, 1.5)


def at(v):
    x, y, z = v
    return (x + 0.62 * y, z + 0.40 * y)


def mid(p, q):
    a, b = at(p), at(q)
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


ALT = ("Two drawings of a cube. (a) The value 3 at two opposite vertices and 1 at the six others. (b) Numbers at the "
       "middles of the twelve edges: 2 on the six thick edges that end at a vertex with the value 3, and 1 on the six "
       "thin edges.")


@figure("p8-lsi-opening", size=(FULL, 2.2), panels=2, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-2.1, 2.1, -1.75, 1.75)
    for p, q, _ in EDGES:
        thick = F[p] != F[q]
        a.segment(at(p), at(q), color="muted", width=0.7)
        b.segment(at(p), at(q), color="accent" if thick else "muted", width=1.6 if thick else 0.6)
    for v in V:
        top = F[v] == 3
        a.point(at(v), color="accent" if top else "ink", r=2.0)
        side = ("above" if v[2] > 0 else "below") + (" right" if v[0] > 0 else " left")
        a.label(at(v), str(F[v]), pos=side, color="accent" if top else "ink")
    for p, q, i in EDGES:
        pos = {0: "above" if p[2] > 0 else "below", 1: "above left" if p[2] > 0 else "below right",
               2: "left" if p[0] < 0 else "right"}[i]
        thick = F[p] != F[q]
        b.label(mid(p, q), str((F[p] + F[q]) // 2), pos=pos, color="accent" if thick else "ink")
    a.caption = "the values"
    b.caption = "the means over one coordinate"
