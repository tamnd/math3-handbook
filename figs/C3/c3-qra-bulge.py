"""C3, Chapter 7, fig:qra-bulge. One Francis double shift step on the 6 by 6 upper Hessenberg matrix of
lcg_matrix(6, 2), with the shifts from its trailing 2 by 2 block, as hqr.Step. The program checks that after the
3 by 3 reflection P_k (k = 1, 2, 3, 4) the entries below the subdiagonal are exactly the bulge entries
(k + 1, k - 1), (k + 2, k - 1) and (k + 2, k), counted from 0, that lie inside the matrix. It also checks that
the last reflection P_5, of order 2, leaves an upper Hessenberg matrix, and that the eigenvalues do not change."""

import numpy as np

from _qra import francis_step, hessenberg, lcg_matrix
from _qrl import cells
from mhb.figlib import FULL, figure

N = 6
H, _ = hessenberg(lcg_matrix(N, 2))
T = H.copy()
s, t = T[4, 4] + T[5, 5], T[4, 4] * T[5, 5] - T[4, 5] * T[5, 4]
FRAMES = [H.copy()]
francis_step(T, 0, N - 1, s, t, FRAMES)
assert len(FRAMES) == 6
BULGES = []
for k, F in enumerate(FRAMES):
    extra = {(i, j) for i in range(N) for j in range(N) if i > j + 1 and abs(F[i, j]) > 1e-15}
    want = set() if k in (0, 5) else {p for p in ((k + 1, k - 1), (k + 2, k - 1), (k + 2, k)) if p[0] < N}
    assert extra == want, (k, extra)
    BULGES.append(want)
assert np.allclose(np.sort_complex(np.linalg.eigvals(T)), np.sort_complex(np.linalg.eigvals(H)))


def shade(F, bulge):
    def f(i, j):
        if (i, j) in bulge:
            return ("accent", 0.4)
        if i <= j + 1:
            return ("muted", 0.6)
        return None
    return f


ALT = ("Six grids of 6 by 6 cells in a row. The first is upper Hessenberg. In the next three a triangle of three "
       "accent cells, the bulge, sits below the subdiagonal and moves one place down and right each time. In the "
       "fifth only one accent cell, (6, 4), is left. The last grid is upper Hessenberg again.")

NAMES = ["$H$"] + [f"after $P_{k}$" for k in range(1, 6)]


@figure("c3-qra-bulge", size=(FULL, 1.25), panels=6, alt=ALT)
def bulge(*cvs):
    for cv, F, b, name in zip(cvs, FRAMES, BULGES, NAMES):
        cells(cv, N, N, shade(F, b))
        cv.caption = name
