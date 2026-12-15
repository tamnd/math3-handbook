"""D1, Chapter 10, fig:odd-cycle-bipartite. Colours by the parity of the distance, and an odd cycle that blocks them.

Both graphs are the cycle C_6 on 0, ..., 5 with one chord, and 0 is the top vertex. Each vertex carries its distance
from 0 and gets the colour of the parity of its distance
from 0: even distances are filled, odd ones hollow. Left: the chord 03 joins two vertices at distances 0 and 3, and
every edge joins two colours, so the graph is bipartite. Right: the chord 15 makes the triangle 0, 1, 5, and the edge
15 joins two vertices at distance 1; the triangle is drawn in the accent colour. The method: the program
computes the distances by breadth-first search and finds the edges whose ends have one colour.
"""

import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import cycle, graph_plot, ring  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

POS = ring(6, 1.0)


def dist(edges):
    adj = {v: [] for v in range(6)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    d, q = {0: 0}, deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d


LEFT = cycle(6) + [(0, 3)]
RIGHT = cycle(6) + [(1, 5)]
DL, DR = dist(LEFT), dist(RIGHT)
assert all(DL[u] % 2 != DL[v] % 2 for u, v in LEFT)
BAD = [(u, v) for u, v in RIGHT if DR[u] % 2 == DR[v] % 2]
assert BAD == [(1, 5)]
TRI = [(0, 1), (1, 5), (5, 0)]


def labels(d):
    return {v: str(d[v]) for v in range(6)}


ALT = ("Two hexagons with the vertices 0 to 5, each with one chord; each vertex is marked with its distance from the "
       "top vertex 0, and vertices at odd distance are hollow. Left: the chord joins 0 and 3, and each edge joins a filled and a "
       "hollow dot. Right: the chord joins 1 and 5; it joins two hollow dots, and the triangle 0, 1, 5 is in "
       "colour.")


@figure("d1-odd-cycle-bipartite", size=(WIDE * 0.8, 1.45), panels=2, alt=ALT)
def parity(a, b):
    graph_plot(a, POS, LEFT, labels=labels(DL), hollow={v for v in DL if DL[v] % 2}, r=2.4, size="footnotesize")
    a.caption = "bipartite"
    graph_plot(b, POS, RIGHT, labels=labels(DR), hollow={v for v in DR if DR[v] % 2}, accent=TRI, r=2.4,
               size="footnotesize")
    b.caption = "an odd cycle"
