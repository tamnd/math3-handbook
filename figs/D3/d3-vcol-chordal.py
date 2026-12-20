"""D3, Chapter 5, fig:vcol-chordal. A chordal graph, a perfect elimination order, and a coloring with omega colors.

The graph: the triangle a b c, the K4 on c d e f (e drawn inside the triangle c d f), the triangle f g h, and the edge
d g, which makes d f g a triangle. Panel (a) writes in each vertex its place in the reverse of a lexicographic
breadth-first search, which is a perfect elimination order. Panel (b) colors greedily in the search order: four colors,
as many as the largest clique. The method: the program runs the search, checks that the later neighbours of each
vertex in the order form a clique, finds the largest clique by trying all vertex sets, and checks the coloring.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "D1"))
from d3kit import edge  # noqa: E402
from d1color import adjacency, greedy, proper, vertex  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

V = "abcdefgh"
EDGES = [("a", "b"), ("a", "c"), ("b", "c")] + list(itertools.combinations("cdef", 2)) + \
        [("f", "g"), ("f", "h"), ("g", "h"), ("d", "g")]
ADJ = adjacency(V, EDGES)


def lexbfs(adj):
    label, order = {v: [] for v in adj}, []
    n = len(adj)
    for i in range(n, 0, -1):
        v = max((u for u in sorted(adj) if u not in order), key=lambda u: label[u])
        order.append(v)
        for w in adj[v]:
            if w not in order:
                label[w].append(i)
    return order


SEARCH = lexbfs(ADJ)
PEO = SEARCH[::-1]
PLACE = {v: i + 1 for i, v in enumerate(PEO)}
for v in PEO:
    later = [w for w in ADJ[v] if PLACE[w] > PLACE[v]]
    assert all(y in ADJ[x] for x, y in itertools.combinations(later, 2))
OMEGA = max(len(S) for k in range(1, 9) for S in itertools.combinations(V, k)
            if all(y in ADJ[x] for x, y in itertools.combinations(S, 2)))
COL = greedy(ADJ, SEARCH)
assert OMEGA == 4 and proper(EDGES, COL) and max(COL.values()) == OMEGA

POS = {"a": (-2.0, 0.6), "b": (-2.0, -0.6), "c": (-1.0, 0.0), "d": (0.0, 1.0), "e": (0.0, 0.35), "f": (1.0, 0.0),
       "g": (1.9, 0.7), "h": (1.9, -0.6)}

ALT = ("Two drawings of a graph on eight vertices: a triangle on the left, four mutually joined vertices in the "
       "middle, a triangle on the right, and one more edge from the top middle vertex to the right triangle. (a) Each "
       "vertex shows its place 1 to 8 in a perfect elimination order. (b) Each vertex shows its color, 1 to 4.")


@figure("d3-vcol-chordal", size=(WIDE * 1.15, 1.6), panels=2, alt=ALT)
def chordal(a, b):
    for c in (a, b):
        for u, v in EDGES:
            edge(c, POS[u], POS[v])
    for v, p in POS.items():
        vertex(a, p, None, r=0.17, text=str(PLACE[v]))
        vertex(b, p, COL[v], r=0.17)
    a.caption = "a perfect elimination order"
    b.caption = r"$\omega(G) = 4$ colors"
