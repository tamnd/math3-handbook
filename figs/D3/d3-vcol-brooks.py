"""D3, Chapter 5, fig:vcol-brooks. Lovász's order for Brooks's theorem on the Petersen graph.

The vertex x is v0 of the outer 5-cycle, and y, z are its outer neighbours v1, v4, which are not adjacent. G - y - z
is connected. The order puts y and z first, then the other vertices by decreasing distance from x in G - y - z, and x
last. Panel (a) draws the breadth-first tree of G - y - z from x in thick lines and writes the place in the order
beside each vertex; panel (b) shows the greedy colors in that order. The method: the program checks that y and z are
not adjacent, that G - y - z is connected, that each vertex other than x has a later neighbour, and that greedy is
proper with three colors.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "D1"))
from d3kit import components, petersen  # noqa: E402
from d1color import adjacency, greedy, proper, vertex  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

POS, EDGES = petersen(1.0, 0.5)
ADJ = adjacency(range(10), EDGES)
X, Y, Z = 0, 1, 4
assert Y in ADJ[X] and Z in ADJ[X] and Z not in ADJ[Y]
assert len(components({v: sorted(ADJ[v]) for v in ADJ}, (Y, Z))) == 1

parent, queue = {X: None}, [X]
for u in queue:
    for w in sorted(ADJ[u]):
        if w not in parent and w not in (Y, Z):
            parent[w] = u
            queue.append(w)
ORDER = [Y, Z] + queue[::-1]
PLACE = {v: i + 1 for i, v in enumerate(ORDER)}
TREE = {tuple(sorted((v, p))) for v, p in parent.items() if p is not None}
assert len(ORDER) == 10 and all(PLACE[parent[v]] > PLACE[v] for v in parent if v != X)
COL = greedy(ADJ, ORDER)
assert proper(EDGES, COL) and max(COL.values()) == 3 and COL[Y] == COL[Z] == 1

NAME = {X: "x", Y: "y", Z: "z"}
LPOS = {v: 90 + 72 * (v % 5) for v in range(10)}

ALT = ("Two drawings of the Petersen graph. (a) Three outer vertices are named: x at the top and its outer neighbours "
       "y and z, which get the places 1 and 2; the other edges of a search tree from x are thick, the rest thin and "
       "dashed, and each vertex shows its place in the order, x last with 10. (b) The greedy colors in that order: "
       "y and z both get 1, and three colors suffice.")


@figure("d3-vcol-brooks", size=(WIDE, 2.0), panels=2, alt=ALT)
def brooks(a, b):
    for u, v in EDGES:
        if tuple(sorted((u, v))) in TREE:
            a.segment(POS[u], POS[v], width=style.CURVE + 0.3)
        else:
            a.segment(POS[u], POS[v], color="muted", width=style.CTRL, dash="dashed")
    for v, p in enumerate(POS):
        vertex(a, p, None, r=0.13, text=str(PLACE[v]))
        if v in NAME:
            a.label(p, NAME[v], pos=LPOS[v], gap=7)
    a.caption = "the order"
    for u, v in EDGES:
        b.segment(POS[u], POS[v], width=style.VECTOR)
    for v, p in enumerate(POS):
        vertex(b, p, COL[v], r=0.13)
        if v in NAME:
            b.label(p, NAME[v], pos=LPOS[v], gap=7)
    b.caption = "greedy in the order"
