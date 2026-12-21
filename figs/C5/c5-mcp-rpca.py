"""C5, Chapter 12, fig:mcp-rpca. Simulated robust principal components: L_0 = A B^T of rank 2, 30 by 30 (seed 21),
plus S_0 with about a tenth of its entries equal to 10 or -10 (seed 22), and the parts L and S that principal
component pursuit with lam = 1/sqrt(30) recovers from L_0 + S_0. Blue is positive and orange negative, on the scale
of the largest entry of L_0 + S_0. The program checks the 86 corrupted entries, the 41 steps, the relative errors
below 10^-6 of both parts, the rank 2 of L and the support of S."""

import numpy as np

from _mcp import cells, low_rank, rel, rpca, signed, signed_colour, sparse_noise
from mhb.figlib import FULL, figure

N = 30
L0 = low_rank(21, N, N, 2)
S0 = sparse_noise(22, N, N, 0.1, 10.0)
X = L0 + S0
L, S, IT = rpca(X)
ALL = np.ones((N, N), bool)
assert int((S0 != 0).sum()) == 86 and IT == 41
assert rel(L, L0, ALL) < 1e-6 and rel(S, S0, ALL) < 1e-6
assert np.linalg.matrix_rank(L, 1e-6) == 2 and np.array_equal(np.abs(S) > 1e-6, S0 != 0)
TOP = float(np.abs(X).max())

ALT = ("Three grids of 30 by 30 coloured cells. The first, the observed matrix, shows a pattern of stripes of blue "
       "and orange with scattered cells of strong colour. The second, the low rank part, has only the stripes. "
       "The third, the sparse part, is blank except for the scattered cells.")


@figure("c5-mcp-rpca", size=(FULL, 2.0), panels=3, alt=ALT)
def robust(a, b, c):
    for cv, V, name in ((a, X, "$L_0 + S_0$"), (b, L, "$L$"), (c, S, "$S$")):
        cells(cv, signed(V, TOP), signed_colour(), 0, 0, 1)
        cv.caption = name
