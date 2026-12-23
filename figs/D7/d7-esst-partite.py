"""D7, Chapter 2, fig:esst-partite. The links of two vertices and their common part.

The method: the links of x and y are two graphs on the vertices 1 to 6. The program takes their common edges, checks
that these contain all four pairs between {1, 2} and {4, 5}, and checks that the two vertices x and y with these pairs
give the 8 edges of the complete 3-partite hypergraph with two vertices in each class.
"""

import math

from mhb.figlib import FULL, figure

CYCLE = [(1, 4), (1, 5), (2, 4), (2, 5)]
LINK_X = sorted(CYCLE + [(3, 6), (1, 3), (5, 6)])
LINK_Y = sorted(CYCLE + [(3, 6), (2, 3), (4, 6)])
COMMON = sorted(set(LINK_X) & set(LINK_Y))
assert COMMON == sorted(CYCLE + [(3, 6)])
TRIPLES = {(v, *e) for v in "xy" for e in COMMON if e in CYCLE}
assert len(TRIPLES) == 8

P = {i + 1: (math.cos(math.pi / 2 - i * math.pi / 3), math.sin(math.pi / 2 - i * math.pi / 3)) for i in range(6)}
SIDE = {1: "above", 2: "right", 3: "right", 4: "below", 5: "left", 6: "left"}
ALT = ("Three graphs on the vertices 1 to 6, drawn on a hexagon. The first two are the links of x and y, with 7 edges "
       "each. The third has their 5 common edges: the 4-cycle 1, 4, 2, 5, which is marked, and the edge 36.")


@figure("d7-esst-partite", size=(FULL, 1.9), panels=3, aspect="equal", alt=ALT)
def partite(a, b, c):
    for d, edges, cap in ((a, LINK_X, "the link of $x$"), (b, LINK_Y, "the link of $y$"),
                          (c, COMMON, "the common part")):
        for u, v in edges:
            mark = d is c and (u, v) in CYCLE
            d.segment(P[u], P[v], color="accent" if mark else "ink", width=1.5 if mark else 0.9)
        for i, p in P.items():
            d.point(p, str(i), pos=SIDE[i], r=2.2)
        d.caption = cap
