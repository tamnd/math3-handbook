"""D3, Chapter 1, fig:kcon-fan. A fan from a vertex to a set of four vertices in a 4-connected graph.

The graph has the vertices 0 to 9 on a circle, each joined to the two next vertices on each side (the circulant graph
C10(1, 2)). The fan goes from x = 0 to U = {4, 5, 6, 7} along the paths 0 2 4, 0 1 3 5, 0 8 6 and 0 9 7. The method:
the program checks by its definition that the graph is 4-connected, and that the four paths are paths of the graph
that meet only at 0 and end at four different vertices of U.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, kappa, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

N = 10
EDGES = [(i, (i + d) % N) for i in range(N) for d in (1, 2)]
ADJ = adjacency(N, EDGES)
assert kappa(ADJ) == 4
U = [4, 5, 6, 7]
FAN = [[0, 2, 4], [0, 1, 3, 5], [0, 8, 6], [0, 9, 7]]
E = {key(e) for e in EDGES}
assert all(key((p[i - 1], p[i])) in E for p in FAN for i in range(1, len(p)))
REST = [v for p in FAN for v in p[1:]]
assert len(REST) == len(set(REST)) and sorted(p[-1] for p in FAN) == U
assert all(v not in U for p in FAN for v in p[1:-1])
POS = ring(N, 1.0, start=90.0, cx=0.0)
POS = [(-x, y) for x, y in POS]   # clockwise from the top

ALT = ("Ten dots 0 to 9 on a circle, clockwise from 0 at the top; each dot is joined to the two next dots on each "
       "side. Four paths from 0 are thick and colored: 0, 2, 4; 0, 1, 3, 5; 0, 8, 6; and 0, 9, 7. The dots 4, 5, 6 "
       "and 7 at the bottom are hollow.")


@figure("d3-kcon-fan", size=(WIDE * 0.5, 2.0), alt=ALT)
def fan(c):
    on = {}
    for i, p in enumerate(FAN):
        for j in range(1, len(p)):
            on[key((p[j - 1], p[j]))] = i
    for e in EDGES:
        if key(e) in on:
            edge(c, POS[e[0]], POS[e[1]], color=f"series{on[key(e)] + 1}", width=style.CURVE + 0.3)
        else:
            edge(c, POS[e[0]], POS[e[1]], color="light", width=style.VECTOR)
    for v in range(N):
        c.point(POS[v], "x = 0" if v == 0 else str(v), pos="auto", hollow=v in U, r=3.0 if v in U else 2.0,
                size="footnotesize")
