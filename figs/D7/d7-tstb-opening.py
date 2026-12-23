"""D7, Chapter 1, fig:tstb-opening. Two graphs on 10 vertices with no triangle: K_{5,5} and the blow-up of the
pentagon with parts of size 2.

The program builds both graphs, checks their numbers of edges, that they have no triangle, and by a search over all
partitions that the blow-up needs exactly 4 deletions to become bipartite. It checks that the graph without the four
thick edges has the filled and the hollow dots as its two sides.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import R, blowup, distance, has_clique, on_circle, row  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

K55 = [(("u", i), ("d", j)) for i in range(5) for j in range(5)]
VK = [("u", i) for i in range(5)] + [("d", i) for i in range(5)]
assert len(K55) == 25 and not has_clique(VK, K55, 3) and distance(VK, K55) == 0

PARTS, EDGES = blowup(2)
V = [v for p in PARTS for v in p]
assert len(V) == 10 and len(EDGES) == 20 and not has_clique(V, EDGES, 3) and distance(V, EDGES) == 4
THICK = [(p, q) for p, q in EDGES if {p[0], q[0]} == {4, 0}]
THIN = [e for e in EDGES if e not in THICK]
FILLED = {v for v in V if v[0] % 2 == 0}
assert len(THICK) == 4 and all((p in FILLED) != (q in FILLED) for p, q in THIN)

ALT = ("Two graphs on ten dots. Left: a row of five filled dots above a row of five hollow dots, with all 25 lines "
       "between the rows. Right: five pairs of dots at the corners of a pentagon, each dot joined to the two dots of "
       "each neighboring pair. The four lines between two neighboring pairs of filled dots are thick and colored.")


@figure("d7-tstb-opening", size=(FULL, 2.2), panels=2, alt=ALT)
def opening(a, b):
    up, down = row((0, 0.8), 5, 0.55), row((0, -0.8), 5, 0.55)
    for i in range(5):
        for j in range(5):
            a.segment(up[i], down[j], color="muted", width=style.CTRL)
    for i in range(5):
        a.point(up[i], r=R)
        a.point(down[i], r=R, hollow=True)
    a.caption = "(a)"

    pos = {}
    for i, part in enumerate(PARTS):
        k = 90 + 72 * i + 36   # the pairs 4 and 0 are the two at the top
        for v, p in zip(part, row(on_circle(i, 5, start=126), 2, 0.5, k + 90)):
            pos[v] = p
    for u, v in THIN:
        b.segment(pos[u], pos[v], color="muted", width=style.CTRL)
    for u, v in THICK:
        b.segment(pos[u], pos[v], color="accent", width=1.6)
    for v in V:
        b.point(pos[v], r=R, hollow=v not in FILLED)
    b.caption = "(b)"
