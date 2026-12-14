"""A1, Chapter 13, fig:rank-one-sum. A matrix of rank 3 as the sum of three pieces sigma_i u_i v_i^T.

A is the 8 x 8 matrix of zeros and ones that draws a window: its rows are copies of three rows a = (1,...,1),
b = (1,1,0,0,0,0,1,1) and c = (1,1,0,1,1,0,1,1), so its rank is 3. Top row: the three rank-one pieces, which add up
to A. Bottom row: the partial sums A_1, A_2 and A_3 = A. A cell is tinted by its value: accent for positive values,
grey for negative values, white for 0, the darkest for the largest size in the panel group. The method: the program
computes the SVD with svd_checked, checks the rank and that the pieces add up to A.
"""

import numpy as np
from c13kit import svd_checked

from mhb.figlib import FULL, figure, style, tint

ROWS = {"a": [1] * 8, "b": [1, 1, 0, 0, 0, 0, 1, 1], "c": [1, 1, 0, 1, 1, 0, 1, 1]}
A = np.array([ROWS[x] for x in "aabccbaa"], float)
S, U, V = svd_checked(A)
assert int((S > 1e-10).sum()) == 3
PIECES = [S[k] * np.outer(U[:, k], V[:, k]) for k in range(3)]
assert np.allclose(sum(PIECES), A)
SUMS = [sum(PIECES[: k + 1]) for k in range(3)]
assert np.allclose(SUMS[2], A)
TOP = max(abs(P).max() for P in PIECES + SUMS)
ALT = ("Top row: three square grids of tinted cells, joined by plus signs and an equals sign to a grid that shows a "
       "window frame. Bottom row: the partial sums, a blurred frame after one piece, a closer one after two, and the "
       "exact window after three.")


def cells(c, M, x0, y0, w=1.0):
    n = M.shape[0]
    h = w / n
    for i in range(n):
        for j in range(n):
            v = M[i, j] / TOP
            col = tint("accent", 1.0) if abs(v) < 1e-9 else tint("accent" if v > 0 else "ink", 1 - 0.85 * abs(v))
            x, y = x0 + j * h, y0 + (n - 1 - i) * h
            c.path([(x, y), (x + h, y), (x + h, y + h), (x, y + h)], color=col, width=0.1, closed=True, fill=col)
    c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + w), (x0, y0 + w)], color="muted", width=style.CTRL, closed=True)


@figure("a1-rank-one-sum", size=(FULL, 2.9), alt=ALT)
def rank_one(c):
    c.view(-0.1, 7.1, -1.85, 1.35)
    xs = [0, 1.8, 3.6, 5.6]
    for k in range(3):
        cells(c, PIECES[k], xs[k], 0.2)
        c.label((xs[k] + 0.5, 0.2), rf"\sigma_{k + 1}\mathbf{{u}}_{k + 1}\mathbf{{v}}_{k + 1}^{{\mathsf T}}",
                pos="below", size="footnotesize")
    for x in (1.4, 3.2):
        c.label((x, 0.7), "+", pos="center")
    c.label((5.1, 0.7), "=", pos="center")
    cells(c, A, xs[3], 0.2)
    c.label((xs[3] + 0.5, 0.2), "A", pos="below", size="footnotesize")
    for k in range(3):
        cells(c, SUMS[k], xs[k], -1.55)
        c.label((xs[k] + 0.5, -1.55), rf"A_{k + 1}" + (" = A" if k == 2 else ""), pos="below",
                size="footnotesize")
