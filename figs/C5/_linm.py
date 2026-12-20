"""C5, helpers of the figure programs of Chapter 2. They read the 392 cars of Auto MPG that have a horsepower, as
examples/C5/linmodel does, and compute what that Go package computes: least squares fits, condition numbers (the
raw powers of horsepower through an exact Gram matrix), cubic B-splines by the recursion of Cox and de Boor, the
simulated data of the robust section from the same generator, the Huber fit by iteratively reweighted least
squares, and regression quantiles. A quantile line passes through two cars, so the program finds it by trying every
line through two cars of different weight."""

import csv
import os
from decimal import Decimal, getcontext
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "examples", "C5", "data")
REGIONS = {1: "USA", 2: "Europe", 3: "Japan"}


def cars():
    """The mpg, the weight in pounds, the horsepower, the origin code and the name of the 392 complete cars."""
    with open(os.path.join(DATA, "auto-mpg.csv"), newline="") as f:
        rows = list(csv.reader(f))[1:]
    assert len(rows) == 398
    rows = [r for r in rows if r[3] != "NA"]
    assert len(rows) == 392
    mpg = np.array([float(r[0]) for r in rows])
    hp = np.array([float(r[3]) for r in rows])
    w = np.array([float(r[4]) for r in rows])
    org = np.array([int(r[7]) for r in rows])
    return mpg, w, hp, org, [r[8] for r in rows]


def design(*cols):
    """The design with a column of ones and the given columns."""
    return np.column_stack([np.ones(len(cols[0]))] + list(cols))


def fit(X, y):
    """The least squares coefficients, by QR, and the residuals."""
    Q, R = np.linalg.qr(X)
    b = np.linalg.solve(R, Q.T @ y)
    return b, y - X @ b


def r2(res, y):
    return 1 - res @ res / ((y - y.mean()) @ (y - y.mean()))


def to_unit(x, lo=None, hi=None):
    """x mapped affinely onto [-1, 1]; by default the least value goes to -1 and the largest to 1."""
    lo = x.min() if lo is None else lo
    hi = x.max() if hi is None else hi
    return (2 * x - lo - hi) / (hi - lo)


def powers(x, d):
    return np.column_stack([x ** j for j in range(d + 1)])


def cond_powers_exact(x, d, prec=120):
    """The condition number of the design 1, x, ..., x^d for integer x: the Gram matrix G and its inverse are exact
    fractions, and kappa squared is the product of their largest eigenvalues by the power method in Decimal."""
    xs = [int(v) for v in x]
    m = d + 1
    S = [sum(v ** e for v in xs) for e in range(2 * d + 1)]
    G = [[Fraction(S[j + k]) for k in range(m)] for j in range(m)]
    A = [row[:] + [Fraction(int(i == j)) for j in range(m)] for i, row in enumerate(G)]
    for c in range(m):
        p = next(i for i in range(c, m) if A[i][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [v / piv for v in A[c]]
        for i in range(m):
            if i != c and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    Ginv = [row[m:] for row in A]
    getcontext().prec = prec

    def top(M):
        D = [[Decimal(v.numerator) / Decimal(v.denominator) for v in row] for row in M]
        v = [Decimal(1)] * m
        lam = Decimal(0)
        for _ in range(3000):
            w = [sum(a * b for a, b in zip(row, v)) for row in D]
            nrm = max(abs(t) for t in w)
            v = [t / nrm for t in w]
            if abs(nrm - lam) <= Decimal(10) ** -40 * nrm:
                return nrm
            lam = nrm
        return lam

    return float((top(G) * top(Ginv)).sqrt())


def knots(a, b, interior, k=3):
    return [a] * (k + 1) + list(interior) + [b] * (k + 1)


def bsplines(t, k, x):
    """The values at the points x of the len(t) - k - 1 B-splines of degree k on the knots t (Cox and de Boor). The
    right end of the last nonempty interval is included."""
    x = np.atleast_1d(np.asarray(x, float))
    nb = len(t) - 1
    last = len(t) - 1
    while t[last - 1] == t[last]:
        last -= 1
    B = np.zeros((len(x), nb))
    for j in range(nb):
        B[:, j] = ((t[j] <= x) & (x < t[j + 1])) | ((x == t[-1]) & (j == last - 1))
    for d in range(1, k + 1):
        for j in range(nb - d):
            v = np.zeros(len(x))
            if t[j + d] > t[j]:
                v += (x - t[j]) / (t[j + d] - t[j]) * B[:, j]
            if t[j + d + 1] > t[j + 1]:
                v += (t[j + d + 1] - x) / (t[j + d + 1] - t[j + 1]) * B[:, j + 1]
            B[:, j] = v
    return B[:, :len(t) - k - 1]


def quantile(x, tau):
    """The sample quantile x_(ceil(n tau)) of P2."""
    s = np.sort(x)
    return s[max(int(np.ceil(len(s) * tau - 1e-12)), 1) - 1]


def mad_scale(r):
    return 1.4826 * np.median(np.abs(r - np.median(r)))


def huber(r, c):
    a = np.abs(r)
    return np.where(a <= c, r * r / 2, c * a - c * c / 2)


def irls(X, y, c, tol=1e-12, maxit=100):
    """The Huber fit with cut-off c by iteratively reweighted least squares from the least squares fit, and the
    objective after each step."""
    b, _ = fit(X, y)
    obj = [huber(y - X @ b, c).sum()]
    for _ in range(maxit):
        r = np.abs(y - X @ b)
        w = np.where(r > c, c / np.maximum(r, 1e-300), 1.0)
        sw = np.sqrt(w)
        b, _ = fit(X * sw[:, None], y * sw)
        obj.append(huber(y - X @ b, c).sum())
        if obj[-2] - obj[-1] <= tol * obj[-1]:
            break
    return b, obj


def check(u, tau):
    return u * (tau - (u < 0))


def lcg(n, seed):
    """n numbers in (0, 1) from s <- (1103515245 s + 12345) mod 2^31, as (s + 1/2)/2^31, as in the Go package."""
    out, s = [], seed
    for _ in range(n):
        s = (1103515245 * s + 12345) % 2 ** 31
        out.append((s + 0.5) / 2 ** 31)
    return np.array(out)


def simulated():
    """The simulated data of the robust section: 35 points near the line y = 2 + 0.5 x and 5 outliers near y = 0
    at x = 7.5, ..., 9.5, from lcg(115, 2026) and the method of Box and Muller."""
    u = lcg(115, 2026)
    z = np.sqrt(-2 * np.log(u[0:80:2])) * np.cos(2 * np.pi * u[1:80:2])
    x = np.concatenate([10 * u[80:115], 7.5 + 0.5 * np.arange(5)])
    y = np.concatenate([2 + 0.5 * x[:35] + 0.5 * z[:35], 0.5 * z[35:40]])
    return x, y


def quantile_line(x, y, tau):
    """The regression quantile line y = a + b x: the best of the lines through two points of different x, which
    contains an optimal line (thm:linm-quantile-lp). It returns a, b, the value and the number of optimal pairs."""
    n = len(x)
    i, j = np.triu_indices(n, 1)
    keep = x[i] != x[j]
    i, j = i[keep], j[keep]
    b = (y[j] - y[i]) / (x[j] - x[i])
    a = y[i] - b * x[i]
    best = np.empty(len(a))
    for s in range(0, len(a), 4000):
        R = y[None, :] - a[s:s + 4000, None] - b[s:s + 4000, None] * x[None, :]
        best[s:s + 4000] = check(R, tau).sum(1)
    k = int(np.argmin(best))
    lines = {(round(a[m], 9), round(b[m], 9)) for m in np.flatnonzero(best <= best[k] + 1e-9)}
    return a[k], b[k], best[k], len(lines)
