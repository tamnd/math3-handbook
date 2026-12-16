"""C1, Chapter 8, fig:itm-laplacian. The five-point stencil and the matrix of the model problem for m = 4.

Panel (a) draws the stencil: the weight 4 at the centre and -1 at the four neighbours, all over h^2. Panel (b)
draws the pattern of h^2 A for m = 4 (order 16) in the row by row numbering, with the diagonal in accent and the
-1 entries in ink, and lines between the 4 x 4 blocks. The program builds the matrix with the Python copy of the
Go product Apply (applied to the unit vectors) and checks that it is symmetric, has 4 on the diagonal, and has
the block form tridiag(-I, T, -I) with T = tridiag(-1, 4, -1)."""

import numpy as np

from _dls import grid
from _itm import apply, laplacian_matrix
from mhb.figlib import FULL, figure

M = 4
N = M * M
H2 = 1 / (M + 1) ** 2
A = np.array([apply(np.eye(N)[k], M) * H2 for k in range(N)]).T
assert np.allclose(A, A.T) and np.allclose(np.diag(A), 4) and np.allclose(A, laplacian_matrix(M))
T = 4 * np.eye(M) - np.eye(M, k=1) - np.eye(M, k=-1)
for I in range(M):
    for J in range(M):
        blk = A[I * M:(I + 1) * M, J * M:(J + 1) * M]
        want = T if I == J else (-np.eye(M) if abs(I - J) == 1 else np.zeros((M, M)))
        assert np.allclose(blk, want)
PAT = [[2 if i == j else (1 if A[i, j] != 0 else 0) for j in range(N)] for i in range(N)]

ALT = ("Two panels. Panel (a) shows five grid points in the shape of a plus sign: the centre point carries the "
       "weight 4 and each of its four neighbours, left, right, above and below, carries the weight -1. Panel (b) "
       "shows a 16 by 16 grid of squares split into 4 by 4 blocks: the diagonal blocks are tridiagonal with an "
       "accent diagonal, the blocks next to them have one diagonal of ink squares, and the other blocks are empty.")


@figure("c1-itm-laplacian", size=(FULL * 0.85, 2.3), panels=2, share=False, ratios=(1, 1.2), alt=ALT)
def laplacian(a, b):
    for x in range(-2, 3):
        a.segment((x, -2.2), (x, 2.2), color="light", width=0.4)
        a.segment((-2.2, x), (2.2, x), color="light", width=0.4)
    a.segment((-1, 0), (1, 0), color="ink", width=0.9)
    a.segment((0, -1), (0, 1), color="ink", width=0.9)
    a.point((0, 0), r=2.6, color="accent")
    a.label((0, 0), "4", pos="above right", gap=3, color="accent")
    for p, pos in (((1, 0), "above right"), ((-1, 0), "above left"), ((0, 1), "above right"), ((0, -1), "below right")):
        a.point(p, r=2.4, color="ink")
        a.label(p, "-1", pos=pos, gap=3)
    a.label((0, 0), "(i, j)", pos="below left", math=True, size="footnotesize", color="muted", gap=3)
    a.caption = "the stencil, times $1/h^{2}$"
    grid(b, PAT)
    for t in range(1, M):
        b.segment((t * M - 0.06, -0.1), (t * M - 0.06, N), color="muted", width=0.5)
        b.segment((-0.1, t * M - 0.06), (N, t * M - 0.06), color="muted", width=0.5)
    b.caption = "$h^{2} A$ for $m = 4$"
