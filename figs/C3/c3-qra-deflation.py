"""C3, Chapter 7, fig:qra-deflation. The upper Hessenberg form H of lcg_matrix(8, 5), with h_54 replaced by 1e-17.
The entry passes the deflation test |h_54| <= u (|h_44| + |h_55|), so the algorithm sets it to zero and works on
the two diagonal blocks of order 4. The program checks the test and that the eigenvalues of the two blocks are
those of H to within 1e-15."""

import numpy as np

from _qra import EPS, hessenberg, lcg_matrix
from _qrl import cells
from mhb.figlib import WIDE, figure

N, K = 8, 4
H, _ = hessenberg(lcg_matrix(N, 5))
H[K, K - 1] = 1e-17
assert abs(H[K, K - 1]) <= EPS / 2 * (abs(H[K - 1, K - 1]) + abs(H[K, K]))
assert min(abs(H[i + 1, i]) for i in range(N - 1) if i != K - 1) > 0.05
W = np.sort_complex(np.linalg.eigvals(H))
WB = np.sort_complex(np.concatenate([np.linalg.eigvals(H[:K, :K]), np.linalg.eigvals(H[K:, K:])]))
assert np.max(np.abs(W - WB)) < 1e-15


def shade(i, j):
    if (i, j) == (K, K - 1):
        return ("accent", 0.3)
    if i > j + 1:
        return None
    if (i < K) == (j < K):
        return ("accent", 0.6)
    return ("muted", 0.6)


ALT = ("An 8 by 8 grid of cells for an upper Hessenberg matrix. The subdiagonal cell in row 5 and column 4 is dark "
       "accent and marked 10 to the -17. The two diagonal blocks of order 4 above and below it are light accent, "
       "and the block to the upper right is grey.")


@figure("c3-qra-deflation", size=(WIDE, 1.9), alt=ALT)
def deflation(c):
    cells(c, N, N, shade)
    x, y = K - 1, N - 1 - K
    c.label((x + 0.46, y + 0.46), r"10^{-17}", pos="center", size="tiny", gap=0)
