"""A2, Chapter 9, fig:spec-schur. A complex matrix and its Schur form, as grids of the moduli of the entries.

A is a random 6 by 6 complex matrix (seed 2, independent complex normal entries). The Schur form T = Q^*AQ is upper
triangular with the eigenvalues on the diagonal. The method: the program finds the eigenvectors V of A, ordered by
decreasing modulus of the eigenvalue, factors V = QR (so Q is unitary and Q^*AQ = R Lambda R^{-1} is triangular), and
checks that T is upper triangular to within 1e-10, that its diagonal holds the eigenvalues, and that A and T have the
same Frobenius norm. The shade of a cell is the modulus of the entry, on one scale for both panels.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

rng = np.random.default_rng(2)
n = 6
A = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
lam, V = np.linalg.eig(A)
order = np.argsort(-abs(lam))
lam, V = lam[order], V[:, order]
Q, _ = np.linalg.qr(V)
T = Q.conj().T @ A @ Q
assert np.allclose(Q.conj().T @ Q, np.eye(n))
assert np.max(abs(np.tril(T, -1))) < 1e-10
assert np.allclose(np.diag(T), lam)
assert np.isclose(np.linalg.norm(A), np.linalg.norm(T))
top = max(abs(A).max(), abs(T).max())

ALT = ("Two 6 by 6 grids of shaded squares. Left: every square is shaded, some dark and some light. Right: the squares "
       "below the diagonal are white, and the diagonal squares are outlined in black.")


def grid(cv, M, diag):
    cv.view(-0.2, n + 0.2, -0.2, n + 0.2)
    for i in range(n):
        for j in range(n):
            x0, y0 = j, n - 1 - i
            v = abs(M[i, j])
            sq = [(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)]
            if v < 1e-9:
                cv.polygon(sq, color="light", width=style.GRID, fill="white")
            else:
                cv.polygon(sq, color="white", width=style.GRID, fill=tint("accent", 0.92 - 0.82 * v / top))
    if diag:
        for k in range(n):
            cv.polygon([(k, n - 1 - k), (k + 1, n - 1 - k), (k + 1, n - k), (k, n - k)], color="ink",
                       width=style.VECTOR)


@figure("a2-spec-schur", size=(FULL, 2.4), panels=2, alt=ALT)
def schur(a, b):
    grid(a, A, False)
    a.caption = "the matrix $A$"
    grid(b, T, True)
    b.caption = "its Schur form $T = Q^*AQ$"
