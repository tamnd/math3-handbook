"""D3, Chapter 11, fig:srg-opening. The Petersen graph with an adjacent pair and a nonadjacent pair.

The adjacent vertices u and v have no common neighbour, and the nonadjacent vertices x and y have the one common
neighbour w. The method: the program builds the Petersen graph, checks that every adjacent pair has no common
neighbour and every nonadjacent pair has exactly one, and checks the two marked pairs.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, petersen  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

POS, EDGES = petersen(1.0, 0.45)
ADJ = adjacency(10, EDGES)


def common(u, v):
    return set(ADJ[u]) & set(ADJ[v])


assert all(len(common(u, v)) == (0 if v in ADJ[u] else 1) for u, v in combinations(range(10), 2))
U, V, X, Y, W = 0, 1, 3, 7, 2
assert V in ADJ[U] and not common(U, V)
assert Y not in ADJ[X] and common(X, Y) == {W}

ALT = ("The Petersen graph, an outer pentagon joined by five spokes to an inner five-pointed star. The edge between "
       "the outer vertices u and v is thick in blue. The outer vertex x and the inner vertex y are not adjacent; the "
       "two edges from them to the outer vertex w are thick in orange.")


@figure("d3-srg-opening", size=(2.3, 2.3), alt=ALT)
def opening(c):
    marked = {(U, V): "series1", (X, W): "series2", (W, Y): "series2"}
    for e in EDGES:
        k = tuple(sorted(e))
        col = marked.get(k) or marked.get(k[::-1])
        if col:
            edge(c, POS[e[0]], POS[e[1]], color=col, width=style.CURVE * 1.6)
        else:
            edge(c, POS[e[0]], POS[e[1]], color="ink", width=style.VECTOR)
    names = {U: ("u", "series1", "above"), V: ("v", "series1", "left"), X: ("x", "series2", "below right"),
             Y: ("y", "series2", "right"), W: ("w", "series2", "below left")}
    for v, p in enumerate(POS):
        if v in names:
            t, col, pos = names[v]
            c.point(p, t, pos=pos, color=col, r=2.6, lcolor="ink")
        else:
            c.point(p, r=2.0)
