"""D1, Chapter 11, fig:tree-leaves. A tree with 12 vertices, its 7 leaves, and a longest path.

The leaves are drawn hollow. A longest path, of length 5, is in the accent colour; its two ends are leaves, as in the
proof that a tree has two leaves. The method: the program checks that the graph is a tree, counts the leaves against
the formula 2 + sum over the vertices of degree at least 3 of (degree - 2), and checks by breadth-first search from
every vertex that no path is longer than the coloured one.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

POS = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (1, 0.8), (2, -0.8), (1.5, -1.5), (2.5, -1.5), (3, 0.8),
       (3.8, 1.3), (3.7, -0.7)]
EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (2, 6), (6, 7), (6, 8), (3, 9), (9, 10), (3, 11)]
N = len(POS)
ADJ = {v: [] for v in range(N)}
for u, v in EDGES:
    ADJ[u].append(v)
    ADJ[v].append(u)


def dist(s):
    d = {s: 0}
    queue = [s]
    for u in queue:
        for v in ADJ[u]:
            if v not in d:
                d[v] = d[u] + 1
                queue.append(v)
    return d


assert len(EDGES) == N - 1 and len(dist(0)) == N
LEAVES = [v for v in range(N) if len(ADJ[v]) == 1]
assert len(LEAVES) == 7 == 2 + sum(len(ADJ[v]) - 2 for v in range(N) if len(ADJ[v]) >= 3)
LONG = [7, 6, 2, 3, 9, 10]
assert all(LONG[i + 1] in ADJ[LONG[i]] for i in range(len(LONG) - 1))
assert max(max(dist(s).values()) for s in range(N)) == len(LONG) - 1
assert LONG[0] in LEAVES and LONG[-1] in LEAVES

ALT = ("A tree with twelve dots. A horizontal spine of five dots has branches above and below; the seven leaves are "
       "drawn as hollow circles. A path of five coloured edges runs from a leaf at the bottom, up through the spine, "
       "to a leaf at the top right.")


@figure("d1-tree-leaves", size=(WIDE * 0.6, 1.6), alt=ALT)
def tree_leaves(c):
    graph_plot(c, POS, EDGES, accent=list(zip(LONG, LONG[1:])), hollow=set(LEAVES))
