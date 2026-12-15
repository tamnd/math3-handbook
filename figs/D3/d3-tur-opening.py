"""D3, Chapter 8, fig:tur-opening. The Turán graph T_3(9): three parts of three vertices, all edges between parts.

The parts sit at the corners of a triangle, each part on a short segment at right angles to the line from the
centre. The method: the program checks that the graph has t_3(9) = 27 edges and no K_4, and that adding any edge
inside a part creates a K_4.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from turkit import cluster, dot, edge, has_clique, t, turan_edges, turan_parts  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

N, R = 9, 3
PARTS = turan_parts(N, R)
EDGES = turan_edges(N, R)
assert len(EDGES) == t(N, R) == 27
assert not has_clique(range(N), EDGES, 4)
for part in PARTS:
    assert has_clique(range(N), EDGES + [(part[0], part[1])], 4)

POS = {}
for i, part in enumerate(PARTS):
    a = 90 + 120 * i
    ctr = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    for v, p in zip(part, cluster(ctr, 3, spread=0.3, angle=a + 90)):
        POS[v] = p

ALT = ("Nine dots in three groups of three at the corners of a triangle; the groups are drawn in three colors. Every "
       "dot is joined to every dot of the two other groups, and no two dots of one group are joined.")


@figure("d3-tur-opening", size=(2.3, 2.1), alt=ALT)
def opening(c):
    for u, v in EDGES:
        edge(c, POS[u], POS[v], color="muted", width=style.VECTOR * 0.8)
    for i, part in enumerate(PARTS):
        for v in part:
            dot(c, POS[v], i + 1)
