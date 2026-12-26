"""D3, Chapter 3, fig:fctr-bridged-cubic. A cubic graph with one bridge, and its bridge in every perfect matching.

Each side is K_4 with the edge uv removed and a new vertex z joined to u and v; the bridge joins the two vertices z.
The method: the program lists all perfect matchings by brute force, checks that there is one, and checks that each
of them contains the bridge.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, is_matching  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

SIDE = [("u", "p"), ("u", "q"), ("v", "p"), ("v", "q"), ("p", "q"), ("z", "u"), ("z", "v")]
EDGES = [(a + s, b + s) for s in "12" for a, b in SIDE] + [("z1", "z2")]
V = sorted({x for e in EDGES for x in e})
ADJ = adjacency(V, EDGES)
assert all(len(ADJ[v]) == 3 for v in V)
PMS = [m for m in combinations(EDGES, 5) if is_matching(ADJ, m)]
assert PMS and all(("z1", "z2") in m for m in PMS)
M = [("z1", "z2"), ("u1", "p1"), ("v1", "q1"), ("u2", "p2"), ("v2", "q2")]
assert sorted(M) in [sorted(m) for m in PMS]

POS = {"z1": (-0.45, 0.0), "u1": (-1.05, 0.55), "v1": (-1.05, -0.55), "p1": (-1.95, 0.55), "q1": (-1.95, -0.55),
       "z2": (0.45, 0.0), "u2": (1.05, 0.55), "v2": (1.05, -0.55), "p2": (1.95, 0.55), "q2": (1.95, -0.55)}
LAB = {"z1": "z", "z2": "z'"}

ALT = ("Two groups of five dots, left and right, joined by one horizontal line in the middle, the bridge. Each group "
       "is a square with both diagonals but without the side nearest the middle, and a fifth dot, z or z', joined to "
       "the two dots of that side. A perfect matching is drawn thick: the bridge and two lines in each square.")


@figure("d3-fctr-bridged-cubic", size=(WIDE * 0.55, 1.3), alt=ALT)
def bridged_cubic(c):
    for u, v in EDGES:
        thick = (u, v) in M or (v, u) in M
        edge(c, POS[u], POS[v], color="accent" if (u, v) == ("z1", "z2") else ("ink" if thick else "muted"),
             width=style.CURVE * 1.8 if thick else style.VECTOR)
    for v, p in POS.items():
        c.point(p, LAB.get(v), pos="below", r=2.4)
