"""C3, helpers of the figure programs of Chapter 10. They follow the Go functions of examples/C3/krylov: the start
vector from the linear congruential generator, the 5-point matrix of the m by m grid as a product with a vector,
the Arnoldi process with modified Gram-Schmidt, and the Lanczos process with no reorthogonalization or with full
reorthogonalization (Gram-Schmidt twice against every earlier vector). There is also a helper for axes with a log
scale on y."""

import math

import numpy as np

from mhb.figlib.geom import fmt


def lcg(n, seed=1):
    """The start vector of examples/C3/krylov: s <- (1103515245 s + 12345) mod 2^31, entries s/2^31 - 0.5."""
    out, s = [], seed
    for _ in range(n):
        s = (1103515245 * s + 12345) % 2**31
        out.append(s / 2**31 - 0.5)
    return np.array(out)


def grid_op(m):
    """The product with the 5-point matrix of the m by m grid: 4 on the diagonal, -1 for each pair of
    neighbours, the points numbered row by row."""
    def mv(x):
        X = x.reshape(m, m)
        Y = 4 * X
        Y[1:, :] -= X[:-1, :]
        Y[:-1, :] -= X[1:, :]
        Y[:, 1:] -= X[:, :-1]
        Y[:, :-1] -= X[:, 1:]
        return Y.ravel()
    return mv


def grid_eigs(m):
    """The eigenvalues 4 - 2 cos(i pi h) - 2 cos(j pi h), h = 1/(m + 1), of the 5-point matrix, in increasing
    order."""
    c = 2 * np.cos(np.arange(1, m + 1) * np.pi / (m + 1))
    return np.sort((4 - c[:, None] - c[None, :]).ravel())


def diag_op(d):
    d = np.asarray(d, dtype=float)
    return lambda x: d * x


def lanczos(mv, v, k, full=False):
    """k steps of Lanczos from v: the diagonal alpha, the off-diagonal beta (beta[j] couples step j + 1 to the
    next vector) and the vectors as the columns of V, n by k + 1."""
    n = len(v)
    V = np.zeros((n, k + 1))
    V[:, 0] = v / np.linalg.norm(v)
    alpha, beta = [], []
    for j in range(k):
        w = mv(V[:, j])
        if j > 0:
            w = w - beta[j - 1] * V[:, j - 1]
        alpha.append(V[:, j] @ w)
        w = w - alpha[j] * V[:, j]
        if full:
            for _ in range(2):
                for i in range(j + 1):
                    w = w - (V[:, i] @ w) * V[:, i]
        beta.append(np.linalg.norm(w))
        V[:, j + 1] = w / beta[j]
    return np.array(alpha), np.array(beta), V


def tridiag(alpha, beta, k=None):
    """The k by k tridiagonal matrix T_k."""
    k = len(alpha) if k is None else k
    return np.diag(alpha[:k]) + np.diag(beta[:k - 1], 1) + np.diag(beta[:k - 1], -1)


def ritz(alpha, beta, k=None):
    """The eigenvalues of T_k in increasing order."""
    return np.linalg.eigvalsh(tridiag(alpha, beta, k))


def arnoldi(mv, v, k):
    """k steps of Arnoldi with modified Gram-Schmidt: V, n by k + 1, and the k + 1 by k Hessenberg matrix H."""
    n = len(v)
    V = np.zeros((n, k + 1), dtype=float)
    H = np.zeros((k + 1, k))
    V[:, 0] = v / np.linalg.norm(v)
    for j in range(k):
        w = mv(V[:, j])
        for i in range(j + 1):
            H[i, j] = V[:, i] @ w
            w = w - H[i, j] * V[:, i]
        H[j + 1, j] = np.linalg.norm(w)
        V[:, j + 1] = w / H[j + 1, j]
    return V, H


def cheb(k, x):
    """The Chebyshev polynomial T_k(x) for real x."""
    if abs(x) <= 1:
        return math.cos(k * math.acos(x))
    return math.copysign(1, x) ** k * math.cosh(k * math.acosh(abs(x)))


def pow10(k):
    if k == 0:
        return "1"
    if k == 1:
        return "10"
    return f"10^{{{k}}}"


def ylog_axes(c, x0, x1, y0, y1, xlabel, ylabel, xticks, yticks, over=0.3):
    """Axes over [x0, x1] x [y0, y1] with log10 of the values as the units of y; the y ticks are whole powers of
    ten with the labels 10^k."""
    c.axes(x0, x1, y0, y1, xlabel=xlabel, ylabel=ylabel, xticks=xticks, yticks=yticks,
           xticklabels=[fmt(x) for x in xticks], yticklabels=[pow10(int(y)) for y in yticks], origin=(x0, y0),
           zero="", grid=True, over=over)


def irlm(mv, v, nev, p, tol=1e-10, max_restarts=200):
    """The implicitly restarted Lanczos method of examples/C3/krylov for the nev largest eigenvalues, with
    m = nev + p, full reorthogonalization and the p smallest Ritz values as exact shifts. It returns the list of
    the Ritz values of T_m (increasing) before each restart and at the end, and the shifts of each restart."""
    m = nev + p
    V = [v / np.linalg.norm(v)]
    T = np.zeros((m, m))
    f = None

    def extend(start, V, T, f):
        for j in range(start, m):
            if j > 0:
                bj = np.linalg.norm(f)
                V = V[:j] + [f / bj]
                T[j, j - 1] = T[j - 1, j] = bj
            w = mv(V[j])
            for _ in range(2):
                for i in range(j + 1):
                    h = V[i] @ w
                    w = w - h * V[i]
                    if i == j:
                        T[j, j] += h
            f = w
        return V, T, f

    V, T, f = extend(0, V, T, f)
    history, shifts = [], []
    for _ in range(max_restarts + 1):
        d, e = np.diag(T).copy(), np.diag(T, -1).copy()
        Tt = np.diag(d) + np.diag(e, 1) + np.diag(e, -1)
        theta, S = np.linalg.eigh(Tt)
        history.append(theta)
        bm = np.linalg.norm(f)
        if all(bm * abs(S[m - 1, i]) <= tol * abs(theta[i]) for i in range(m - nev, m)):
            return history, shifts
        mu = theta[:p]
        shifts.append(mu)
        Q = np.eye(m)
        for s in mu:
            G = givens_q(T - s * np.eye(m))
            T = G.T @ T @ G
            Q = Q @ G
        W = np.array(V).T @ Q
        fn = T[nev, nev - 1] * W[:, nev] + Q[m - 1, nev - 1] * f
        V = [W[:, c] for c in range(nev)]
        f = fn
        T[nev:, :] = 0
        T[:, nev:] = 0
        V, T, f = extend(nev, V, T, f)
    raise RuntimeError("no convergence")


def givens_q(H):
    """The orthogonal factor G of the upper Hessenberg H = G R, by Givens rotations, as in the Go program."""
    m = len(H)
    R = H.copy()
    G = np.eye(m)
    for i in range(m - 1):
        r = math.hypot(R[i, i], R[i + 1, i])
        c, s = (1.0, 0.0) if r == 0 else (R[i, i] / r, R[i + 1, i] / r)
        R[[i, i + 1], :] = np.array([[c, s], [-s, c]]) @ R[[i, i + 1], :]
        G[:, [i, i + 1]] = G[:, [i, i + 1]] @ np.array([[c, -s], [s, c]])
    return G
