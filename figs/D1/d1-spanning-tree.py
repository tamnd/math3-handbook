"""D1, Chapter 11, fig:spanning-tree. Two spanning trees of the cube graph Q_3.

Left: the tree of breadth-first search from the vertex s = 000. Right: the tree of depth-first search from s, with
the neighbours taken in increasing order. Tree edges are in the accent colour, the other edges of the graph in light
grey. The method: the program runs both searches on Q_3, checks that each tree has 7 edges and reaches all 8
vertices, and checks that the two trees differ.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

V = list(range(8))
EDGES = [(u, u ^ (1 << i)) for u in V for i in range(3) if u < u ^ (1 << i)]
NB = {u: sorted(u ^ (1 << i) for i in range(3)) for u in V}
POS = {0: (0, 0), 1: (1.2, 0), 2: (0, 1.2), 3: (1.2, 1.2), 4: (0.5, 0.45), 5: (1.7, 0.45), 6: (0.5, 1.65),
       7: (1.7, 1.65)}


def bfs():
    parent = {0: None}
    queue = [0]
    for u in queue:
        for v in NB[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    return [(v, p) for v, p in parent.items() if p is not None]


def dfs():
    parent = {0: None}

    def visit(u):
        for v in NB[u]:
            if v not in parent:
                parent[v] = u
                visit(v)
    visit(0)
    return [(v, p) for v, p in parent.items() if p is not None]


B, D = bfs(), dfs()
assert len(B) == len(D) == 7 and {frozenset(e) for e in B} != {frozenset(e) for e in D}
LAB = {0: "s"}

ALT = ("Two copies of a cube drawn as two overlapping squares, with eight dots and twelve edges. In each copy seven "
       "edges are coloured and the other five are light grey. Left: the coloured edges spread out from the corner s "
       "in three directions. Right: the coloured edges form one long path that starts at s and visits all corners.")


@figure("d1-spanning-tree", size=(WIDE * 0.8, 1.5), panels=2, alt=ALT)
def spanning(a, b):
    for cv, tree, name in ((a, B, "breadth-first"), (b, D, "depth-first")):
        graph_plot(cv, POS, EDGES, labels=LAB, lpos={0: "below left"}, accent=tree,
                   light=[e for e in EDGES if frozenset(e) not in {frozenset(t) for t in tree}])
        cv.caption = name
