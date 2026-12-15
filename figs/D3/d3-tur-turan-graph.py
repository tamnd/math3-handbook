"""D3, Chapter 8, fig:tur-turan-graph. The Turán graphs T_2(10), T_3(10) and T_4(10), with 25, 33 and 37 edges.

In each panel the r parts sit on a circle, each part on a short segment at right angles to its radius, and part i is
drawn in series i + 1. The method: the program checks the edge counts against t_r(10) and checks that T_r(10) has no
K_{r+1}.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from turkit import cluster, dot, edge, has_clique, t, turan_edges, turan_parts  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

N = 10
CASES = [(2, 25), (3, 33), (4, 37)]
for r, m in CASES:
    assert len(turan_edges(N, r)) == t(N, r) == m
    assert not has_clique(range(N), turan_edges(N, r), r + 1)


def layout(r):
    pos = {}
    for i, part in enumerate(turan_parts(N, r)):
        a = 90 + 360 * i / r if r > 2 else 180 * i
        ctr = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        for v, p in zip(part, cluster(ctr, len(part), spread=0.42 if r == 2 else 0.3, angle=a + 90)):
            pos[v] = p
    return pos


ALT = ("Three panels. (a) Two columns of five dots, each dot joined to all five dots of the other column. (b) Three "
       "groups of four, three and three dots, each dot joined to all dots of the other groups. (c) Four groups of "
       "three, three, two and two dots, joined in the same way.")


@figure("d3-tur-turan-graph", size=(FULL, 1.85), panels=3, alt=ALT)
def turan_graph(*panels):
    for c, (r, m) in zip(panels, CASES):
        pos = layout(r)
        for u, v in turan_edges(N, r):
            edge(c, pos[u], pos[v], color="muted", width=style.VECTOR * 0.7)
        for i, part in enumerate(turan_parts(N, r)):
            for v in part:
                dot(c, pos[v], i + 1, r=2.2)
        c.caption = rf"$T_{r}(10)$, {m} edges"
