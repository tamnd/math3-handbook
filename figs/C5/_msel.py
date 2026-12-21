"""C5, helpers of the figure programs of Chapter 6. They compute what the Go package examples/C5/selection computes:
the split of the cars into 50 training cars and 342 test cars, the polynomial fits of mpg on horsepower, the exact
bias and variance of polynomial fits and of nearest neighbours on simulated data, the training error, test error and
Cp of ridge regression of the wines, AIC and BIC of the polynomial fits of all 392 cars, the folds of k-fold
cross-validation, the cross-validated lasso of the wines, the selection bias on simulated noise, and the bootstrap
estimates of prediction error.

Random numbers come from the generator SplitMix64 of examples/C5/cluster, through the class Rng of _jll.py, which
gives the same stream bit for bit. The wines, their split and their standardization come from _rgl.py, as in
Chapter 4."""

import math

import numpy as np

from _jll import Rng
from _linm import cars, powers, to_unit
from _rgl import Wines, cd, grid

N_TRAIN, SPLIT_SEED, DEGREES = 50, 7, list(range(1, 13))
K_FOLDS, FOLD_SEED = 10, 6
SIM_SEED, SIM_N, SIM_SIGMA, SIM_GRID = 2, 50, 0.5, np.linspace(-1, 1, 201)
SIM_DEGREES, SIM_KS = list(range(0, 13)), list(range(1, 51))
RIDGE_KS = list(range(-40, 121))
NOISE_N, NOISE_P, NOISE_SETS, NOISE_MS = 50, 1000, 50, [1, 2, 5, 10, 20, 50, 100]
BOOT_SEED, BOOT_B = 9, 200


def truth(x):
    """The true regression function of the simulated data, e^x cos 4x."""
    return np.exp(x) * np.cos(4 * x)


def split(n, m, seed):
    """One uniform number per row in file order; the m rows with the smallest numbers are the training rows."""
    u = Rng(seed).floats(n)
    order = np.argsort(u, kind="stable")
    return np.sort(order[:m]), np.sort(order[m:])


def folds(n, k, seed):
    """The fold of each row: one uniform number per row, and the row of rank r (from 0) goes to fold r mod k."""
    u = Rng(seed).floats(n)
    order = np.argsort(u, kind="stable")
    f = np.empty(n, dtype=int)
    f[order] = np.arange(n) % k
    return f


def lsq(X, y):
    """Least squares by the QR factorization."""
    Q, R = np.linalg.qr(X)
    return np.linalg.solve(R, Q.T @ y)


class Cars:
    """The 392 complete cars, horsepower mapped onto [-1, 1] as in Chapter 2, and the split of Section 6.1."""

    def __init__(self):
        mpg, _, hp, _, _ = cars()
        self.y, self.hp = mpg, hp
        self.t = to_unit(hp, 46, 230)
        self.n = len(mpg)
        self.train, self.test = split(self.n, N_TRAIN, SPLIT_SEED)

    def errors(self, d):
        """The training and test mean squared errors of the degree d fit on the training cars."""
        tr, te = self.train, self.test
        b = lsq(powers(self.t[tr], d), self.y[tr])
        etr = np.mean((self.y[tr] - powers(self.t[tr], d) @ b) ** 2)
        ete = np.mean((self.y[te] - powers(self.t[te], d) @ b) ** 2)
        return float(etr), float(ete), b

    def rss_all(self, d):
        """The residual sum of squares of the degree d fit on all 392 cars."""
        X = powers(self.t, d)
        r = self.y - X @ lsq(X, self.y)
        return float(r @ r)

    def criteria(self, d):
        """AIC and BIC of the Gaussian degree d fit on all cars, with p = d + 2 parameters (d + 1 coefficients and
        the variance): -2 log L + 2p and -2 log L + p log n, with the maximized log-likelihood."""
        n, rss = self.n, self.rss_all(d)
        m2 = n * math.log(2 * math.pi * rss / n) + n
        p = d + 2
        return m2 + 2 * p, m2 + p * math.log(n)

    def cv(self, d, k=K_FOLDS, seed=FOLD_SEED):
        """The k-fold cross-validated error of the degree d fit on the training cars, and the fold errors."""
        t, y = self.t[self.train], self.y[self.train]
        f = folds(len(y), k, seed)
        loss = np.empty(len(y))
        errs = []
        for j in range(k):
            out = f == j
            b = lsq(powers(t[~out], d), y[~out])
            loss[out] = (y[out] - powers(t[out], d) @ b) ** 2
            errs.append(loss[out].mean())
        return float(loss.mean()), np.array(errs)

    def loo_gcv(self, d):
        """The leave-one-out error by the shortcut and the generalized cross-validation error, training cars."""
        t, y = self.t[self.train], self.y[self.train]
        X = powers(t, d)
        Q, _ = np.linalg.qr(X)
        h = (Q * Q).sum(1)
        r = y - Q @ (Q.T @ y)
        n = len(y)
        return float(np.mean((r / (1 - h)) ** 2)), float(np.mean(r ** 2) / (1 - h.sum() / n) ** 2)


def simulated():
    """The 50 simulated points x uniform on [-1, 1] (seed SIM_SEED), and the truth on them and on the grid."""
    x = 2 * Rng(SIM_SEED).floats(SIM_N) - 1
    return x, truth(x), truth(SIM_GRID)


def poly_bias_var(d):
    """The squared bias and variance of the degree d fit, averaged over the grid, for responses truth + noise."""
    x, fx, fg = simulated()
    H = powers(SIM_GRID, d) @ np.linalg.pinv(powers(x, d))
    return float(np.mean((fg - H @ fx) ** 2)), float(SIM_SIGMA ** 2 * np.mean((H * H).sum(1)))


def knn_bias_var(k):
    """The squared bias and variance of k-NN regression, averaged over the grid; ties go to the lower index."""
    x, fx, fg = simulated()
    order = np.argsort(np.abs(SIM_GRID[:, None] - x[None, :]), axis=1, kind="stable")
    m = fx[order[:, :k]].mean(1)
    return float(np.mean((fg - m) ** 2)), SIM_SIGMA ** 2 / k


class RidgeWines:
    """Ridge regression of the wines of Chapter 4: training error, test error and Cp along the weights 10^(k/20)."""

    def __init__(self):
        self.w = Wines()
        Z = self.w.Z
        n, p = Z.shape
        r = self.w.y - Z @ self.w.ls
        self.sigma2 = float(r @ r / (n - p - 1))

    def at(self, lam):
        w = self.w
        b = w.ridge(lam)
        r = w.y - w.Z @ b
        train = float(r @ r / w.n)
        df = w.df(lam)
        cp = train + 2 * self.sigma2 * (df + 1) / w.n
        return dict(lam=lam, df=df, train=train, test=w.test_error(b), cp=cp)

    def table(self):
        return [self.at(10 ** (k / 20)) for k in RIDGE_KS]


def lasso_cv(k=K_FOLDS, seed=FOLD_SEED, tol=1e-12):
    """10-fold cross-validation of the lasso of the wines on the grid of Chapter 4. Each fold standardizes its own
    training rows. Returns the grid, the cross-validated errors, their standard errors and the fold errors."""
    w = Wines()
    lams = grid(w.lam_max, 1e-3, 100)
    X = w.Z * w.scale + w.mean
    q = w.y + w.ybar
    f = folds(w.n, k, seed)
    E = np.empty((k, len(lams)))
    for j in range(k):
        tr, va = f != j, f == j
        mu = X[tr].mean(0)
        sc = np.sqrt(((X[tr] - mu) ** 2).mean(0))
        Z = (X[tr] - mu) / sc
        yb = q[tr].mean()
        Zv = (X[va] - mu) / sc
        b = np.zeros(X.shape[1])
        for i, lam in enumerate(lams):
            b, _ = cd(Z, q[tr] - yb, b, lam, tol, 100000)
            E[j, i] = np.mean((q[va] - yb - Zv @ b) ** 2)
    sizes = np.bincount(f, minlength=k)
    cv = (sizes[:, None] * E).sum(0) / w.n
    se = E.std(0, ddof=1) / math.sqrt(k)
    return lams, cv, se, E


def noise_set(r):
    """Simulated noise data set r: labels from fair coins, 1000 standard normal features, and the 10 folds,
    all from the generator with seed r."""
    g = Rng(r)
    lab = (g.floats(NOISE_N) < 0.5).astype(int)
    X = g.normals(NOISE_N * NOISE_P).reshape(NOISE_N, NOISE_P)
    u = g.floats(NOISE_N)
    order = np.argsort(u, kind="stable")
    f = np.empty(NOISE_N, dtype=int)
    f[order] = np.arange(NOISE_N) % K_FOLDS
    return X, lab, f


def top(X, lab, m):
    """The m features with the largest difference of the class means, largest first."""
    s = np.abs(X[lab == 1].mean(0) - X[lab == 0].mean(0))
    return np.argsort(-s, kind="stable")[:m]


def centroid_errors(Xtr, ltr, Xva, lva):
    """The number of errors of the nearest centroid rule; a tie goes to class 0."""
    c0, c1 = Xtr[ltr == 0].mean(0), Xtr[ltr == 1].mean(0)
    d0 = ((Xva - c0) ** 2).sum(1)
    d1 = ((Xva - c1) ** 2).sum(1)
    return int(np.sum((d1 < d0).astype(int) != lva))


def noise_cv(r, m):
    """The cross-validated error rate with the m features chosen outside the folds and inside them."""
    X, lab, f = noise_set(r)
    keep = top(X, lab, m)
    wrong = right = 0
    for j in range(K_FOLDS):
        tr, va = f != j, f == j
        assert lab[tr].min() == 0 and lab[tr].max() == 1
        wrong += centroid_errors(X[tr][:, keep], lab[tr], X[va][:, keep], lab[va])
        inner = top(X[tr], lab[tr], m)
        right += centroid_errors(X[tr][:, inner], lab[tr], X[va][:, inner], lab[va])
    return wrong / NOISE_N, right / NOISE_N


def noise_table():
    """The mean over the data sets 1, ..., NOISE_SETS of both error rates, for each m."""
    out = []
    for m in NOISE_MS:
        e = np.array([noise_cv(r, m) for r in range(1, NOISE_SETS + 1)])
        out.append((m, float(e[:, 0].mean()), float(e[:, 1].mean())))
    return out


def distinct(n):
    """The probability 1 - (1 - 1/n)^n that a given row appears in a bootstrap sample of size n."""
    return 1 - (1 - 1 / n) ** n


def boot_wines(B=BOOT_B, seed=BOOT_SEED):
    """Least squares on the 1199 training wines: the training error, the bootstrap estimate, the leave-one-out
    bootstrap estimate and the .632 estimate, with B samples drawn by Intn from the generator with the seed."""
    w = Wines()
    n = w.n
    X = np.column_stack([np.ones(n), w.Z])
    y = w.y
    b = lsq(X, y)
    err = float(np.mean((y - X @ b) ** 2))
    g = Rng(seed)
    tot = np.zeros(n)
    cnt = np.zeros(n)
    boot = 0.0
    for _ in range(B):
        idx = (g.floats(n) * n).astype(int)
        bb = lsq(X[idx], y[idx])
        loss = (y - X @ bb) ** 2
        boot += loss.mean()
        out = np.ones(n, dtype=bool)
        out[idx] = False
        tot[out] += loss[out]
        cnt[out] += 1
    assert cnt.min() > 0
    e1 = float(np.mean(tot / cnt))
    return dict(err=err, boot=boot / B, loo=e1, e632=0.368 * err + 0.632 * e1)


def pieces(xs, ys, lo, hi):
    """The parts of the polyline through (xs, ys) inside lo <= y <= hi, cut where it crosses lo or hi."""
    out, cur = [], []
    pts = list(zip(map(float, xs), map(float, ys)))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if not (lo <= y0 <= hi):
            cur = []
        if lo <= y0 <= hi and not cur:
            cur = [(x0, y0)]
        if lo <= y1 <= hi:
            if not cur:
                b = lo if y0 < lo else hi
                cur = [(x0 + (x1 - x0) * (b - y0) / (y1 - y0), b)]
            cur.append((x1, y1))
        elif cur:
            b = lo if y1 < lo else hi
            cur.append((x0 + (x1 - x0) * (b - y0) / (y1 - y0), b))
            out.append(cur)
            cur = []
    if len(cur) > 1:
        out.append(cur)
    return [p for p in out if len(p) > 1]
