"""A2, Chapter 1, fig:fld-hom-grid. Hom(F^3, F^2) as the 2 by 3 matrices, with the basis E_ij.

E_ij has the entry 1 at the place (i, j) and 0 elsewhere. As a map, E_ij sends e_j to the basis vector f_i of F^2 and
the other e_k to 0. Every 2 by 3 matrix is the combination sum a_ij E_ij in one way, so the six E_ij are a basis and
dim Hom(F^3, F^2) = 6 = 3 * 2. The program checks this independence by flattening the six matrices.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

M, N = 2, 3
E = {}
for i in range(M):
    for j in range(N):
        e = np.zeros((M, N))
        e[i, j] = 1
        E[i, j] = e
assert np.linalg.matrix_rank(np.array([e.ravel() for e in E.values()])) == M * N
A = np.array([[2, 0, -1], [1, 3, 0]])
assert np.array_equal(sum(A[i, j] * E[i, j] for i in range(M) for j in range(N)), A)

ALT = ("Six small grids of two rows and three columns. In each grid one cell is coloured and holds a 1, and the "
       "other cells hold 0. The coloured cell runs over all six places, and each grid is labelled E_ij with its "
       "row i and column j.")


@figure("a2-fld-hom-grid", size=(FULL, 1.1), alt=ALT)
def hom_grid(c):
    w = 0.42
    for k, (i, j) in enumerate(sorted(E)):
        x0 = k * (N * w + 0.45)
        for r in range(M):
            for s in range(N):
                one = (r, s) == (i, j)
                y = (M - 1 - r) * w
                c.path([(x0 + s * w, y), (x0 + (s + 1) * w, y), (x0 + (s + 1) * w, y + w), (x0 + s * w, y + w)],
                       closed=True, color="muted", width=0.4, fill=tint("accent", 0.6) if one else None)
                c.label((x0 + (s + 0.5) * w, y + w / 2), "1" if one else "0", pos="center", size="scriptsize")
        c.label((x0 + N * w / 2, 0), f"E_{{{i + 1}{j + 1}}}", pos="below", size="footnotesize")
