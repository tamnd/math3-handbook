"""C5, helpers of the figure programs of Chapter 4. They read the red wines of examples/C5/data, as the Go package
examples/C5/shrink does, and compute what that package computes: the test set of 400 wines, the standardized
training problem, ridge regression by the SVD, the lasso by coordinate descent, the knots of the lasso path by least
angle regression with the lasso modification, and the simulated sparse problems of the last section.

The lasso minimizes ||y - X b||^2 / (2n) + lam ||b||_1, and ridge regression minimizes ||y - X b||^2 + lam ||b||^2.
Random numbers come from the generator SplitMix64 of examples/C5/cluster, through the class Rng of _jll.py, which
gives the same stream bit for bit."""

import math

import numpy as np

from _jll import Rng, read

N_WINES, N_TEST, SEED = 1599, 400, 4
P_SIM, SIGMA_SIM, TRIALS = 200, 0.5, 100
ROWS_SIM = list(range(20, 301, 20))


def soft(z, t):
    """Soft thresholding sign(z) max(|z| - t, 0), for numbers or arrays."""
    return np.sign(z) * np.maximum(np.abs(z) - t, 0.0)


def test_rows(n=N_WINES, m=N_TEST, seed=SEED):
    """The training and the test rows: one uniform number per row in the order of the file, and the m rows with the
    smallest numbers form the test set (shrink.TestRows)."""
    u = Rng(seed).floats(n)
    order = np.argsort(u, kind="stable")
    return np.sort(order[m:]), np.sort(order[:m])


class Wines:
    """The standardized training problem of the wines (shrink.LoadWines): Z has columns of mean 0 and squared length
    n, y is the quality minus its training mean ybar, and Zt, yt are the test wines."""

    def __init__(self, seed=SEED):
        head, rows = read("winequality-red.csv")
        self.names = [h.replace("_", " ") for h in head[:11]]
        X = np.array([[float(v) for v in r[:11]] for r in rows])
        q = np.array([float(r[11]) for r in rows])
        self.train, self.test = test_rows(seed=seed)
        Xtr = X[self.train]
        self.n = len(self.train)
        self.mean = Xtr.mean(0)
        self.scale = np.sqrt(((Xtr - self.mean) ** 2).mean(0))
        self.Z = (Xtr - self.mean) / self.scale
        self.ybar = q[self.train].mean()
        self.y = q[self.train] - self.ybar
        self.Zt = (X[self.test] - self.mean) / self.scale
        self.yt = q[self.test]
        self.G = self.Z.T @ self.Z / self.n
        self.g = self.Z.T @ self.y / self.n
        U, self.d, Vt = np.linalg.svd(self.Z, full_matrices=False)
        self.V = Vt.T
        self.uy = U.T @ self.y
        self.ls = np.linalg.solve(self.G, self.g)
        self.lam_max = np.abs(self.g).max()

    def test_error(self, b):
        """The mean squared error of ybar + z^T b over the test wines."""
        return float(np.mean((self.yt - self.ybar - self.Zt @ b) ** 2))

    def ridge(self, lam):
        """The ridge coefficients for the weight lam."""
        return self.V @ (self.d / (self.d ** 2 + lam) * self.uy)

    def df(self, lam):
        """The effective degrees of freedom sum_j d_j^2 / (d_j^2 + lam)."""
        return float(np.sum(self.d ** 2 / (self.d ** 2 + lam)))

    def objective(self, b, lam):
        r = self.y - self.Z @ b
        return r @ r / (2 * self.n) + lam * np.abs(b).sum()

    def cd(self, b, lam, tol=1e-12, sweeps=100000, trace=None):
        """Cyclic coordinate descent from b (shrink.Problem.CD); returns the solution and the number of sweeps."""
        return cd(self.Z, self.y, b, lam, tol, sweeps, trace)

    def path(self, grid, tol=1e-12):
        """The lasso at each weight of grid, with warm starts from 0."""
        b, out = np.zeros(11), []
        for lam in grid:
            b, _ = self.cd(b, lam, tol)
            out.append(b.copy())
        return np.array(out)


def grid(hi, ratio, m):
    """m weights from hi down to hi * ratio, equally spaced on the log scale (shrink.Grid)."""
    return hi * ratio ** (np.arange(m) / (m - 1))


def cd(X, y, b, lam, tol, sweeps, trace=None):
    """Cyclic coordinate descent for the lasso on the n by p matrix X."""
    n = len(y)
    b = np.array(b, dtype=float)
    sq = (X * X).sum(0) / n
    r = y - X @ b
    for s in range(1, sweeps + 1):
        move = 0.0
        for j in range(len(b)):
            old = b[j]
            z = X[:, j] @ r / n + sq[j] * old
            b[j] = soft(z, lam) / sq[j]
            if b[j] != old:
                r -= X[:, j] * (b[j] - old)
            move = max(move, abs(b[j] - old))
        if trace is not None:
            trace(b)
        if move <= tol:
            return b, s
    return b, sweeps


def lars(G, g):
    """The knots of the lasso path (shrink.Problem.Lars): a list of (lam, b, variable, enters), the variable being
    None at the last knot lam = 0."""
    p = len(g)
    b = np.zeros(p)
    first = int(np.argmax(np.abs(g)))
    lam, A = abs(g[first]), [first]
    knots = [(lam, b.copy(), first, True)]
    while True:
        c = g - G @ b
        d = np.linalg.solve(G[np.ix_(A, A)], np.sign(c[A]))
        a = G[:, A] @ d
        best, ev, enter = lam, None, False
        for j in range(p):
            if j not in A:
                for gam in ((lam - c[j]) / (1 - a[j]), (lam + c[j]) / (1 + a[j])):
                    if 1e-15 < gam < best:
                        best, ev, enter = gam, j, True
        for e, j in enumerate(A):
            if d[e] != 0 and 1e-15 < -b[j] / d[e] < best:
                best, ev, enter = -b[j] / d[e], j, False
        b[A] += best * d
        lam -= best
        if ev is None:
            knots.append((0.0, b.copy(), None, False))
            return knots
        if enter:
            A.append(ev)
        else:
            A.remove(ev)
            b[ev] = 0.0
        knots.append((lam, b.copy(), ev, enter))


def sparse(p, k):
    """The true vector (1, -1, 1, ...) on the first k coordinates (shrink.Sparse)."""
    b = np.zeros(p)
    b[:k] = [(-1) ** j for j in range(k)]
    return b


def sim_lam(n, p=P_SIM, sigma=SIGMA_SIM):
    """The weight 2 sigma sqrt(2 ln p / n) of the simulations."""
    return 2 * sigma * math.sqrt(2 * math.log(p) / n)


def simulate(n, trials=TRIALS, p=P_SIM):
    """The matrices X and the noise vectors e of the trials 0, ..., trials - 1 with n rows: trial t uses the seed
    1000 n + t, and draws X row by row and then e (shrink.Simulate, before the factor sigma)."""
    Xs, es = [], []
    for t in range(trials):
        r = Rng(1000 * n + t)
        Xs.append(r.normals(n * p).reshape(n, p))
        es.append(r.normals(n))
    return np.array(Xs), np.array(es)


def batch_cd(X, y, lam, tol=1e-10):
    """Coordinate descent from 0 on many problems at once; a problem stops after its first sweep with no move above
    tol, as in shrink.Problem.CD."""
    T, n, p = X.shape
    sq = np.einsum("tij,tij->tj", X, X) / n
    b = np.zeros((T, p))
    r = y.copy()
    live = np.ones(T, dtype=bool)
    while live.any():
        move = np.zeros(T)
        L = np.flatnonzero(live)
        for j in range(p):
            old = b[L, j].copy()
            z = np.einsum("ti,ti->t", X[L, :, j], r[L]) / n + sq[L, j] * old
            new = soft(z, lam) / sq[L, j]
            b[L, j] = new
            r[L] -= X[L, :, j] * (new - old)[:, None]
            move[L] = np.maximum(move[L], np.abs(new - old))
        live &= move > tol
    return b


def recovery(k, rows=ROWS_SIM, p=P_SIM, sigma=SIGMA_SIM):
    """For each n in rows: the share of the trials in which the nonzero coefficients of the lasso are exactly the
    first k, the share in which lam >= 2 ||X^T e||_inf / n, and the largest ratio of ||X (b - beta)||^2 / n to
    3 lam ||beta||_1 over the trials with that event."""
    beta = sparse(p, k)
    out = []
    for n in rows:
        X, e = simulate(n, p=p)
        e = sigma * e
        lam = sim_lam(n, p, sigma)
        b = batch_cd(X, np.einsum("tij,j->ti", X, beta) + e, lam)
        ok = np.all((b != 0) == (beta != 0), axis=1)
        event = 2 * np.abs(np.einsum("tij,ti->tj", X, e)).max(1) / n <= lam
        err = (np.einsum("tij,tj->ti", X, b - beta) ** 2).sum(1) / n
        ratio = (err / (3 * lam * k))[event]
        out.append((ok.mean(), event.mean(), ratio.max(initial=0.0)))
    return np.array(out)
