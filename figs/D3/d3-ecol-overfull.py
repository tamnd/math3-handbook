"""D3, Chapter 6, fig:ecol-overfull. Two overfull graphs: K5, and K4 with one edge subdivided.

A graph with n vertices, n odd, has matchings of at most (n - 1)/2 edges, so Δ colors cover at most Δ(n - 1)/2 edges.
The method: the program counts the edges and the largest degrees, checks that m > Δ(n - 1)/2 for both graphs, and
checks by search that neither has an edge coloring with Δ colors and both have one with Δ + 1 colors.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import complete, edge, edge_colorings, ring  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

K5 = complete(5)
SUB = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 4), (3, 4)]  # K4 on 0..3 with the edge 23 subdivided by 4
for es, n in ((K5, 5), (SUB, 5)):
    d = max(sum(v in e for e in es) for v in range(n))
    assert len(es) > d * (n - 1) // 2
    assert edge_colorings(es, d) is None and edge_colorings(es, d + 1) is not None
assert len(K5) == 10 and len(SUB) == 7

POS5 = ring(5, 0.85)
POSS = {0: (0.0, 0.9), 1: (0.0, 0.05), 2: (-0.9, -0.55), 3: (0.9, -0.55), 4: (0.0, -0.75)}

ALT = ("Two panels. (a) The complete graph on five dots drawn as a pentagon with all its diagonals. (b) Four dots "
       "joined in pairs as K4, a triangle with a center, except that the bottom edge of the triangle has an extra "
       "dot in its middle.")


@figure("d3-ecol-overfull", size=(WIDE * 0.8, 1.7), panels=2, alt=ALT)
def overfull(a, b):
    for u, v in K5:
        edge(a, POS5[u], POS5[v])
    for p in POS5:
        a.point(p, r=2.4)
    for u, v in SUB:
        edge(b, POSS[u], POSS[v])
    for p in POSS.values():
        b.point(p, r=2.4)
    a.caption = r"$K_5$: $m = 10 > 4 \cdot 2$"
    b.caption = r"$K_4$ subdivided: $m = 7 > 3 \cdot 2$"
