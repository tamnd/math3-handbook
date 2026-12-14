"""A1, Chapter 12, fig:cholesky-pattern. The zeros of A that survive in its Cholesky factor L depend on the order.

The arrow matrix of order 8 with a full first row and column: its factor L is full below the diagonal (fill-in).
The same matrix with the full row and column moved last: L keeps every zero. The method: the program builds both
matrices with 10 on the diagonal and 1 in the arrow, takes numpy.linalg.cholesky, and draws a cell for each entry of
L that is not zero; cells that are zero in A but not in L (fill-in) are shaded lighter. It checks the count of
fill-in cells: 21 in the first order, 0 in the second.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

N = 8


def arrow(first: bool):
    A = 10 * np.eye(N)
    k = 0 if first else N - 1
    A[k, :] = A[:, k] = 1
    A[k, k] = 10
    return A


CASES = []
for first in (True, False):
    A = arrow(first)
    L = np.linalg.cholesky(A)
    assert np.allclose(L @ L.T, A)
    nz_a = np.abs(np.tril(A)) > 1e-12
    nz_l = np.abs(L) > 1e-12
    fill = nz_l & ~nz_a
    CASES.append((A, nz_a, nz_l, fill))
assert CASES[0][3].sum() == (N - 1) * (N - 2) // 2 == 21 and CASES[1][3].sum() == 0
ALT = ("Four grids of 8 by 8 cells. An arrow matrix with its full row and column first, and its Cholesky factor, "
       "which is full below the diagonal. The same matrix with the full row and column last, and its factor, which "
       "has the same zeros as the matrix.")


def cells(c, mask, fill=None):
    c.polygon([(0, 0), (N, 0), (N, -N), (0, -N)], color="muted", width=style.CONSTR)
    for i in range(N):
        for j in range(N):
            if mask[i, j]:
                k = 0.75 if fill is not None and fill[i, j] else 0.15
                c.polygon([(j + 0.08, -i - 0.08), (j + 0.92, -i - 0.08), (j + 0.92, -i - 0.92),
                           (j + 0.08, -i - 0.92)], color=None, fill=f"accent!{round(100 * (1 - k))}!white")


@figure("a1-cholesky-pattern", size=(FULL, 1.7), panels=4, alt=ALT)
def pattern(a, b, c, d):
    (A1, na1, nl1, f1), (A2, na2, nl2, f2) = CASES
    cells(a, np.abs(A1) > 0)
    cells(b, nl1, f1)
    cells(c, np.abs(A2) > 0)
    cells(d, nl2, f2)
    a.caption = "$A$"
    b.caption = "$L$: 21 new entries"
    c.caption = "$A$ reordered"
    d.caption = "$L$: no new entries"
