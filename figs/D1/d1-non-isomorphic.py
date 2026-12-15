"""D1, Chapter 9, fig:non-isomorphic. Two graphs with the same degrees that are not isomorphic: K_{3,3} and the
prism.

Both have 6 vertices, 9 edges, and degree 3 at each vertex. The prism has two triangles, which are tinted; K_{3,3}
has none. The method: the program counts the triangles of each graph by brute force over the triples of vertices.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

K33 = [(i, i % 6 + 1) for i in range(1, 7)] + [(1, 4), (2, 5), (3, 6)]
PRISM_POS = {1: (0.0, 1.0), 2: (0.0, 0.0), 3: (0.55, 0.5), 4: (1.75, 1.0), 5: (1.75, 0.0), 6: (1.2, 0.5)}
PRISM = [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4), (1, 4), (2, 5), (3, 6)]


def triangles(edges):
    es = {key(e) for e in edges}
    vs = sorted({v for e in edges for v in e})
    return [t for t in combinations(vs, 3) if all(key(p) in es for p in combinations(t, 2))]


for es in (K33, PRISM):
    assert len(es) == 9 and all(sum(v in e for e in es) == 3 for v in range(1, 7))
assert triangles(K33) == [] and triangles(PRISM) == [(1, 2, 3), (4, 5, 6)]

ALT = ("Two panels. Left: a hexagon with its three long diagonals, the graph K_{3,3}. Right: the prism, two tinted "
       "triangles side by side, a left one and a right one, with three edges that join their corners in pairs. "
       "Each graph has six dots, nine edges and three edges at each dot.")


@figure("d1-non-isomorphic", size=(WIDE, 1.8), panels=2, alt=ALT)
def nonisomorphic(a, b):
    graph_plot(a, dict(zip(range(1, 7), ring(6, 0.8, start=120))), K33)
    a.caption = r"$K_{3,3}$: no triangle"
    for t in triangles(PRISM):
        b.region([PRISM_POS[v] for v in t], color="accent", k=0.8)
    graph_plot(b, PRISM_POS, PRISM)
    b.caption = "the prism: two triangles"
