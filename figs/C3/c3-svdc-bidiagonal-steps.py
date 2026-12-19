"""C3, Chapter 5, fig:svdc-bidiagonal-steps. The zero pattern of a 6 by 4 matrix after each of the six reflections
of the Golub-Kahan bidiagonalization: left, right, left, right, left, left.

A left reflection P_k changes rows k to 6 of columns k to 4 and makes rows k + 1 to 6 of column k zero. A right
reflection Q_k changes columns k + 1 to 4 of rows k to 6 and makes columns k + 2 to 4 of row k zero. The program
runs the bidiagonalization of _svdc (the mirror of svd.Bidiagonalize) on the matrix lcg(24, 5) and checks this
pattern on the numbers, and that the final matrix is upper bidiagonal with the singular values of the start."""

import numpy as np

from _qrl import cells
from _svdc import bidiagonalize, lcg
from mhb.figlib import FULL, figure

M, N = 6, 4
A0 = lcg(24, 5).reshape(M, N)
FRAMES = []
d, e = bidiagonalize(A0, FRAMES)
KIND = ["P_1", "Q_1", "P_2", "Q_2", "P_3", "P_4"]
assert len(FRAMES) == 6
PARTS = []
prev = A0
for f, (W, name) in enumerate(zip(FRAMES, KIND)):
    k = int(name[2]) - 1
    left = name[0] == "P"
    part = {}
    for i in range(M):
        for j in range(N):
            if left:
                touched = i >= k and j >= k
                new0 = j == k and i > k
            else:
                touched = i >= k and j >= k + 1
                new0 = i == k and j >= k + 2
            if new0:
                assert abs(W[i, j]) < 1e-15 and abs(prev[i, j]) > 1e-3
                part[i, j] = "new zero"
            elif abs(W[i, j]) < 1e-15:
                assert abs(prev[i, j]) < 1e-15
                part[i, j] = "zero"
            elif touched:
                assert abs(W[i, j] - prev[i, j]) > 1e-12
                part[i, j] = "changed"
            else:
                assert W[i, j] == prev[i, j]
                part[i, j] = "kept"
    PARTS.append(part)
    prev = W
B = FRAMES[-1][:N]
assert np.allclose(B, np.diag(d) + np.diag(e, 1), atol=1e-15) and np.all(np.abs(FRAMES[-1][N:]) < 1e-15)
assert np.allclose(np.linalg.svd(B, compute_uv=False), np.linalg.svd(A0, compute_uv=False), rtol=1e-14)

SHADE = {"zero": None, "new zero": None, "changed": ("accent", 0.55), "kept": ("muted", 0.6)}

ALT = ("Six grids of 6 rows and 4 columns, after the reflections P1, Q1, P2, Q2, P3 and P4. A left reflection "
       "Pk shades rows k to 6 of columns k to 4 in the accent colour and opens the cells below the diagonal in "
       "column k, marked 0. A right reflection Qk shades columns k + 1 to 4 of rows k to 6 and opens row k to "
       "the right of the superdiagonal. Entries a reflection kept are grey. The last grid keeps only the diagonal and the superdiagonal.")


@figure("c3-svdc-bidiagonal-steps", size=(FULL, 1.45), panels=6, alt=ALT)
def steps(*cvs):
    for cv, part, name in zip(cvs, PARTS, KIND):
        cells(cv, M, N, lambda i, j, p=part: SHADE[p[i, j]],
              values=lambda i, j, p=part: "0" if p[i, j] == "new zero" else None)
        cv.caption = f"${name}$"
