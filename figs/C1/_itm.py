"""C1, helpers of the figure programs of Chapter 8. They follow the Go functions of examples/C1/iterative: the
five-point Laplacian on an m x m grid as a matrix-free product, the Jacobi, Gauss-Seidel and SOR sweeps in the
row by row order, steepest descent, conjugate gradients and preconditioned conjugate gradients with the incomplete
Cholesky factor IC(0). Vectors are numpy arrays of length m^2, with the unknown (i, j) at index i*m + j. Each solver
starts from x_0 = 0 and returns the list of relative residuals ||b - A x_k|| / ||b||, starting with 1."""

import math

import numpy as np


def apply(x, m):
    """y = Ax for the five-point Laplacian scaled by 1/h^2."""
    h = 1 / (m + 1)
    u = x.reshape(m, m)
    y = 4 * u
    y[1:, :] -= u[:-1, :]
    y[:-1, :] -= u[1:, :]
    y[:, 1:] -= u[:, :-1]
    y[:, :-1] -= u[:, 1:]
    return (y / (h * h)).reshape(-1)


def ones(m):
    return np.ones(m * m)


def relres(x, b, m):
    return float(np.linalg.norm(b - apply(x, m)) / np.linalg.norm(b))


def jacobi(b, m, steps, tol=0.0, x=None):
    """The Jacobi iteration; returns (x, residuals)."""
    h2 = 1 / (m + 1) ** 2
    x = np.zeros(m * m) if x is None else x.copy()
    res = [relres(x, b, m)] if np.linalg.norm(b) > 0 else []
    B = (h2 * b).reshape(m, m)
    for _ in range(steps):
        u = x.reshape(m, m)
        s = B.copy()
        s[1:, :] += u[:-1, :]
        s[:-1, :] += u[1:, :]
        s[:, 1:] += u[:, :-1]
        s[:, :-1] += u[:, 1:]
        x = (s / 4).reshape(-1)
        if res:
            res.append(relres(x, b, m))
            if res[-1] <= tol:
                break
    return x, res


def sor(b, m, omega, steps, tol=0.0):
    """SOR in the row by row order (omega = 1 is Gauss-Seidel). The points of one antidiagonal i + j = d do not
    depend on each other, so the sweep updates them together, in the order d = 0, 1, ...; each point sees the same
    new and old neighbours as in the Go loop and adds them in the same order (a missing neighbour adds 0.0, which
    changes nothing), so the results are those of the Go loop."""
    h2 = 1 / (m + 1) ** 2
    P = np.zeros((m + 2, m + 2))
    hb = h2 * b.reshape(m, m)
    diags = []
    for d in range(2 * m - 1):
        i = np.arange(max(0, d - m + 1), min(d, m - 1) + 1)
        diags.append((i + 1, d - i + 1, hb[i, d - i]))
    res = [1.0]
    for _ in range(steps):
        for I, J, s0 in diags:
            s = s0 + P[I - 1, J]
            s = s + P[I + 1, J]
            s = s + P[I, J - 1]
            s = s + P[I, J + 1]
            P[I, J] += omega * (s / 4 - P[I, J])
        res.append(relres(P[1:-1, 1:-1].reshape(-1).copy(), b, m))
        if res[-1] <= tol:
            break
    return P[1:-1, 1:-1].reshape(-1).copy(), res


def optimal_omega(m):
    return 2 / (1 + math.sin(math.pi / (m + 1)))


def steepest(A, b, steps, tol=0.0, x0=None):
    """Steepest descent with exact line search; returns the list of iterates and the residuals."""
    x = np.zeros(len(b)) if x0 is None else np.array(x0, dtype=float)
    r = b - A(x)
    nb = np.linalg.norm(b)
    xs, res = [x.copy()], [np.linalg.norm(r) / nb]
    for _ in range(steps):
        if res[-1] <= tol:
            break
        ar = A(r)
        alpha = (r @ r) / (r @ ar)
        x = x + alpha * r
        r = r - alpha * ar
        xs.append(x.copy())
        res.append(np.linalg.norm(r) / nb)
    return xs, res


def cg(A, b, steps, tol=0.0, x0=None, M=None):
    """Conjugate gradients, preconditioned if M (z = M^{-1} r) is given; returns the iterates and the residuals."""
    x = np.zeros(len(b)) if x0 is None else np.array(x0, dtype=float)
    r = b - A(x)
    z = r.copy() if M is None else M(r)
    p = z.copy()
    rz = r @ z
    nb = np.linalg.norm(b)
    xs, res = [x.copy()], [np.linalg.norm(r) / nb]
    for _ in range(steps):
        if res[-1] <= tol:
            break
        ap = A(p)
        alpha = rz / (p @ ap)
        x = x + alpha * p
        r = r - alpha * ap
        z = r.copy() if M is None else M(r)
        rzn = r @ z
        p = z + (rzn / rz) * p
        rz = rzn
        xs.append(x.copy())
        res.append(np.linalg.norm(r) / nb)
    return xs, res


def ic0(m):
    """The IC(0) preconditioner of the grid, as the Go method IC0: returns r -> (L L^T)^{-1} h^2 r."""
    n = m * m
    h2 = 1 / (m + 1) ** 2
    d = [0.0] * n
    for i in range(m):
        for j in range(m):
            k = i * m + j
            s = 4.0
            if j > 0:
                s -= 1 / d[k - 1] ** 2
            if i > 0:
                s -= 1 / d[k - m] ** 2
            d[k] = math.sqrt(s)

    def solve(r):
        z = [0.0] * n
        rl = r.tolist()
        for k in range(n):
            s = h2 * rl[k]
            if k % m > 0:
                s += z[k - 1] / d[k - 1]
            if k >= m:
                s += z[k - m] / d[k - m]
            z[k] = s / d[k]
        for k in range(n - 1, -1, -1):
            s = z[k]
            if k % m < m - 1:
                s += z[k + 1] / d[k]
            if k + m < n:
                s += z[k + m] / d[k]
            z[k] = s / d[k]
        return np.array(z)

    return solve


def laplacian_matrix(m):
    """The dense matrix h^2 A = 4I - (neighbours) of order m^2, for small m."""
    n = m * m
    A = np.zeros((n, n))
    for i in range(m):
        for j in range(m):
            k = i * m + j
            A[k, k] = 4
            for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                if 0 <= i + di < m and 0 <= j + dj < m:
                    A[k, (i + di) * m + j + dj] = -1
    return A


def sor_matrix(m, omega):
    """The SOR iteration matrix (D - omega L)^{-1} ((1 - omega) D + omega U) of the grid, for A = D - L - U."""
    A = laplacian_matrix(m)
    D = np.diag(np.diag(A))
    L = -np.tril(A, -1)
    U = -np.triu(A, 1)
    return np.linalg.solve(D - omega * L, (1 - omega) * D + omega * U)


def young_radius(mu, omega):
    """The spectral radius of SOR from Young's relation, for a Jacobi radius mu < 1 and 0 < omega < 2."""
    w0 = 2 / (1 + math.sqrt(1 - mu * mu))
    if omega >= w0:
        return omega - 1
    t = (omega * mu + math.sqrt(omega * omega * mu * mu - 4 * (omega - 1))) / 2
    return t * t
