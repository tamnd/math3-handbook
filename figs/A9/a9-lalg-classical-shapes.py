"""A9, Chapter 1, fig:lalg-classical-shapes. The block shapes of the orthogonal and symplectic algebras for n = 3.

A 6 x 6 matrix x = [[A, B], [C, D]] lies in the algebra of S = [[0, I], [I, 0]] when B and C are skew-symmetric and
D = -A^T, and in sp_6 when B and C are symmetric and D = -A^T. The free entries (shaded) are all of A and the entries
of B and C above the diagonal, with the diagonal too for sp_6; the white entries are fixed by others, and the forced
zeros are marked 0. The program solves x^T M + M x = 0 for both M and checks that the shaded cells are exactly a set of
free coordinates of the solution space: 15 = dim so_6 and 21 = dim sp_6.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

N = 3
I3, Z3 = np.eye(N), np.zeros((N, N))
S = np.block([[Z3, I3], [I3, Z3]])
J = np.block([[Z3, I3], [-I3, Z3]])


def kind(M, sp, i, j):
    """'free', 'fixed' or 'zero' for the entry (i, j) of the shape of the algebra of M."""
    bi, bj, a, b = i // N, j // N, i % N, j % N
    if (bi, bj) == (0, 0):
        return "free"
    if (bi, bj) == (1, 1):
        return "fixed"
    if a == b:
        return "free" if sp else "zero"
    return "free" if a < b else "fixed"


def solution_space(M):
    rows = []
    for p in range(36):
        x = np.zeros(36)
        x[p] = 1
        X = x.reshape(6, 6)
        rows.append((X.T @ M + M @ X).ravel())
    A = np.array(rows).T            # columns: images of the 36 matrix units
    _, s, vt = np.linalg.svd(A)
    rank = int(np.sum(s > 1e-9))
    return vt[rank:]                # a basis of the kernel, as rows


for M, sp, dim in ((S, False, 15), (J, True, 21)):
    K = solution_space(M)
    assert K.shape[0] == dim
    free = [6 * i + j for i in range(6) for j in range(6) if kind(M, sp, i, j) == "free"]
    zero = [6 * i + j for i in range(6) for j in range(6) if kind(M, sp, i, j) == "zero"]
    assert len(free) == dim
    assert np.linalg.matrix_rank(K[:, free]) == dim      # the free cells are coordinates on the algebra
    assert np.allclose(K[:, zero], 0)                      # the zeros are forced

ALT = ("Two 6 by 6 grids split into four 3 by 3 blocks. Left, the orthogonal algebra of S: the upper left block is "
       "shaded, the two corner blocks have shaded cells above their diagonal, zeros on it and white cells below it, "
       "and the lower right block is white. Right, sp_6: the same, but the corner blocks have their diagonal shaded "
       "too.")


def shape(c, M, sp, title):
    s = 0.32
    for i in range(6):
        for j in range(6):
            x, y = j * s, (5 - i) * s
            k = kind(M, sp, i, j)
            fill = tint("accent", 0.55) if k == "free" else "white"
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color="muted", width=0.4)
            if k == "zero":
                c.label((x + s / 2, y + s / 2), "0", pos="center", size="footnotesize")
    c.segment((3 * s, 0), (3 * s, 6 * s), color="ink", width=1.0)
    c.segment((0, 3 * s), (6 * s, 3 * s), color="ink", width=1.0)
    c.polygon([(0, 0), (6 * s, 0), (6 * s, 6 * s), (0, 6 * s)], color="ink", width=1.0)
    for bx, n in ((1.5, "A"), (4.5, "B")):
        c.label((bx * s, 6 * s), n, pos="above")
    for bx, n in ((1.5, "C"), (4.5, "-A^{\\mathsf T}")):
        c.label((bx * s, 0), n, pos="below")
    c.text((3 * s, -0.55), title, size="footnotesize")


@figure("a9-lalg-classical-shapes", size=(FULL, 2.4), panels=2, alt=ALT)
def classical_shapes(left, right):
    shape(left, S, False, "orthogonal, 15 free entries")
    shape(right, J, True, "symplectic, 21 free entries")
