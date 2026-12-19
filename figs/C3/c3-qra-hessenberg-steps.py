"""C3, Chapter 7, fig:qra-hessenberg-steps. The reduction of the 6 by 6 matrix lcg_matrix(6, 2) to Hessenberg form
by four Householder similarities, as hqr.Hessenberg. The program checks the zero pattern after each step: after
P_k the entries below the subdiagonal in the first k columns are zero, and the rest are not. It also checks that
the eigenvalues do not change."""

import numpy as np

from _qra import hessenberg, lcg_matrix
from _qrl import cells
from mhb.figlib import FULL, figure

N = 6
A = lcg_matrix(N, 2)
FRAMES = [A.copy()]
H, Q = hessenberg(A, FRAMES)
for k, F in enumerate(FRAMES):
    for i in range(N):
        for j in range(N):
            assert (F[i, j] == 0) == (j < k and i > j + 1)
assert np.allclose(np.sort_complex(np.linalg.eigvals(H)), np.sort_complex(np.linalg.eigvals(A)))
assert np.allclose(Q.T @ A @ Q, H)


def shade(k):
    def f(i, j):
        if j < k and i > j + 1:
            return None
        if k > 0 and (i >= k or j >= k):
            return ("accent", 0.55)
        return ("muted", 0.6)
    return f


ALT = ("Five grids of 6 by 6 cells, labelled A and after P_1 to after P_4. The first grid is full. In each later "
       "grid one more column has white zero cells below its subdiagonal entry, and accent cells mark the rows "
       "and columns the last reflection changed. The last grid is upper Hessenberg.")


@figure("c3-qra-hessenberg-steps", size=(FULL, 1.35), panels=5, alt=ALT)
def steps(*cvs):
    for k, cv in enumerate(cvs):
        cells(cv, N, N, shade(k))
        cv.caption = "$A$" if k == 0 else f"after $P_{k}$"
