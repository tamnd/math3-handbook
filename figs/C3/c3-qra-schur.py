"""C3, Chapter 7, fig:qra-schur. The real Schur form T of lcg_matrix(8, 3), computed by the Hessenberg reduction and
the Francis algorithm of _qra (as hqr.Francis). The program checks that T is quasi-triangular with 2 by 2 blocks in
rows 1-2, 4-5 and 6-7 (counted from 1), each with a pair of complex eigenvalues, that the 1 by 1 blocks are the real
eigenvalues 0.714 and -0.098, and that the eigenvalues of T are those of the matrix."""

import numpy as np

from _qra import francis, hessenberg, lcg_matrix, schur_eigs
from _qrl import cells
from mhb.figlib import WIDE, figure

N = 8
A = lcg_matrix(N, 3)
H, _ = hessenberg(A)
T, STEPS = francis(H)
BLOCKS = [i for i in range(1, N) if T[i, i - 1] != 0]
assert BLOCKS == [1, 4, 6]
assert all(np.linalg.eigvals(T[i - 1:i + 1, i - 1:i + 1]).imag.max() > 0.2 for i in BLOCKS)
assert round(T[2, 2], 3) == 0.714 and round(T[7, 7], 3) == -0.098
assert np.allclose(np.sort_complex(schur_eigs(T)), np.sort_complex(np.linalg.eigvals(A)))
IN = {(a, b) for i in BLOCKS for a in (i - 1, i) for b in (i - 1, i)}


def shade(i, j):
    if (i, j) in IN:
        return ("accent", 0.55)
    if i == j:
        return ("ink", 0.45)
    if i < j:
        return ("muted", 0.65)
    return None


ALT = ("An 8 by 8 grid of cells, white below the diagonal and grey above it. Three accent 2 by 2 blocks sit on "
       "the diagonal, in rows 1 and 2, 4 and 5, and 6 and 7, one for each complex pair. The diagonal cells 3 and "
       "8 are dark, the real eigenvalues 0.714 and -0.098.")


@figure("c3-qra-schur", size=(WIDE, 1.9), alt=ALT)
def schur(c):
    cells(c, N, N, shade)
