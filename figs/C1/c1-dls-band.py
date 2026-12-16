"""C1, Chapter 7, fig:dls-band. A band matrix with lower bandwidth p = 2 and upper bandwidth q = 1, and its factors.

The program builds a random 10 x 10 matrix with this band (numpy seed 5), factors it with the Python copy of
Factor without and with partial pivoting, and checks prop:dls-band-lu: without pivoting L has lower bandwidth 2 and
U upper bandwidth 1; with partial pivoting U has upper bandwidth at most p + q = 3, and here it reaches 3."""

import numpy as np

from _dls import factor, grid
from mhb.figlib import FULL, figure

N, P, Q = 10, 2, 1
rng = np.random.default_rng(5)
A = [[float(rng.standard_normal()) if -P <= j - i <= Q else 0.0 for j in range(N)] for i in range(N)]


def bands(M):
    lo = max((i - j for i in range(N) for j in range(N) if M[i][j] != 0), default=0)
    up = max((j - i for i in range(N) for j in range(N) if M[i][j] != 0), default=0)
    return lo, up


a, _p = factor(A, pivot=False)
L = [[a[i][j] if j < i else (1.0 if i == j else 0.0) for j in range(N)] for i in range(N)]
U = [[a[i][j] if j >= i else 0.0 for j in range(N)] for i in range(N)]
assert bands(A) == (P, Q) and bands(L)[0] == P and bands(U) == (0, Q)
ap, _p = factor(A, pivot=True)
UP = [[ap[i][j] if j >= i else 0.0 for j in range(N)] for i in range(N)]
assert bands(UP) == (0, P + Q)


def pat(M, base=None):
    return [[0 if M[i][j] == 0 else (2 if base is not None and base[i][j] == 0 else 1) for j in range(N)]
            for i in range(N)]


ALT = ("Four 10 by 10 grids of squares. Panel (a) shows a band matrix: filled squares on the diagonal, one "
       "diagonal above it and two below. Panel (b), the factor L, fills the diagonal and the two diagonals below. "
       "Panel (c), the factor U without pivoting, fills the diagonal and one diagonal above. Panel (d), U with "
       "partial pivoting, has entries up to three diagonals above the diagonal; the entries outside the band of "
       "panel (c) are in the accent colour.")


@figure("c1-dls-band", size=(FULL, 1.6), panels=4, alt=ALT)
def band(a_, b_, c_, d_):
    for cv, M, cap, base in ((a_, A, "$A$", None), (b_, L, "$L$", None), (c_, U, "$U$, no pivoting", None),
                             (d_, UP, "$U$, partial pivoting", U)):
        grid(cv, pat(M, base))
        cv.caption = cap
