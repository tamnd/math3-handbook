"""D1, Chapter 10, fig:components. A graph with 10 vertices and three connected components.

The components are a 5-vertex piece with a cycle, a path with 4 vertices, and one isolated vertex. A dashed frame
goes round each component. The method: the program finds the components by merging labels along the edges and checks
that there are three of them, of sizes 5, 4 and 1.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

POS = [(0.0, 0.0), (0.9, 0.0), (1.2, 0.8), (0.45, 1.3), (-0.3, 0.8),
       (2.2, 0.2), (2.9, 0.9), (3.6, 0.3), (4.3, 1.0),
       (5.2, 0.5)]
EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (5, 6), (6, 7), (7, 8)]

label = list(range(10))
for _ in range(10):
    for u, v in EDGES:
        label[u] = label[v] = min(label[u], label[v])
COMP = {}
for v, l in enumerate(label):
    COMP.setdefault(l, []).append(v)
assert sorted(len(c) for c in COMP.values()) == [1, 4, 5]

ALT = ("Ten dots in three groups, each inside a dashed frame. Left: five dots joined in a pentagon with one diagonal. "
       "Middle: four dots joined in a zigzag path. Right: one dot with no edge.")


@figure("d1-components", size=(WIDE, 1.3), alt=ALT)
def components(c):
    graph_plot(c, POS, EDGES)
    for vs in COMP.values():
        xs, ys = [POS[v][0] for v in vs], [POS[v][1] for v in vs]
        c.rounded_rect(min(xs) - 0.25, min(ys) - 0.25, max(xs) + 0.25, max(ys) + 0.25, 0.2, color="muted",
                       dash="dashed", width=0.5)
