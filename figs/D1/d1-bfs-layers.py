"""D1, Chapter 10, fig:bfs-layers. The layers of breadth-first search from a vertex s.

The graph has 11 vertices. Each vertex stands in the column of its distance from s, from 0 to 4. The edges by which
the search first reaches a vertex, the tree of the search, are in the accent colour; the other edges are grey. Each
edge joins two vertices of one layer or of two neighbouring layers. The method: the program runs breadth-first search
with a queue, places each layer in a column with its distance below, and checks that no edge skips a layer.
"""

import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N = 11
EDGES = [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (2, 5), (3, 5), (3, 6), (4, 7), (5, 7), (5, 8), (6, 8), (7, 9),
         (8, 9), (8, 10), (1, 2), (9, 10)]
ADJ = {v: [] for v in range(N)}
for u, v in EDGES:
    ADJ[u].append(v)
    ADJ[v].append(u)
DIST, PARENT = {0: 0}, {}
Q = deque([0])
while Q:
    u = Q.popleft()
    for v in ADJ[u]:
        if v not in DIST:
            DIST[v], PARENT[v] = DIST[u] + 1, u
            Q.append(v)
assert len(DIST) == N and [len([v for v in DIST if DIST[v] == d]) for d in range(5)] == [1, 3, 3, 2, 2] and all(abs(DIST[u] - DIST[v]) <= 1 for u, v in EDGES)
LAYERS = {}
for v in range(N):
    LAYERS.setdefault(DIST[v], []).append(v)
POS = {}
for d, vs in LAYERS.items():
    for i, v in enumerate(vs):
        POS[v] = (1.1 * d, 0.55 * ((len(vs) - 1) / 2 - i))
TREE = [(v, p) for v, p in PARENT.items()]
LAB = {0: "s"}

ALT = ("A graph drawn in five columns. The column on the left holds only the vertex s. The next columns hold the "
       "vertices at distance 1, 2, 3 and 4 from s, with 3, 3, 2 and 2 vertices; the distance is written under each column. Coloured edges form a tree that "
       "reaches each vertex from the previous column; grey edges join vertices of one column or of two neighbouring "
       "columns.")


@figure("d1-bfs-layers", size=(WIDE, 1.55), alt=ALT)
def layers(c):
    graph_plot(c, POS, EDGES, labels=LAB, lpos={0: "left"}, accent=TREE,
               light=[e for e in EDGES if e not in TREE and e[::-1] not in TREE])
    for d in LAYERS:
        c.label((1.1 * d, -0.78), str(d), pos="center", size="footnotesize", color="muted")
