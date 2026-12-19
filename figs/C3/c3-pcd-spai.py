"""C3, Chapter 13, fig:pcd-spai. The patterns of the sparse approximate inverse M of the 5-point matrix A of the 8 by
8 grid, on the pattern of A, and of the exact inverse A^-1, as in the Go test TestSPAI. The entries of A^-1 below 1
percent of the largest are drawn in grey. The program checks ||A M - I||_F = 2.013 against 3.742 for the Jacobi
preconditioner M = I/4, that M has the 288 nonzeros of A, that an interior column of M has 17/61 on the diagonal
and 3/61 at the four neighbours, that every entry of A^-1 is nonzero, and that 3756 of them exceed 1 percent of the
largest."""

import numpy as np

from _pcd import dense, grid, spai
from _spm import spy
from mhb.figlib import WIDE, figure

A = grid(8)
D = dense(A)
M = spai(A)
INV = np.abs(np.linalg.inv(D))
assert [round(np.linalg.norm(D @ M - np.eye(64)), 3), round(np.linalg.norm(np.eye(64) - D / 4), 3)] == [2.013, 3.742]
assert np.count_nonzero(M) == 288 == np.count_nonzero(D)
assert np.allclose(M[[19, 26, 27, 28, 35], 27], [3 / 61, 3 / 61, 17 / 61, 3 / 61, 3 / 61])
assert np.count_nonzero(M[:, 27]) == 5
assert int(np.sum(INV > 1e-12)) == 4096 and int(np.sum(INV > 0.01 * INV.max())) == 3756
PAT_M = {(i, j) for i in range(64) for j in range(64) if M[i, j] != 0}
ALL = {(i, j) for i in range(64) for j in range(64)}
BIG = {(i, j) for (i, j) in ALL if INV[i, j] > 0.01 * INV.max()}

ALT = ("Two spy plots of 64 by 64 matrices. The sparse approximate inverse has the five diagonals of A. The exact "
       "inverse is full, and most of its entries are above 1 percent of the largest.")


@figure("c3-pcd-spai", size=(WIDE, 2.0), aspect="equal", alt=ALT)
def spai_fig(c):
    spy(c, PAT_M, 64, x0=0, y0=0, size=1.0)
    c.label((0.5, 0), "SPAI", pos="below", size="footnotesize", math=False)
    spy(c, ALL, 64, x0=1.4, y0=0, size=1.0, color="muted", mark=BIG, mcolor="ink")
    c.label((1.9, 0), r"A^{-1}", pos="below", size="footnotesize")
