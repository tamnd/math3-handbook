"""C3, Chapter 9, fig:cit-red-black. The red-black colouring of the 7 by 7 grid and the spy plot of the 5-point
matrix in the red-black order.

The program checks that each edge of the grid joins a red point to a black point, that there are 25 red and 24
black points, and that the two diagonal blocks of the permuted matrix are diagonal."""

import numpy as np

from _cit import five_point, red_black
from _spm import spy
from mhb.figlib import WIDE, figure

M = 7
N = M * M
ORD = red_black(M)
R = sum(1 for v in range(N) if sum(divmod(v, M)) % 2 == 0)
assert R == 25 and N - R == 24
A = five_point(M)
P = A[np.ix_(ORD, ORD)]
assert np.count_nonzero(P[:R, :R] - np.diag(np.diag(P[:R, :R]))) == 0
assert np.count_nonzero(P[R:, R:] - np.diag(np.diag(P[R:, R:]))) == 0
ENT = {(i, j) for i in range(N) for j in range(N) if P[i, j] != 0}
assert len(ENT) == 49 + 2 * 84

ALT = ("Left: a 7 by 7 grid of points joined to their neighbours, coloured like a chessboard, filled accent points (red) "
       "where i + j is even and hollow points (black) where it is odd; every edge joins a filled and a hollow "
       "point. Right: the spy plot of the 49 by 49 matrix in the red-black order: two diagonal lines in the "
       "diagonal blocks of sizes 25 and 24, and scattered entries in the two blocks off the diagonal.")


@figure("c3-cit-red-black", size=(WIDE, 2.2), panels=2, alt=ALT)
def redblack(a, b):
    for v in range(N):
        i, j = divmod(v, M)
        if j < M - 1:
            a.segment((j, -i), (j + 1, -i), color="muted", width=0.5)
        if i < M - 1:
            a.segment((j, -i), (j, -i - 1), color="muted", width=0.5)
    for v in range(N):
        i, j = divmod(v, M)
        a.point((j, -i), r=2.2, color="accent" if (i + j) % 2 == 0 else "ink", hollow=(i + j) % 2 == 1)
    spy(b, ENT, N, size=6, mark={(i, j) for (i, j) in ENT if i == j}, mcolor="accent")
    b.segment((6 * R / N, 0), (6 * R / N, 6), color="muted", width=0.4, dash="dashed")
    b.segment((0, 6 - 6 * R / N), (6, 6 - 6 * R / N), color="muted", width=0.4, dash="dashed")
