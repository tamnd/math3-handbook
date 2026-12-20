"""D3, Chapter 11, fig:srg-hoffman-singleton. The Hoffman-Singleton graph from five pentagons and five pentagrams.

The vertex j of the pentagon P_h is adjacent to j +- 1 in P_h, the vertex j of the pentagram Q_i to j +- 2 in Q_i,
and the vertex j of P_h to the vertex hi + j of Q_i, modulo 5. The method: the program builds the 50 vertices and
175 edges, checks the parameters (50, 7, 0, 1), and draws the 50 edges inside the pentagons and pentagrams with the 5
edges from the vertex 0 of P_1, which go to the vertex i of each Q_i.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

VS = [(t, h, j) for t in "PQ" for h in range(5) for j in range(5)]
EDGES = [(("P", h, j), ("P", h, (j + 1) % 5)) for h in range(5) for j in range(5)] + \
        [(("Q", i, j), ("Q", i, (j + 2) % 5)) for i in range(5) for j in range(5)] + \
        [(("P", h, j), ("Q", i, (h * i + j) % 5)) for h in range(5) for i in range(5) for j in range(5)]
ADJ = adjacency(VS, EDGES)
assert len(EDGES) == 175 and all(len(ADJ[v]) == 7 for v in VS)
for u, v in combinations(VS, 2):
    n = len(set(ADJ[u]) & set(ADJ[v]))
    assert n == (0 if v in ADJ[u] else 1)
CROSS = [(("P", 1, 0), w) for w in ADJ[("P", 1, 0)] if w[0] == "Q"]
assert sorted(w for _, w in CROSS) == [("Q", i, i) for i in range(5)]

ALT = ("Two rows of five small five-sided figures. The top row has five pentagons labelled P0 to P4, the bottom row "
       "five five-pointed stars labelled Q0 to Q4, each with its vertices numbered 0 to 4. Five colored edges run "
       "from the vertex 0 of P1 to the vertex 0 of Q0, 1 of Q1, 2 of Q2, 3 of Q3 and 4 of Q4.")

GAP, R = 1.3, 0.4


def place(t, h, j):
    cx, cy = GAP * (h - 2), (1.0 if t == "P" else -1.0)
    return ring(5, R, start=90.0 if t == "Q" else -90.0, cx=cx, cy=cy)[j]


@figure("d3-srg-hoffman-singleton", size=(5.2, 2.7), alt=ALT)
def hs(c):
    for u, v in EDGES:
        if u[0] == v[0]:
            edge(c, place(*u), place(*v), width=style.VECTOR)
    for u, v in CROSS:
        edge(c, place(*u), place(*v), color="series1", width=style.VECTOR)
    for t, h, j in VS:
        p = place(t, h, j)
        cx, cy = GAP * (h - 2), (1.0 if t == "P" else -1.0)
        mark = (t, h, j) in {u for e in CROSS for u in e}
        c.point(p, r=2.3 if mark else 1.8, color="series1" if mark else "ink")
        d = ((p[0] - cx) / R * 0.15, (p[1] - cy) / R * 0.15)
        if t == "Q" and j in (1, 4):
            d = (d[0] * 0.4, 0.13)
        elif mark and t == "P":
            d = (0.16, 0.02)
        c.label((p[0] + d[0], p[1] + d[1]), str(j), pos="center", size="scriptsize")
    for h in range(5):
        c.label((GAP * (h - 2), 1.68), f"P_{h}", pos="center")
        c.label((GAP * (h - 2), -1.68), f"Q_{h}", pos="center")
