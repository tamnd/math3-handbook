"""C3, Chapter 13, fig:pcd-spai. The sparse approximate inverse M of the 5-point matrix A of the 8 by 8 grid on the
pattern of A, as in the Go test TestSPAI. (a) The norms ||A m_j - e_j||_2 of the columns of A M - I for M = SPAI and
for the Jacobi preconditioner M = I/4. (b) The 4096 entries of A^-1 sorted by size, over the largest, on a log scale.
The program checks ||A M - I||_F = 2.013 against 3.742, that M has the 288 nonzeros of A, that an interior column
of M has 17/61 on the diagonal and 3/61 at the four neighbours, that every entry of A^-1 is nonzero, and that 3756
of them exceed 1 percent of the largest."""

import math

import numpy as np

from _arn import ylog_axes
from _pcd import dense, grid, spai
from mhb.figlib import WIDE, figure

A = grid(8)
D = dense(A)
M = spai(A)
R = D @ M - np.eye(64)
COLS = np.linalg.norm(R, axis=0)
JCOLS = np.linalg.norm(np.eye(64) - D / 4, axis=0)
INV = np.sort(np.abs(np.linalg.inv(D)).ravel())[::-1]
INV = INV / INV[0]
assert [round(np.linalg.norm(R), 3), round(np.linalg.norm(np.eye(64) - D / 4), 3)] == [2.013, 3.742]
assert np.count_nonzero(M) == 288 == np.count_nonzero(D)
assert np.allclose(M[[19, 26, 27, 28, 35], 27], [3 / 61, 3 / 61, 17 / 61, 3 / 61, 3 / 61])
assert int(np.sum(INV > 1e-12)) == 4096 and int(np.sum(INV > 0.01)) == 3756
assert [round(COLS.min(), 3), round(COLS.max(), 3), round(JCOLS.min(), 3), round(JCOLS.max(), 3)] == [
    0.155, 0.286, 0.354, 0.5]

ALT = ("Two panels. (a) For each of the 64 columns, the residual norm of SPAI lies between 0.15 and 0.29 and that "
       "of Jacobi between 0.35 and 0.5. (b) The sorted entries of the inverse fall slowly from 1 to about 10^{-3}.")


@figure("c3-pcd-spai", size=(WIDE, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def spai_fig(a, b):
    a.axes(0, 65, 0, 0.55, xlabel="j", ylabel="", xticks=[1, 16, 32, 48, 64], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           grid=True, over=0.04)
    a.polyline([(j + 1, v) for j, v in enumerate(JCOLS)], color="muted", width=0.8)
    a.polyline([(j + 1, v) for j, v in enumerate(COLS)], color="accent", width=0.8)
    a.label((24, 0.5), "Jacobi", pos="above", size="footnotesize", color="muted", math=False)
    a.label((24, 0.285), "SPAI", pos="above", size="footnotesize", color="accent", math=False)
    a.caption = r"$\lVert A m_j - e_j \rVert_2$"
    ylog_axes(b, 0, 4.2, -3, 0.2, "", "", [0, 1, 2, 3, 4], [-3, -2, -1, 0], over=0.15)
    pts = [(k / 1000, math.log10(v)) for k, v in enumerate(INV) if k % 8 == 0 or k == len(INV) - 1]
    b.polyline(pts, color="accent", width=1.0)
    b.path([(0, -2), (4.2, -2)], color="muted", width=0.6, dash="dashed")
    b.caption = r"sorted $|(A^{-1})_{ij}|$, rank in thousands"
