"""D1, Chapter 10, fig:dfs-tree. The tree and the back edges of depth-first search.

The graph has 10 vertices: a triangle 0, 1, 2, a 4-cycle 3, 4, 5, 6 with the chord 35, and a triangle 7, 8, 9, joined
by the edges 23 and 17. Depth-first search starts at s = 0, and at each vertex it takes the neighbours in increasing
order. The tree of the search is drawn with the root s on top and each vertex one level below its parent;
the tree edges are in the accent colour and the other edges are dashed. Each vertex carries the number of the step at
which the search reached it. The method: the program runs the recursive search, lays out the tree, and checks that
each other edge joins a vertex to one of its ancestors. The edges 23 and 17 are the bridges: no dashed edge
climbs over them.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import key  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

N = 10
EDGES = [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3), (3, 5), (1, 7), (7, 8), (8, 9), (7, 9)]
ADJ = {v: [] for v in range(N)}
for u, v in EDGES:
    ADJ[u].append(v)
    ADJ[v].append(u)
for v in ADJ:
    ADJ[v].sort()
ORDER, PARENT, DEPTH = [], {0: None}, {0: 0}


def visit(u):
    ORDER.append(u)
    for v in ADJ[u]:
        if v not in PARENT:
            PARENT[v], DEPTH[v] = u, DEPTH[u] + 1
            visit(v)


visit(0)
assert len(ORDER) == N


def ancestor(a, v):
    while v is not None:
        if v == a:
            return True
        v = PARENT[v]
    return False


TREE = {key((v, p)) for v, p in PARENT.items() if p is not None}
BACK = [e for e in EDGES if key(e) not in TREE]
assert all(ancestor(u, v) or ancestor(v, u) for u, v in BACK)
assert sorted(BACK) == [(0, 2), (3, 5), (6, 3), (7, 9)] and ORDER == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
CHILDREN = {v: [w for w in ORDER if PARENT.get(w) == v] for v in range(N)}
X = {}


def place(v, x):
    """Give the leaves of the subtree of v the places x, x + 1, ... and each inner vertex the mean of its children."""
    if not CHILDREN[v]:
        X[v] = x
        return x + 1
    for w in CHILDREN[v]:
        x = place(w, x)
    X[v] = sum(X[w] for w in CHILDREN[v]) / len(CHILDREN[v])
    return x


place(0, 0)
POS = {v: (0.75 * X[v], -0.38 * DEPTH[v]) for v in range(N)}

ALT = ("A tree drawn downwards from the vertex s at the top, with coloured edges; the vertices carry the numbers 1 to "
       "10 in the order in which depth-first search reached them. Dashed edges, curved, join some vertices to vertices "
       "higher up on their own branch. Two tree edges, from 3 down to 4 and from 2 down to 8, have no dashed edge "
       "over them.")


@figure("d1-dfs-tree", size=(WIDE * 0.6, 2.2), alt=ALT)
def dfs(c):
    for u, v in BACK:
        p, q = POS[u], POS[v]
        dx, dy = q[0] - p[0], q[1] - p[1]
        bend = 0.25 if abs(DEPTH[u] - DEPTH[v]) < 3 else 0.45  # a long edge bends wider, clear of the numbers
        mid = ((p[0] + q[0]) / 2 + bend * dy, (p[1] + q[1]) / 2 - bend * dx)
        pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * mid[0] + t * t * q[0],
                (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * mid[1] + t * t * q[1]) for t in [i / 30 for i in range(31)]]
        c.path(pts, color="muted", width=style.CTRL, dash="dashed")
    for k in TREE:
        c.segment(POS[k[0]], POS[k[1]], color="accent", width=style.CURVE + 0.4)
    for i, v in enumerate(ORDER):
        lab = "s = 1" if v == 0 else str(i + 1)
        c.point(POS[v], lab, pos="above" if v == 0 else "right", r=2.0, size="footnotesize")
