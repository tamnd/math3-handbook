"""C3, Chapter 4, helpers for the figures of QR and least squares: matrices with a given condition number, the
three Gram-Schmidt forms, Householder QR with column pivoting, the Kahan matrix, and least squares by QR and by
the normal equations, and a helper that draws a matrix as a grid of cells. They are numpy copies of the programs of examples/C3/qr; the figures use them to repeat the
experiments of the tests with their own random matrices."""

import math

import numpy as np

U = 2.0 ** -53


def with_cond(m, n, kappa, rng):
    """A = Q1 diag(sigma) Q2^T with sigma from 1 down to 1/kappa evenly on a log scale, as WithCond. It also
    returns an orthonormal basis of the orthogonal complement of the range of A."""
    Q1, _ = np.linalg.qr(rng.standard_normal((m, m)))
    Q2, _ = np.linalg.qr(rng.standard_normal((n, n)))
    A = Q1[:, :n] @ np.diag(np.logspace(0, -math.log10(kappa), n)) @ Q2.T
    return A, Q1[:, n:]


def cgs(A, passes=1):
    """Classical Gram-Schmidt, run `passes` times on each column (alg:qrl-cgs and alg:qrl-cgs2)."""
    m, n = A.shape
    Q = np.zeros((m, n))
    for j in range(n):
        w = A[:, j].copy()
        for _ in range(passes):
            w = w - Q[:, :j] @ (Q[:, :j].T @ w)
        Q[:, j] = w / np.linalg.norm(w)
    return Q


def mgs(A):
    """Modified Gram-Schmidt (alg:qrl-mgs)."""
    m, n = A.shape
    Q = np.zeros((m, n))
    for j in range(n):
        w = A[:, j].copy()
        for i in range(j):
            w -= (Q[:, i] @ w) * Q[:, i]
        Q[:, j] = w / np.linalg.norm(w)
    return Q


def loss(Q):
    """The loss of orthogonality ||I - Q^T Q||_2."""
    return float(np.linalg.norm(np.eye(Q.shape[1]) - Q.T @ Q, 2))


def kahan(n, theta, pert):
    """The Kahan matrix K_n(theta) with the diagonal raised by pert 2^-52 (n - i), as Kahan."""
    s, c = math.sin(theta), math.cos(theta)
    K = np.zeros((n, n))
    d = 1.0
    for i in range(n):
        K[i, i] = d + pert * 2.0 ** -52 * (n - i)
        K[i, i + 1:] = -c * d
        d *= s
    return K


def column_pivoting(A):
    """Householder QR with column pivoting (alg:qrl-column-pivoting), with the norms computed afresh at each step.
    It returns R and the order of the columns."""
    A = np.array(A, dtype=float)
    m, n = A.shape
    p = list(range(n))
    for k in range(min(m, n)):
        j = k + int(np.argmax([np.linalg.norm(A[k:, i]) for i in range(k, n)]))
        A[:, [k, j]] = A[:, [j, k]]
        p[k], p[j] = p[j], p[k]
        x = A[k:, k]
        a = -math.copysign(np.linalg.norm(x), x[0])
        v = x.copy()
        v[0] -= a
        if v @ v > 0:
            A[k:, k:] -= np.outer(v, 2 * (v @ A[k:, k:]) / (v @ v))
    return np.triu(A[:n]), p


def ls_qr(A, b):
    """Least squares by Householder QR (numpy calls LAPACK)."""
    Q, R = np.linalg.qr(A)
    return np.linalg.solve(R, Q.T @ b)


def ls_normal(A, b):
    """Least squares by the normal equations with Cholesky; None when Cholesky fails."""
    try:
        L = np.linalg.cholesky(A.T @ A)
    except np.linalg.LinAlgError:
        return None
    return np.linalg.solve(L.T, np.linalg.solve(L, A.T @ b))


def cells(c, rows, cols, shade, x0=0.0, y0=0.0, s=1.0, gap=0.08, values=None, size="footnotesize"):
    """Draw a rows by cols matrix as cells, row 0 at the top. shade(i, j) gives a colour name and a tint k, or None
    for a white cell. values(i, j) gives the text of a cell, or None."""
    for i in range(rows):
        for j in range(cols):
            x, y = x0 + j * s, y0 + (rows - 1 - i) * s
            sq = [(x, y), (x + s - gap, y), (x + s - gap, y + s - gap), (x, y + s - gap)]
            sh = shade(i, j)
            if sh is None:
                c.path(sq, color="muted", width=0.4, closed=True)
            else:
                c.region(sq, color=sh[0], k=sh[1], edge="muted", width=0.4)
            if values is not None:
                t = values(i, j)
                if t is not None:
                    c.label((x + (s - gap) / 2, y + (s - gap) / 2), t, pos="center", size=size, gap=0)
