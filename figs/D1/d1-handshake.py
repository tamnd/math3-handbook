"""D1, Chapter 9, fig:handshake. Each edge has two ends, so the degrees add up to twice the number of edges.

The graph has 6 vertices and 7 edges. Each vertex carries its degree, and each edge has a short accent mark at each
of its two ends; the marks at a vertex number its degree. The two vertices of odd degree are hollow. The method: the
program computes the degrees from the edge list and checks the sum 14 = 2 * 7 and the even number of odd degrees.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

POS = [(0.0, 1.0), (1.3, 1.35), (2.5, 0.9), (2.1, -0.2), (0.9, -0.35), (-0.5, -0.1)]
EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 4), (4, 5)]
DEG = [sum(v in e for e in EDGES) for v in range(6)]
assert DEG == [2, 3, 2, 2, 4, 1]
assert sum(DEG) == 2 * len(EDGES) == 14
ODD = {v for v in range(6) if DEG[v] % 2}
assert len(ODD) == 2

ALT = ("A graph with six dots and seven edges. Next to each dot is its degree: 2, 3, 2, 2, 4 and 1. Each edge has a "
       "short thick coloured piece at each of its two ends. The two dots of odd degree, 3 and 1, are hollow.")


@figure("d1-handshake", size=(WIDE * 0.75, 1.8), alt=ALT)
def handshake(c):
    graph_plot(c, POS, EDGES, labels=[str(d) for d in DEG], hollow=ODD, r=2.4)
    for u, v in EDGES:
        for a, b in ((u, v), (v, u)):
            p, q = np.asarray(POS[a]), np.asarray(POS[b])
            d = (q - p) / np.linalg.norm(q - p)
            c.segment(p + 0.07 * d, p + 0.3 * d, color="accent", width=style.CURVE * 2.2)
