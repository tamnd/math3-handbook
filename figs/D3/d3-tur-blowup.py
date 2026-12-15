"""D3, Chapter 8, fig:tur-blowup. The blow-up of C_5 with parts of size 2: ten vertices, 4-regular, no triangle.

Each vertex of the 5-cycle becomes an independent pair, and the pairs of adjacent cycle vertices are joined by all
four edges. One 5-cycle of the graph is drawn thick in series 1. The method: the program checks that the graph has
no triangle, that every degree is 4 = 2n/5, and that the thick cycle is a cycle of the graph, so the graph is not
bipartite.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from turkit import cluster, dot, edge, has_clique, nbrs  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

T = 2
PARTS = [[(i, j) for j in range(T)] for i in range(5)]
EDGES = [(p, q) for i in range(5) for p in PARTS[i] for q in PARTS[(i + 1) % 5]]
V = [v for part in PARTS for v in part]
NB = nbrs(EDGES)
assert not has_clique(V, EDGES, 3)
assert all(len(NB[v]) == 2 * len(V) // 5 for v in V)
CYCLE = [(i, 0) for i in range(5)]
assert all(CYCLE[(k + 1) % 5] in NB[CYCLE[k]] for k in range(5))

POS = {}
for i, part in enumerate(PARTS):
    a = 90 + 72 * i
    for v, p in zip(part, cluster((math.cos(math.radians(a)), math.sin(math.radians(a))), T, 0.5, a)):
        POS[v] = p
THICK = {frozenset((CYCLE[k], CYCLE[(k + 1) % 5])) for k in range(5)}

ALT = ("Ten dots in five pairs at the corners of a pentagon. Each dot is joined to the four dots of the two "
       "neighbouring pairs, and the two dots of a pair are not joined. A 5-cycle through one dot of each pair is "
       "drawn thick and in color.")


@figure("d3-tur-blowup", size=(2.2, 2.1), alt=ALT)
def blowup(c):
    for u, v in EDGES:
        if frozenset((u, v)) not in THICK:
            edge(c, POS[u], POS[v], color="muted")
    for u, v in EDGES:
        if frozenset((u, v)) in THICK:
            edge(c, POS[u], POS[v], color="series1", width=style.CURVE * 1.4)
    for v in V:
        dot(c, POS[v], 1 if v in CYCLE else None)
