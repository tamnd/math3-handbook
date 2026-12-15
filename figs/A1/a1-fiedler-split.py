"""A1, Chapter 9, fig:fiedler-split. Two dense groups of five vertices joined by two edges, and the Fiedler vector.

Vertices 0 to 9 (drawn 1 to 10); edges 0-1, 0-2, 1-2, 1-3, 2-3, 2-4, 3-4 in the first group, the mirror edges
5-6, 5-7, 6-7, 6-8, 7-8, 7-9, 8-9 in the second, and the joining edges 3-6 and 4-5. The area of each disc is
proportional to the size of the entry of the eigenvector of lambda_2 (filled for positive, hollow for negative).
The method: the program computes the eigenvalues of L with numpy, asserts lambda_2 = 0.444, that the eigenvector is
antisymmetric under the mirror i -> 9 - i with entries 0.448 to -0.448, and that its signs cut exactly the two
joining edges.
"""

import math

import numpy as np

from mhb.figlib import figure, style, tint

EDGES = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (5, 6), (5, 7), (6, 7), (6, 8), (7, 8), (7, 9),
         (8, 9), (3, 6), (4, 5)]
N = 10
ADJ = np.zeros((N, N))
for i, j in EDGES:
    ADJ[i, j] = ADJ[j, i] = 1
L = np.diag(ADJ.sum(axis=1)) - ADJ
W, V = np.linalg.eigh(L)
LAM2, F = W[1], V[:, 1] * (1 if V[0, 1] > 0 else -1)
assert abs(W[0]) < 1e-12 and abs(LAM2 - 0.444) < 5e-4 and W[2] > LAM2 + 0.1
assert np.allclose(F, -F[::-1]) and abs(F[0] - 0.448) < 1e-3
CUT = [(i, j) for i, j in EDGES if F[i] * F[j] < 0]
assert CUT == [(3, 6), (4, 5)]
LEFT = {0: (0.0, 0.5), 1: (0.7, 1.1), 2: (0.8, 0.0), 3: (1.6, 0.9), 4: (1.7, -0.1)}
POS = {**LEFT, **{9 - i: (4.6 - x, y) for i, (x, y) in LEFT.items()}}
RAD = {i: 0.26 * math.sqrt(abs(F[i]) / abs(F[0])) for i in POS}
ALT = ("Ten discs joined by edges in two groups of five, with two edges between the groups. The discs of the left "
       "group are filled, those of the right group hollow, and the discs far from the middle are the largest. A "
       "dashed line cuts the two middle edges.")


@figure("a1-fiedler-split", size=(4.2, 1.8), alt=ALT)
def fiedler_split(c):
    for i, j in EDGES:
        c.segment(POS[i], POS[j], color="accent" if (i, j) in CUT else "muted", width=style.VECTOR)
    for i, p in POS.items():
        pos = F[i] > 0
        c.circle(p, RAD[i], color="ink", width=style.CTRL, fill=tint("accent", 0.4) if pos else "white")
        c.label((p[0], p[1] - RAD[i] - 0.13), f"{F[i]:+.2f}", pos="center", size="scriptsize", color="muted", halo=True)
    c.segment((2.3, -0.55), (2.3, 1.45), color="accent", width=style.CTRL, dash="dashed")
    c.label((2.3, 1.45), rf"\lambda_2 = {LAM2:.3f}", pos="above", color="accent", size="footnotesize")

