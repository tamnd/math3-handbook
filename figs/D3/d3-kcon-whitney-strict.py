"""D3, Chapter 1, fig:kcon-whitney-strict. A graph with connectivity 1, edge connectivity 2 and least degree 3.

Two copies of K_4, with the vertices a1 to a4 and b1 to b4, and a vertex v joined to a1, a2, b1 and b2. The vertex v
separates the graph, and so do the two edges v a1 and v a2, but no single edge does; each vertex of a K_4 has degree 3
or 4, and v has degree 4. The method: the program computes the three numbers by their definitions.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge, kappa, key  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

A, B, V = [0, 1, 2, 3], [4, 5, 6, 7], 8
EDGES = list(combinations(A, 2)) + list(combinations(B, 2)) + [(V, 0), (V, 1), (V, 4), (V, 5)]
ADJ = adjacency(9, EDGES)


def edge_kappa():
    for k in range(len(EDGES)):
        for F in combinations(EDGES, k):
            if len(components(adjacency(9, [e for e in EDGES if e not in F]))) > 1:
                return k, F


K, (KK, CUT), DELTA = kappa(ADJ), edge_kappa(), min(len(ADJ[v]) for v in ADJ)
assert (K, KK, DELTA) == (1, 2, 3) and set(CUT) == {(V, 0), (V, 1)}
POS = {0: (-0.55, 0.45), 1: (-0.55, -0.45), 2: (-1.45, 0.45), 3: (-1.45, -0.45), 4: (0.55, 0.45),
       5: (0.55, -0.45), 6: (1.45, 0.45), 7: (1.45, -0.45), 8: (0.0, 0.0)}
LAB = {0: "a_1", 1: "a_2", 2: "a_3", 3: "a_4", 4: "b_1", 5: "b_2", 6: "b_3", 7: "b_4", 8: "v"}
LPOS = {0: "above", 1: "below", 2: "left", 3: "left", 4: "above", 5: "below", 6: "right", 7: "right", 8: "above"}

ALT = ("Two groups of four dots, each with all six lines between them, on the left and on the right. A dot v in the "
       "middle has lines to two dots of each group. The two lines from v to the left group are dashed and colored, "
       "and v is drawn hollow and larger.")


@figure("d3-kcon-whitney-strict", size=(WIDE * 0.7, 1.2), alt=ALT)
def strict(c):
    for e in EDGES:
        if key(e) in {key(f) for f in CUT}:
            edge(c, POS[e[0]], POS[e[1]], color="accent", width=style.CURVE, dash="dashed")
        else:
            edge(c, POS[e[0]], POS[e[1]])
    for v in range(9):
        c.point(POS[v], LAB[v], pos=LPOS[v], hollow=v == V, r=3.0 if v == V else 2.0, color="accent" if v == V else "ink")
