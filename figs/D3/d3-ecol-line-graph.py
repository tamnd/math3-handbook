"""D3, Chapter 6, fig:ecol-line-graph. The bull graph and its line graph, with one coloring for both.

The bull has the triangle abc and the pendant edges ad and be. Its line graph has a vertex for each of the five edges,
two of them adjacent when the edges share an end. The method: the program builds the line graph, checks that it has
7 edges, finds an edge coloring of the bull with three colors by search, and checks that the same colors on the
vertices of the line graph give a proper vertex coloring.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import ecolor, edge_colorings, proper_edge  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

EDGES = [("a", "b"), ("b", "c"), ("a", "c"), ("a", "d"), ("b", "e")]
LINE = [(e, f) for i, e in enumerate(EDGES) for f in EDGES[i + 1:] if set(e) & set(f)]
assert len(LINE) == 7
COL = edge_colorings(EDGES, 3)
assert proper_edge(COL) and edge_colorings(EDGES, 2) is None
assert all(COL[e] != COL[f] for e, f in LINE)

POS = {"a": (-0.5, 0.0), "b": (0.5, 0.0), "c": (0.0, 0.85), "d": (-1.2, -0.6), "e": (1.2, -0.6)}
LPOS = {"a": "below", "b": "below", "c": "above", "d": "below", "e": "below"}
# A vertex of the line graph sits at the middle of its edge, pulled outward a little.
MID = {("a", "b"): (0.0, -0.55), ("b", "c"): (0.75, 0.6), ("a", "c"): (-0.75, 0.6), ("a", "d"): (-1.35, -0.3),
       ("b", "e"): (1.35, -0.3)}

ALT = ("Two panels. (a) The bull graph: a triangle with corners a, b at the bottom and c at the top, and pendant "
       "edges from a down left to d and from b down right to e; its five edges have three colors. (b) Its line "
       "graph, five dots named ab, bc, ac, ad and be, each dot in the color of its edge in (a); the dots ab, bc and "
       "ac form a triangle, ad is joined to ab and ac, and be is joined to ab and bc.")


@figure("d3-ecol-line-graph", size=(WIDE, 1.9), panels=2, alt=ALT)
def line_graph(a, b):
    for e in EDGES:
        ecolor(a, POS[e[0]], POS[e[1]], COL[e])
    for v, p in POS.items():
        a.point(p, v, pos=LPOS[v], r=2.4)
    for e, f in LINE:
        b.segment(MID[e], MID[f])
    for e, p in MID.items():
        b.point(p, "".join(e), pos="above" if p[1] > 0 else "below", color=f"series{COL[e]}", r=3.4)
    a.caption = "the bull $G$"
    b.caption = "the line graph $L(G)$"
