"""D3, Chapter 5, fig:vcol-degeneracy. A 2-degenerate graph and its order of least degrees.

The graph is a hexagon a..f with the chords ac, ad, df (a triangulated hexagon) and a seventh vertex g joined to c and
d. The order is built from the back: a vertex of least degree in what is left goes last, and is removed. Panel (a)
shows the graph with the place of each vertex in the order and the greedy colors; panel (b) puts the vertices on a
line in the order, with each edge as an arc, so that each vertex has at most two arcs to the left. The method: the
program builds the order, checks that the degeneracy is 2 by trying all vertex sets, and checks that greedy in the
order is proper with three colors.
"""

import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "D1"))
from d3kit import ring  # noqa: E402
from d1color import adjacency, greedy, proper, vertex  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

NAMES = "abcdefg"
EDGES = [(i, (i + 1) % 6) for i in range(6)] + [(0, 2), (0, 3), (3, 5), (6, 2), (6, 3)]
ADJ = adjacency(range(7), EDGES)


def smallest_last(adj):
    left, order, d = set(adj), [], 0
    while left:
        v = min(sorted(left), key=lambda u: len(adj[u] & left))
        d = max(d, len(adj[v] & left))
        order.append(v)
        left.remove(v)
    return order[::-1], d


ORDER, D = smallest_last(ADJ)
BRUTE = max(min(len(ADJ[v] & set(S)) for v in S) for k in range(1, 8) for S in itertools.combinations(range(7), k))
assert D == BRUTE == 2
PLACE = {v: i + 1 for i, v in enumerate(ORDER)}
assert all(sum(PLACE[w] < PLACE[v] for w in ADJ[v]) <= 2 for v in ADJ)
COL = greedy(ADJ, ORDER)
assert proper(EDGES, COL) and max(COL.values()) == 3

POS = dict(enumerate(ring(6, 1.0, start=120)))
POS[6] = (0.0, -1.45)

ALT = ("Two panels. (a) A hexagon with three chords and a seventh vertex below, joined to the two lowest hexagon vertices; "
       "each vertex is a disk colored 1, 2 or 3, with its place in the order written beside it. (b) The same seven "
       "vertices on a line in that order, the edges drawn as arcs above the line; no vertex has more than two arcs "
       "going to its left.")


@figure("d3-vcol-degeneracy", size=(FULL, 2.1), panels=2, alt=ALT)
def degeneracy(a, b):
    for u, v in EDGES:
        a.segment(POS[u], POS[v], width=style.VECTOR)
    for v, p in POS.items():
        vertex(a, p, COL[v], r=0.14)
        ang = math.degrees(math.atan2(p[1], p[0]))
        a.label(p, f"{NAMES[v]}_{{{PLACE[v]}}}", pos=ang if v < 6 else "right", gap=7)
    a.caption = "the graph, greedy colors"
    x = {v: 0.55 * (PLACE[v] - 1) for v in ADJ}
    for u, v in EDGES:
        p, q = sorted((x[u], x[v]))
        h = 0.3 * (q - p)
        pts = [(p + (q - p) * t / 40, h * math.sin(math.pi * t / 40)) for t in range(41)]
        b.path(pts, width=style.VECTOR)
    for v in ADJ:
        vertex(b, (x[v], 0.0), COL[v], r=0.12)
        b.label((x[v], 0.0), f"{NAMES[v]}_{{{PLACE[v]}}}", pos="below", gap=6)
    b.caption = "the order: at most two arcs to the left"
