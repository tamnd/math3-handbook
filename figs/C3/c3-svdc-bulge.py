"""C3, Chapter 5, fig:svdc-bulge. The bulge chase of one implicit QR step on a 5 by 5 upper bidiagonal matrix B with
d = (5, 4, 3, 2, 1) and e = (1, 1, 1, 1), with the Wilkinson shift of svd.Shift.

The program applies the eight Givens rotations of the step to the full matrix: a rotation of columns k and k + 1
from the right, then a rotation of rows k and k + 1 from the left. It checks that after each rotation the matrix is
bidiagonal plus one bulge at the place that _svdc.step reports, that the final matrix is the bidiagonal matrix of
_svdc.step, that the singular values do not change, and that the last superdiagonal entry drops from 1 to 0.089.
"""

import numpy as np

from _qrl import cells
from _svdc import givens, shift, step
from mhb.figlib import FULL, figure

N = 5
D0, E0 = np.array([5, 4, 3, 2, 1.0]), np.ones(N - 1)
MU = shift(D0, E0, 0, N - 1)
d, e, BULGES = D0.copy(), E0.copy(), []
step(d, e, 0, N - 1, MU, BULGES)
assert len(BULGES) == 8 and BULGES[-1] is None

B = np.diag(D0) + np.diag(E0, 1)
FRAMES, NAMES = [], []
y, z = B[0, 0] ** 2 - MU, B[0, 0] * B[0, 1]
for k in range(N - 1):
    c, s, _ = givens(y, z)
    B[:, [k, k + 1]] = B[:, [k, k + 1]] @ np.array([[c, -s], [s, c]])
    FRAMES.append(B.copy())
    NAMES.append(f"columns {k + 1}, {k + 2}")
    c, s, _ = givens(B[k, k], B[k + 1, k])
    B[[k, k + 1], :] = np.array([[c, s], [-s, c]]) @ B[[k, k + 1], :]
    FRAMES.append(B.copy())
    NAMES.append(f"rows {k + 1}, {k + 2}")
    if k + 2 < N:
        y, z = B[k, k + 1], B[k, k + 2]

BAND = {(i, i) for i in range(N)} | {(i, i + 1) for i in range(N - 1)}
for W, bulge in zip(FRAMES, BULGES):
    nz = {(i, j) for i in range(N) for j in range(N) if abs(W[i, j]) > 1e-14}
    assert nz - BAND == ({bulge} if bulge else set())
assert np.allclose(np.abs(np.diag(FRAMES[-1])), np.abs(d)) and np.allclose(np.abs(np.diag(FRAMES[-1], 1)), np.abs(e))
assert np.allclose(np.linalg.svd(FRAMES[-1], compute_uv=False), np.linalg.svd(np.diag(D0) + np.diag(E0, 1),
                                                                                compute_uv=False))
assert 0.088 < abs(e[-1]) < 0.09


def shade(W, bulge):
    def f(i, j):
        if (i, j) == bulge:
            return ("accent", 0.4)
        if (i, j) in BAND:
            return ("muted", 0.6)
        return None
    return f


ALT = ("Eight grids of 5 rows and 5 columns in two rows of four. Each grid shades the diagonal and the "
       "superdiagonal in grey. A rotation of columns 1 and 2 puts an accent cell, marked +, below the diagonal "
       "in position (2, 1); the rotation of rows 1 and 2 moves it to (1, 3), above the superdiagonal. The next "
       "rotations move it to (3, 2), (2, 4), (4, 3), (3, 5) and (5, 4), and the last rotation removes it.")


@figure("c3-svdc-bulge", size=(FULL, 2.6), panels=8, cols=4, alt=ALT)
def bulge(*cvs):
    for cv, W, b, name in zip(cvs, FRAMES, BULGES, NAMES):
        cells(cv, N, N, shade(W, b), values=lambda i, j, b=b: "$+$" if (i, j) == b else None)
        cv.caption = name
