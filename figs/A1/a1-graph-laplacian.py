"""A1, Chapter 9, fig:graph-laplacian. The square with a diagonal and its Laplacian L = D - A.

The graph has the vertices 1 to 4 and the directed edges 1 -> 2, 2 -> 3, 3 -> 4, 4 -> 1, 1 -> 3, as in ex:lap-square.
(a) The graph with arrows. (b) L, with the degrees on the diagonal tinted. The method: the program builds the
incidence matrix B (row k: -1 at the start, +1 at the end of edge k), asserts that B^T B = D - A for the degree
matrix D and the adjacency matrix A, and that each row of L adds up to 0.
"""

import numpy as np

from c3kit import cells

from mhb.figlib import FULL, figure, style

EDGES = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]
N = 4
B = np.zeros((len(EDGES), N), dtype=int)
for k, (i, j) in enumerate(EDGES):
    B[k, i - 1], B[k, j - 1] = -1, 1
ADJ = np.zeros((N, N), dtype=int)
for i, j in EDGES:
    ADJ[i - 1, j - 1] = ADJ[j - 1, i - 1] = 1
L = B.T @ B
assert (L == np.diag(ADJ.sum(axis=1)) - ADJ).all() and (L.sum(axis=1) == 0).all()
assert L.tolist() == [[3, -1, -1, -1], [-1, 2, -1, 0], [-1, -1, 3, -1], [-1, 0, -1, 2]]
POS = {1: (0.0, 1.4), 2: (1.4, 1.4), 3: (1.4, 0.0), 4: (0.0, 0.0)}
SPOT = {1: "above left", 2: "above right", 3: "below right", 4: "below left"}
ALT = ("Left: four vertices at the corners of a square with arrows along the four sides and one diagonal. Right: "
       "the 4 by 4 Laplacian matrix with the degrees 3, 2, 3, 2 on the tinted diagonal and -1 or 0 elsewhere.")


@figure("a1-graph-laplacian", size=(FULL, 1.9), panels=2, ratios=(1, 1.2), share=False, alt=ALT)
def graph_laplacian(a, b):
    for i, j in EDGES:
        p, q = np.array(POS[i]), np.array(POS[j])
        d = (q - p) / np.linalg.norm(q - p) * 0.13
        a.arrow(tuple(p + d), tuple(q - d), color="muted", width=style.VECTOR)
    for v, p in POS.items():
        a.point(p, str(v), pos=SPOT[v], r=2.2)
    a.caption = "the graph"
    cells(b, L.tolist(), tinted={(i, i) for i in range(N)}, k=0.6)
    b.caption = "$L = D - A$"
