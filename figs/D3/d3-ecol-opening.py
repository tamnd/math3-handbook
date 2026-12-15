"""D3, Chapter 6, fig:ecol-opening. The Petersen graph with an edge coloring by four colors, the fourth color on two
edges only.

The outer cycle is 0, ..., 4, the inner pentagram 5, ..., 9, and the spokes join i to i + 5. The method: the program
checks by a full search that the Petersen graph has no edge coloring with three colors, and that the graph minus one
edge has none either, so the fourth color is needed on at least two edges. Then it removes the two disjoint edges 01
and 23, finds an edge coloring of the rest with three colors by search, and gives the two edges color 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import ecolor, edge_colorings, key, petersen, proper_edge  # noqa: E402

from mhb.figlib import figure  # noqa: E402

POS, EDGES = petersen(1.0, 0.5)
EDGES = [key(e) for e in EDGES]
assert edge_colorings(EDGES, 3) is None
assert all(edge_colorings([f for f in EDGES if f != e], 3) is None for e in EDGES)
M = [(0, 1), (2, 3)]
COL = edge_colorings([e for e in EDGES if e not in M], 3) | {e: 4 for e in M}
assert proper_edge(COL) and len(COL) == 15

ALT = ("The Petersen graph, an outer pentagon joined by five spokes to an inner five-pointed star. Each edge is drawn "
       "in one of four colors and dash patterns, and no two edges at a dot share one. The fourth color is on two "
       "outer edges only, at the upper left and at the bottom.")


@figure("d3-ecol-opening", size=(2.6, 2.5), alt=ALT)
def opening(c):
    for e, x in COL.items():
        ecolor(c, POS[e[0]], POS[e[1]], x)
    for p in POS:
        c.point(p, r=2.4)
