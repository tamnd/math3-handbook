"""A1, Chapter 9, fig:components-nullspace. A graph in two pieces and the null space of its Laplacian.

The graph of ex:lap-two-pieces: a triangle on 1, 2, 3 and the path 4 - 5 - 6. (a) and (b) The graph with the values
of the indicator vectors (1, 1, 1, 0, 0, 0) and (0, 0, 0, 1, 1, 1) on the vertices; the vertices where the value is
1 are drawn in the accent. (c) The 6 by 6 Laplacian, block diagonal. The method: the program builds L = D - A,
asserts L x = 0 for both vectors, and that L has rank 4, so that the two vectors are a basis of N(L).
"""

import numpy as np

from c3kit import cells

from mhb.figlib import FULL, figure, style

EDGES = [(1, 2), (2, 3), (1, 3), (4, 5), (5, 6)]
N = 6
ADJ = np.zeros((N, N), dtype=int)
for i, j in EDGES:
    ADJ[i - 1, j - 1] = ADJ[j - 1, i - 1] = 1
L = np.diag(ADJ.sum(axis=1)) - ADJ
X1, X2 = np.array([1, 1, 1, 0, 0, 0]), np.array([0, 0, 0, 1, 1, 1])
assert not (L @ X1).any() and not (L @ X2).any() and np.linalg.matrix_rank(L) == N - 2
POS = {1: (0.0, 0.0), 2: (0.9, 0.0), 3: (0.45, 0.78), 4: (1.6, 0.0), 5: (2.05, 0.78), 6: (2.5, 0.0)}
SPOT = {1: "below", 2: "below", 3: "above", 4: "below", 5: "above", 6: "below"}
ALT = ("Two copies of a graph made of a triangle and a separate path of three vertices, with the values 1 on one "
       "piece and 0 on the other, and the 6 by 6 Laplacian matrix made of two diagonal blocks.")


def pieces(c, x):
    for i, j in EDGES:
        c.segment(POS[i], POS[j], color="muted", width=style.VECTOR)
    for v, p in POS.items():
        on = bool(x[v - 1])
        c.point(p, rf"{x[v - 1]}", pos=SPOT[v], r=2.4, color="accent" if on else "ink")


@figure("a1-components-nullspace", size=(FULL, 1.7), panels=3, ratios=(1, 1, 1.15), share=False, alt=ALT)
def components_nullspace(a, b, c):
    pieces(a, X1)
    a.caption = r"$\mathbf{x} = (1, 1, 1, 0, 0, 0)$"
    pieces(b, X2)
    b.caption = r"$\mathbf{x} = (0, 0, 0, 1, 1, 1)$"
    cells(c, L.tolist(), tinted={(i, j) for i in range(3) for j in range(3)} | {(i, j) for i in range(3, 6)
                                                                               for j in range(3, 6)}, k=0.75)
    c.caption = "$L$"
