"""C3, Chapter 8, fig:spm-opening. The spy plots of the 5-point matrix of the 10 by 10 grid and of its Cholesky
factor in the natural order.

The matrix has n = 100 and k^2 + 4k(k - 1) = 460 nonzeros, 280 of them in its lower triangle with the diagonal. The
program finds the pattern of L by elimination on the graph, checks it against the nonzeros of numpy's Cholesky
factor, and counts 1,009 = k^3 + k - 1 entries of L, of which 729 are fill-in."""

import numpy as np

from _spm import eliminate, five_point, grid_graph, lower, nnz_of_graph, spy
from mhb.figlib import WIDE, figure

K = 10
N = K * K
G = grid_graph(K)
A = five_point(K)
NNZ = nnz_of_graph(G)
assert NNZ == int(np.count_nonzero(A)) == K * K + 4 * K * (K - 1) == 460
FULLA = {(i, j) for i in range(N) for j in range(N) if A[i, j] != 0}
LOW = lower(G)
L = np.linalg.cholesky(A)
ENT = eliminate(G)
assert ENT == {(i, j) for i in range(N) for j in range(i + 1) if L[i, j] != 0}
FILL = ENT - LOW
assert len(LOW) == 280 and len(ENT) == K**3 + K - 1 == 1009 and len(FILL) == 729

ALT = (f"Two square spy plots of order 100. In (a) the 5-point matrix: the main diagonal, the two diagonals next "
       f"to it with a gap every 10 rows, and two diagonals at distance 10, {NNZ} nonzeros in all. In (b) the "
       f"lower triangle of the Cholesky factor: the whole band of width 10 below the diagonal is filled, "
       f"{len(ENT)} entries, of which {len(FILL)} accent entries are fill-in.")


@figure("c3-spm-opening", size=(WIDE, 2.1), panels=2, alt=ALT)
def opening(a, b):
    spy(a, FULLA, N, size=N)
    a.caption = f"$A$: {NNZ} nonzeros"
    spy(b, ENT, N, size=N, mark=FILL)
    b.caption = f"$L$: {len(ENT)} nonzeros, {len(FILL)} of them fill"
