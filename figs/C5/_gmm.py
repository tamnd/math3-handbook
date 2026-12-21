"""C5, helpers of the figure programs of Chapter 8. They compute what the Go package examples/C5/mixture computes:
EM for a mixture of normal distributions with a floor on the eigenvalues of each covariance, the starts of the
text, the best of several runs, BIC, EM with the spherical covariance sigma^2 I, and EM for a bivariate normal with
missing values. The loops add the points one by one in the order of the data, as the Go loops do, so that the
numbers agree with the Go tests to the digits the text quotes.

The random starts use the generator SplitMix64 and the k-means++ seeding of _kmc, which match cluster.Rng and
cluster.SeedPlusPlus in Go."""

import math

import numpy as np

from _dmx import auto, geyser
from _kmc import Rng, read, seed_plusplus, sqdist

FLOOR = 1e-6       # the floor on the eigenvalues of each covariance
TOL = 1e-10        # EM stops when a step gains less than this
ITERS = 1000


def waits():
    """The 299 waits of Old Faithful in minutes, as a 299 by 1 matrix."""
    _, rows = read("geyser.csv")
    W = np.array([[float(r[0])] for r in rows])
    assert W.shape == (299, 1)
    return W


def cars():
    """The weight in pounds and the horsepower (NaN for the 6 missing) of the 398 cars of Auto MPG."""
    hp, w, _ = auto()
    return w, hp


def seq(v, axis=0):
    """The sum of v along the axis, added in order as a Go loop adds."""
    v = np.asarray(v, dtype=float)
    return np.cumsum(v, axis=axis).take(-1, axis=axis)


class Model:
    """A mixture of k normal distributions in p dimensions: the weights w, the means mu (k by p) and the
    covariances S (k by p by p)."""

    def __init__(self, w, mu, S):
        self.w = np.array(w, dtype=float)
        self.mu = np.array(mu, dtype=float)
        self.S = np.array(S, dtype=float)

    def k(self):
        return len(self.w)


def cholesky(S):
    """The Cholesky factor L of S, by the loops of describe.Cholesky."""
    p = len(S)
    L = np.zeros((p, p))
    for j in range(p):
        d = S[j, j]
        for k in range(j):
            d -= L[j, k] * L[j, k]
        assert d > 0, "the covariance is not positive definite"
        L[j, j] = math.sqrt(d)
        for i in range(j + 1, p):
            v = S[i, j]
            for k in range(j):
                v -= L[i, k] * L[j, k]
            L[i, j] = v / L[j, j]
    return L


def log_normal(X, mu, L):
    """The log of the density of N_p(mu, L L^T) at each row of X."""
    n, p = X.shape
    z = np.zeros((n, p))
    q, logdet = np.zeros(n), 0.0
    for i in range(p):
        v = X[:, i] - mu[i]
        for k in range(i):
            v = v - L[i, k] * z[:, k]
        z[:, i] = v / L[i, i]
        q = q + z[:, i] * z[:, i]
        logdet += math.log(L[i, i])
    return -0.5 * p * math.log(2 * math.pi) - logdet - 0.5 * q


def logsumexp_rows(A):
    top = A.max(1)
    s = np.zeros(len(A))
    for j in range(A.shape[1]):
        s = s + np.exp(A[:, j] - top)
    return top + np.log(s)


def estep(X, m):
    """The responsibilities (n by k) and the log-likelihood of the model m."""
    A = np.empty((len(X), m.k()))
    for j in range(m.k()):
        A[:, j] = math.log(m.w[j]) + log_normal(X, m.mu[j], cholesky(m.S[j]))
    s = logsumexp_rows(A)
    return np.exp(A - s[:, None]), float(seq(s))


def loglik(X, m):
    return estep(X, m)[1]


def floor_eig(S, floor):
    """S with each eigenvalue below floor raised to floor."""
    ev, V = np.linalg.eigh(S)
    if ev.min() >= floor:
        return S
    return (V * np.maximum(ev, floor)) @ V.T


def mstep(X, gamma, floor=FLOOR):
    """The weights N_j/n, the weighted means and the weighted covariances with the divisor N_j."""
    n, p = X.shape
    k = gamma.shape[1]
    w, mu, S = np.zeros(k), np.zeros((k, p)), np.zeros((k, p, p))
    for j in range(k):
        g = gamma[:, j]
        nj = float(seq(g))
        mu[j] = seq(g[:, None] * X) / nj
        D = X - mu[j]
        for a in range(p):
            for b in range(p):
                S[j, a, b] = seq((g * D[:, a]) * D[:, b]) / nj
        w[j] = nj / n
        if floor > 0:
            S[j] = floor_eig(S[j], floor)
    return Model(w, mu, S)


def em(X, m0, iters=ITERS, floor=FLOOR, tol=TOL):
    """At most iters steps of EM from m0: the model, the log-likelihood before each step and after the last one,
    and the number of steps. EM stops when a step gains less than tol."""
    m = m0
    gamma, ll = estep(X, m)
    trace = [ll]
    for t in range(1, iters + 1):
        m = mstep(X, gamma, floor)
        gamma, ll = estep(X, m)
        trace.append(ll)
        if ll - trace[t - 1] < tol:
            return m, trace, t
    return m, trace, iters


def ml_cov(X):
    """The covariance of the rows of X with the divisor n."""
    n, p = X.shape
    C = X - seq(X) / n
    S = np.zeros((p, p))
    for a in range(p):
        for b in range(a + 1):
            S[a, b] = S[b, a] = seq(C[:, a] * C[:, b]) / (n - 1) * ((n - 1) / n)
    return S


def start(rng, X, k):
    """The start of the text: k-means++ seeds as means, the covariance of all points (divisor n) for each
    component, and equal weights."""
    S = ml_cov(X)
    return Model([1 / k] * k, seed_plusplus(rng, X, k), [S] * k)


def held(m, n, floor=FLOOR):
    """Whether a fit to n points is held by the floor, as Held in Go: an eigenvalue of a covariance at the floor, up to
    rounding, or a weight below (p + 1) / n."""
    p = len(m.mu[0])
    return any(w < (p + 1) / n or np.linalg.eigvalsh(np.asarray(S, float))[0] < floor * (1 + 1e-9) for w, S in zip(m.w, m.S))


def fit(rng, X, k, runs=20, iters=ITERS, floor=FLOOR, tol=TOL):
    """The best of runs runs of EM from start that are not held by the floor, its log-likelihood, and the final
    log-likelihood of each run, held or not."""
    best, bl, finals = None, -math.inf, []
    for _ in range(runs):
        m, trace, _ = em(X, start(rng, X, k), iters, floor, tol)
        finals.append(trace[-1])
        if not held(m, len(X), floor) and trace[-1] > bl:
            best, bl = m, trace[-1]
    return best, bl, finals


def params(k, p):
    """The number of free parameters of a mixture of k normal distributions in p dimensions."""
    return k - 1 + k * p + k * p * (p + 1) // 2


def bic(ll, d, n):
    return -2 * ll + d * math.log(n)


def bic_models(X, kmax, runs=20):
    """The best model, its log-likelihood and its BIC for k = 1 to kmax, with one generator NewRng(1) for all k,
    as ChooseBIC does."""
    rng = Rng(1)
    ms, ll, b = [], [], []
    for k in range(1, kmax + 1):
        m, l, _ = fit(rng, X, k, runs)
        ms.append(m)
        ll.append(l)
        b.append(bic(l, params(k, X.shape[1]), len(X)))
    return ms, ll, b


def labels(gamma):
    """The component of largest responsibility, the smallest index on a tie."""
    return gamma.argmax(1)


def uncertain(gamma):
    """The number of points whose largest responsibility is below 0.9."""
    return int((gamma.max(1) < 0.9).sum())


def spherical(X, M0, sigma, iters=ITERS):
    """EM with equal weights and the covariance sigma^2 I, which updates the means only. It stops when the labels
    of largest responsibility do not change. Returns the responsibilities, the means and the number of steps."""

    def resp(M):
        A = -sqdist(X, M) / (2 * sigma * sigma)
        s = logsumexp_rows(A)
        return np.exp(A - s[:, None])

    M = np.array(M0, dtype=float)
    g = resp(M)
    for t in range(1, iters + 1):
        nxt = np.array([seq(g[:, j:j + 1] * X) / float(seq(g[:, j])) for j in range(len(M))])
        old = labels(g)
        M, g = nxt, resp(nxt)
        if (labels(g) == old).all():
            return g, M, t
    return g, M, iters


def sim1(seed, gap, n):
    """n simulated points from N(0, 1) followed by n from N(gap, 1), as a 2n by 1 matrix."""
    rng = Rng(seed)
    return np.array([[(0.0 if i < n else gap) + rng.normal()] for i in range(2 * n)])


def start1(X):
    """Equal weights, the means xbar - s and xbar + s and the variances s^2, with s the sample standard deviation."""
    x = X[:, 0]
    n = len(x)
    m = float(seq(x)) / n
    s = math.sqrt(float(seq((x - m) * (x - m))) / (n - 1))
    return Model([0.5, 0.5], [[m - s], [m + s]], [[[s * s]], [[s * s]]])


# ------------------------------------------------------------------------------------------------ missing values


class Normal2:
    """A bivariate normal distribution of a pair (x, y)."""

    def __init__(self, mx, my, sxx, sxy, syy):
        self.mx, self.my, self.sxx, self.sxy, self.syy = mx, my, sxx, sxy, syy

    def beta(self):
        return self.sxy / self.sxx

    def tau2(self):
        return self.syy - self.sxy * self.sxy / self.sxx

    def cond(self, x):
        return self.my + self.beta() * (x - self.mx)


def loglik_missing(x, y, d):
    """The density of each x_i, times the conditional density of y_i given x_i when y_i is observed, in logs."""
    ll, t2 = 0.0, d.tau2()
    for xi, yi in zip(x, y):
        u = xi - d.mx
        ll += -0.5 * math.log(2 * math.pi * d.sxx) - u * u / (2 * d.sxx)
        if not math.isnan(yi):
            v = yi - d.cond(xi)
            ll += -0.5 * math.log(2 * math.pi * t2) - v * v / (2 * t2)
    return ll


def step_missing(x, y, d):
    """One step of EM: the next fit and the filled values E(y_i | x_i)."""
    n = len(x)
    fill = []
    sx = sy = sxx = sxy = syy = 0.0
    for xi, yi in zip(x, y):
        extra = 0.0
        if math.isnan(yi):
            yi, extra = d.cond(xi), d.tau2()
        fill.append(yi)
        sx += xi
        sy += yi
        sxx += xi * xi
        sxy += xi * yi
        syy += yi * yi + extra
    mx, my = sx / n, sy / n
    return Normal2(mx, my, sxx / n - mx * mx, sxy / n - mx * my, syy / n - my * my), np.array(fill)


def start_missing(x, y):
    """The mean and covariance, with the divisor n, of the data with each missing y replaced by the mean of the
    observed ones."""
    mean = float(seq(y[~np.isnan(y)])) / int((~np.isnan(y)).sum())
    z = np.where(np.isnan(y), mean, y)
    d, _ = step_missing(x, z, Normal2(mean, mean, 1, 0, 1))
    return d


def em_missing(x, y, d, iters=100, tol=1e-12):
    """EM from d: the fit, the filled values of the last E step, the log-likelihoods and the number of steps."""
    trace, fill = [loglik_missing(x, y, d)], None
    for t in range(1, iters + 1):
        d, fill = step_missing(x, y, d)
        trace.append(loglik_missing(x, y, d))
        if trace[t] - trace[t - 1] < tol:
            return d, fill, trace, t
    return d, fill, trace, iters


def complete_case(x, y):
    """The least squares line y = a + b x of the pairs with y observed, its residual sum of squares, and their
    number."""
    keep = ~np.isnan(y)
    xs, ys = x[keep], y[keep]
    m = len(xs)
    mx, my = float(seq(xs)) / m, float(seq(ys)) / m
    b = float(seq((xs - mx) * (ys - my))) / float(seq((xs - mx) * (xs - mx)))
    a = my - b * mx
    return a, b, float(seq((ys - a - b * xs) ** 2)), m


# ------------------------------------------------------------------------------------------------ drawing


def ellipse(mu, S, r=2.0, n=97):
    """The points at Mahalanobis distance r from mu for the covariance S, as a closed list."""
    L = cholesky(S)
    t = np.linspace(0, 2 * math.pi, n)
    return [tuple(mu + r * L @ np.array([math.cos(u), math.sin(u)])) for u in t]


def mix(g):
    """The colour g series1 + (1 - g) series2, as an xcolor mix of the two palette colours."""
    return f"series1!{round(100 * g)}!series2"
