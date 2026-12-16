"""C1, helpers of the figure programs of Chapter 7. They follow the Go functions of examples/C1/linsys in plain
Python floats, in the same order of operations: LU with and without partial pivoting, the triangular solves, the
growth factor, the residual in about twice the working precision, Householder least squares and the normal
equations. There is also a small drawing of a matrix as a grid of squares."""

import math

import numpy as np


def factor(A, pivot=True):
    """The factors of PA = LU in one array (multipliers below the diagonal) and the row list P."""
    n = len(A)
    a = [list(map(float, r)) for r in A]
    p = list(range(n))
    for k in range(n):
        r = k
        if pivot:
            for i in range(k + 1, n):
                if abs(a[i][k]) > abs(a[r][k]):
                    r = i
        if a[r][k] == 0:
            raise ZeroDivisionError("zero pivot")
        a[k], a[r] = a[r], a[k]
        p[k], p[r] = p[r], p[k]
        for i in range(k + 1, n):
            l = a[i][k] / a[k][k]
            a[i][k] = l
            for j in range(k + 1, n):
                a[i][j] -= l * a[k][j]
    return a, p


def solve(f, b):
    a, p = f
    n = len(b)
    x = [float(b[p[i]]) for i in range(n)]
    for i in range(n):
        s = x[i]
        for j in range(i):
            s -= a[i][j] * x[j]
        x[i] = s
    for i in range(n - 1, -1, -1):
        s = x[i]
        for j in range(i + 1, n):
            s -= a[i][j] * x[j]
        x[i] = s / a[i][i]
    return x


def residual2(a, x, b):
    """b - a.x with the error-free product (fma) and two-sum, as Residual2 in Go."""
    s, c = float(b), 0.0
    for aj, xj in zip(a, x):
        p = -aj * xj
        e = math.fma(-aj, xj, -p)
        t = s + p
        z = t - s
        c += (s - (t - z)) + (p - z) + e
        s = t
    return s + c


def residual(a, x, b):
    s = float(b)
    for aj, xj in zip(a, x):
        s -= aj * xj
    return s


def growth_np(A):
    """The growth factor of partial pivoting, with numpy (the same operations as Growth in Go, row by row)."""
    a = np.array(A, dtype=float)
    n = a.shape[0]
    amax = np.abs(a).max()
    big = amax
    for k in range(n - 1):
        r = k + int(np.argmax(np.abs(a[k:, k])))
        a[[k, r]] = a[[r, k]]
        l = a[k + 1:, k] / a[k, k]
        a[k + 1:, k + 1:] -= np.outer(l, a[k, k + 1:])
        a[k + 1:, k] = 0
        big = max(big, np.abs(a[k + 1:, k + 1:]).max() if k + 1 < n else 0)
    return big / amax


def wilkinson(n):
    W = np.tril(-np.ones((n, n)), -1) + np.eye(n)
    W[:, -1] = 1
    return W


def least_squares(A, b):
    """Householder QR on [A b] and back substitution, as LeastSquares in Go."""
    m, n = len(A), len(A[0])
    a = [list(map(float, A[i])) + [float(b[i])] for i in range(m)]
    v = [0.0] * m
    for k in range(n):
        norm = 0.0
        for i in range(k, m):
            norm = math.hypot(norm, a[i][k])
        if a[k][k] > 0:
            norm = -norm
        vv = 0.0
        for i in range(k, m):
            v[i] = a[i][k]
            vv += v[i] * v[i]
        vv += -2 * v[k] * norm + norm * norm
        v[k] -= norm
        for j in range(k, n + 1):
            s = 0.0
            for i in range(k, m):
                s += v[i] * a[i][j]
            s *= 2 / vv
            for i in range(k, m):
                a[i][j] -= s * v[i]
    x = [a[i][n] for i in range(n)]
    for i in range(n - 1, -1, -1):
        s = x[i]
        for j in range(i + 1, n):
            s -= a[i][j] * x[j]
        x[i] = s / a[i][i]
    return x


def normal_equations(A, b):
    """A^T A x = A^T b by Cholesky, as NormalEquations in Go; None if Cholesky meets a pivot <= 0."""
    m, n = len(A), len(A[0])
    G = [[0.0] * n for _ in range(n)]
    c = [0.0] * n
    for i in range(n):
        for j in range(n):
            for k in range(m):
                G[i][j] += A[k][i] * A[k][j]
        for k in range(m):
            c[i] += A[k][i] * b[k]
    L = [[0.0] * n for _ in range(n)]
    for j in range(n):
        s = G[j][j]
        for k in range(j):
            s -= L[j][k] * L[j][k]
        if s <= 0:
            return None
        L[j][j] = math.sqrt(s)
        for i in range(j + 1, n):
            t = G[i][j]
            for k in range(j):
                t -= L[i][k] * L[j][k]
            L[i][j] = t / L[j][j]
    for i in range(n):
        s = c[i]
        for j in range(i):
            s -= L[i][j] * c[j]
        c[i] = s / L[i][i]
    for i in range(n - 1, -1, -1):
        s = c[i]
        for j in range(i + 1, n):
            s -= L[j][i] * c[j]
        c[i] = s / L[i][i]
    return c


def grid(c, M, x0=0.0, y0=0.0, s=1.0, gap=0.12, colors=None, title=None):
    """Draw the matrix pattern M (rows of 0, 1, 2) as squares of side s - gap, row 0 at the top: 0 is an empty
    square, 1 a filled ink square and 2 a filled accent square. colors may map the codes to other names."""
    col = {1: "ink", 2: "accent", 3: "muted"}
    if colors:
        col.update(colors)
    n = len(M)
    for i in range(n):
        for j in range(len(M[i])):
            x, y = x0 + j * s, y0 + (n - 1 - i) * s
            sq = [(x, y), (x + s - gap, y), (x + s - gap, y + s - gap), (x, y + s - gap)]
            v = M[i][j]
            if v == 0:
                c.polygon(sq, color="light", width=0.4)
            else:
                c.polygon(sq, fill=col[v], color=col[v], width=0.3)
    if title:
        c.label((x0 + n * s / 2, y0 - 0.3 * s), title, pos="below", math=False, size="footnotesize")
