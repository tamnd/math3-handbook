"""D3, Chapter 11, fig:srg-paley. The Paley graph P(13), with one adjacent and one nonadjacent pair.

The residues 0, ..., 12 sit on a circle, and x and y are adjacent when x - y is a nonzero square modulo 13. The
method: the program computes the squares {1, 3, 4, 9, 10, 12}, builds the graph, checks the parameters
(13, 6, 2, 3), and finds the common neighbours 4 and 10 of the adjacent pair 0, 1 and the common neighbours 1, 3
and 12 of the nonadjacent pair 0, 2.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

P = 13
SQ = {x * x % P for x in range(1, P)}
assert SQ == {1, 3, 4, 9, 10, 12}
EDGES = [(x, y) for x, y in combinations(range(P), 2) if (x - y) % P in SQ]
ADJ = adjacency(P, EDGES)


def common(u, v):
    return sorted(set(ADJ[u]) & set(ADJ[v]))


assert all(len(ADJ[v]) == 6 for v in range(P))
assert all(len(common(u, v)) == (2 if v in ADJ[u] else 3) for u, v in combinations(range(P), 2))
assert 1 in ADJ[0] and common(0, 1) == [4, 10]
assert 2 not in ADJ[0] and common(0, 2) == [1, 3, 12]

ALT = ("Two copies of a 13-gon with the vertices 0 to 12, each vertex joined to the vertices 1, 3 and 4 steps away "
       "on either side, in light grey. Left: the edge 0-1 and the paths from 0 and 1 to 4 and to 10 are colored. "
       "Right: 0 and 2 are not adjacent, and the paths from 0 and 2 to 1, 3 and 12 are colored.")

POS = ring(P, 1.0, start=90.0)


def draw(c, u, v, mid):
    for x, y in EDGES:
        edge(c, POS[x], POS[y], color="light", width=style.CTRL)
    if v in ADJ[u]:
        edge(c, POS[u], POS[v], color="series1", width=style.CURVE * 1.5)
    for w in mid:
        edge(c, POS[u], POS[w], color="series2", width=style.CURVE)
        edge(c, POS[v], POS[w], color="series2", width=style.CURVE)
    for x in range(P):
        ang = 90.0 + 360.0 * x / P
        col = "series1" if x in (u, v) else "series2" if x in mid else "ink"
        c.point(POS[x], str(x), pos=ang, color=col, lcolor="ink", r=2.4 if col != "ink" else 1.9, size="small")


@figure("d3-srg-paley", size=(4.6, 2.4), panels=2, alt=ALT)
def paley(a, b):
    draw(a, 0, 1, common(0, 1))
    draw(b, 0, 2, common(0, 2))
