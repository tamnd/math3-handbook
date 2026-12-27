"""F8, Chapter 9, fig:frai-paley. The Paley graph P_13.

The vertices are 0 to 12, and a and b are joined if a - b is a nonzero square modulo 13. The program computes the
squares, checks that -1 is a square (so the relation is symmetric), and checks the numbers of the caption: the squares
1, 3, 4, 9, 10, 12, the 39 edges and the degree 6 of each vertex.
"""

import math

from mhb.figlib import FULL, figure

Q = 13
SQUARES = sorted({x * x % Q for x in range(1, Q)})
assert SQUARES == [1, 3, 4, 9, 10, 12] and (Q - 1) in SQUARES
EDGES = [(a, b) for a in range(Q) for b in range(a + 1, Q) if (b - a) % Q in SQUARES]
assert all((a - b) % Q in SQUARES for a, b in EDGES)
assert len(EDGES) == 39 and all(sum(v in e for e in EDGES) == 6 for v in range(Q))

ALT = ("Thirteen vertices on a circle, numbered 0 to 12. Each vertex is joined to the vertices at the distances 1, 3 "
       "and 4 along the circle in both directions, so it has six neighbors. There are 39 edges.")


@figure("f8-frai-paley", size=(FULL * 0.6, 2.9), alt=ALT)
def paley(c):
    at = {}
    for v in range(Q):
        a = math.pi / 2 - 2 * math.pi * v / Q
        at[v] = (math.cos(a), math.sin(a))
    for a, b in EDGES:
        c.segment(at[a], at[b], color="ink", width=0.5)
    for v in range(Q):
        c.point(at[v], r=2.2, color="accent")
        c.label(at[v], str(v), pos=90 - 360 * v / Q, size="small", gap=4)
