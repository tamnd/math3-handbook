"""C3, Chapter 10, fig:arn-lanczos-tridiagonal. The tridiagonal matrix T_5 of five Lanczos steps for the 5-point
matrix of the 100 by 100 grid from the start vector of the opening figure, as a heat map with its entries.

The program checks that the diagonal entries alpha_j lie within 0.06 of 4, the mean of the eigenvalues, that the
off-diagonal entries beta_j lie within 0.25 of 2, and that every entry more than one place from the diagonal of
V_5^T A V_5 is below 1e-12."""

import numpy as np

from _arn import grid_op, lanczos, lcg, tridiag
from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

M, K = 100, 5
ALPHA, BETA, V = lanczos(grid_op(M), lcg(M * M), K)
T = tridiag(ALPHA, BETA)
assert all(abs(a - 4) < 0.06 for a in ALPHA) and all(abs(b - 2) < 0.25 for b in BETA[:K - 1])
G = np.array([V[:, i] @ grid_op(M)(V[:, j]) for i in range(K) for j in range(K)]).reshape(K, K)
assert all(abs(G[i, j]) < 1e-12 for i in range(K) for j in range(K) if abs(i - j) > 1)
assert np.allclose(G, T, atol=1e-12)

ALT = ("A 5 by 5 grid of cells. The diagonal cells hold 3.98, 3.96, 4.05, 4.02 and 4.05 in a dark shade, the cells "
       "next to the diagonal hold 2.02, 2.23, 1.93 and 2.06 on both sides in a lighter shade, and all other cells "
       "are white and empty.")


@figure("c3-arn-lanczos-tridiagonal", size=(WIDE, 1.9), alt=ALT)
def tri(c):
    big = float(np.max(T))
    for i in range(K):
        for j in range(K):
            v = T[i, j]
            fill = tint("accent", 1 - 0.75 * v / big) if v != 0 else None
            c.polygon([(j, -i - 1), (j + 1, -i - 1), (j + 1, -i), (j, -i)], fill=fill, color="muted", width=0.3)
            if v != 0:
                c.label((j + 0.5, -i - 0.5), f"{v:.2f}", pos="center", size="footnotesize", gap=0)
    c.label((0, -K / 2), "T_5 =", pos="left", size="small", gap=6)
