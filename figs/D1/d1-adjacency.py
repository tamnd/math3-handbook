"""D1, Chapter 9, fig:adjacency. A graph, its adjacency lists and its adjacency table.

The graph has the vertices 1 to 5 and the edges 1-2, 1-3, 2-3, 3-4 and 4-5. The middle panel lists the neighbours of
each vertex; the right panel is the 5 by 5 matrix with a tinted cell for each 1. The method: the program builds the
lists and the matrix from one edge list and checks that the matrix is symmetric, that its diagonal is 0 and that
the row sums are the lengths of the lists.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import cell  # noqa: E402
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

V = [1, 2, 3, 4, 5]
E = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
ADJ = {v: sorted([b for a, b in E if a == v] + [a for a, b in E if b == v]) for v in V}
A = [[int(j in ADJ[i]) for j in V] for i in V]
assert all(A[i][j] == A[j][i] for i in range(5) for j in range(5))
assert all(A[i][i] == 0 for i in range(5))
assert [sum(r) for r in A] == [len(ADJ[v]) for v in V] == [2, 2, 3, 2, 1]
POS = {1: (0.0, 1.0), 2: (0.0, 0.0), 3: (0.8, 0.5), 4: (1.6, 0.5), 5: (2.4, 0.5)}
LP = {1: "left", 2: "left", 3: "above", 4: "above", 5: "above"}

ALT = ("Three panels. Left: a triangle on the dots 1, 2, 3, with a tail from 3 to 4 to 5. Middle: the adjacency "
       "lists, 1: 2, 3; 2: 1, 3; 3: 1, 2, 4; 4: 3, 5; 5: 4. Right: a five by five grid of 0s and 1s with the 1s "
       "tinted; the rows are 01100, 10100, 11010, 00101 and 00010.")


@figure("d1-adjacency", size=(FULL, 1.75), panels=3, share=False, ratios=(1.25, 0.8, 1), alt=ALT)
def adjacency(a, b, c):
    graph_plot(a, POS, E, labels={v: str(v) for v in V}, lpos=LP)
    a.caption = "the graph"
    for k, v in enumerate(V):
        b.label((0.0, -0.4 * k), str(v) + r"\colon\ " + r",\ ".join(map(str, ADJ[v])), pos="right")
    b.view(-0.1, 1.6, -1.85, 0.2)
    b.caption = "adjacency lists"
    s = 0.3
    for i in range(5):
        c.label((-0.05, (4 - i) * s + s / 2), str(V[i]), pos="left", size="footnotesize")
        c.label((i * s + s / 2, 5 * s + 0.02), str(V[i]), pos="above", size="footnotesize")
        for j in range(5):
            cell(c, j * s, (4 - i) * s, s, bool(A[i][j]), text=str(A[i][j]), size="footnotesize")
    c.caption = "adjacency table"
