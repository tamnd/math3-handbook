"""C5, helpers of the figure programs of Chapter 10. They read the bitmaps of the digits and the red wines of
examples/C5/data, as the Go package examples/C5/sketch does, and compute what that package computes: Gaussian and
sign projections, the ratios of projected to true squared distances, the tail of the chi-squared mean, sketched least
squares, the recall of the nearest neighbours and the randomized range finder.

Random matrices come from the generator SplitMix64 of Steele, Lea and Flood, which the Go package examples/C5/cluster
implements. The class Rng here gives the same stream bit for bit, in whole arrays: the state after t steps is the seed
plus t times the constant of the generator. A normal number comes from Marsaglia's polar method, which keeps the first
of its two numbers, so the programs in both languages draw the same matrices."""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "examples", "C5", "data")
STEP = 0x9E3779B97F4A7C15
GOLDEN = np.uint64(STEP)
MASK = (1 << 64) - 1
N_DIGITS = 1797


def read(name):
    """The header and the rows of a data file."""
    with open(os.path.join(DATA, name), newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def bitmaps():
    """The 1797 by 1024 matrix of the bitmaps of 32 by 32 pixels, each row from the top row of the bitmap down and
    each row of the bitmap from left to right, with the digits."""
    X, lab = [], []
    for name in ("digits32-part1.csv", "digits32-part2.csv"):
        _, rows = read(name)
        for r in rows:
            assert len(r[0]) == 256
            bits = bin(int(r[0], 16))[2:].zfill(1024)
            X.append(np.frombuffer(bits.encode(), dtype=np.uint8) - 48)
            lab.append(int(r[1]))
    X = np.array(X, dtype=float)
    assert X.shape == (N_DIGITS, 1024)
    return X, np.array(lab)


def wine():
    """The design matrix [1 X] of the 1599 red wines, with the 11 chemical measurements, and the quality score y."""
    _, rows = read("winequality-red.csv")
    X = np.array([[1.0] + [float(v) for v in r[:11]] for r in rows])
    y = np.array([float(r[11]) for r in rows])
    assert X.shape == (1599, 12)
    return X, y


def sqdists(X):
    """The matrix of the squared distances between the rows of X."""
    g = (X * X).sum(1)
    D = g[:, None] + g[None, :] - 2 * X @ X.T
    np.fill_diagonal(D, 0)
    return np.maximum(D, 0)


class Rng:
    """SplitMix64, the same stream as cluster.Rng in Go, drawn in arrays."""

    def __init__(self, seed):
        self.s = seed & MASK

    def words(self, n):
        """The next n outputs of the generator."""
        t = np.arange(1, n + 1, dtype=np.uint64)
        with np.errstate(over="ignore"):
            z = np.uint64(self.s) + t * GOLDEN
            z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
            z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
        self.s = (self.s + n * STEP) & MASK
        return z ^ (z >> np.uint64(31))

    def floats(self, n):
        """The next n uniform numbers in [0, 1), with 53 random bits each."""
        return (self.words(n) >> np.uint64(11)).astype(float) * 2.0 ** -53

    def normals(self, n):
        """The next n standard normal numbers. Each try takes two uniform numbers u, v in (-1, 1) and keeps
        u sqrt(-2 ln s / s) when 0 < s = u^2 + v^2 < 1. The state ends after the try that gives the n-th number."""
        out, got = [], 0
        while got < n:
            m = int((n - got) / 0.78) + 64
            start = self.s
            uv = 2 * self.floats(2 * m).reshape(m, 2) - 1
            s = (uv * uv).sum(1)
            ok = np.flatnonzero((s > 0) & (s < 1))[: n - got]
            out.append(uv[ok, 0] * np.sqrt(-2 * np.log(s[ok]) / s[ok]))
            got += len(ok)
            if got == n:
                self.s = (start + 2 * (int(ok[-1]) + 1) * STEP) & MASK
        return np.concatenate(out)


def gaussian(r, k, d):
    """A k by d matrix of independent standard normal numbers, drawn row by row (sketch.Gaussian)."""
    return r.normals(k * d).reshape(k, d)


def signs(r, k, d):
    """A k by d matrix of independent signs, row by row: each output of the generator gives 64 signs from the
    highest bit down, and a set bit gives +1 (sketch.Signs)."""
    w = r.words(-(-k * d // 64))
    bits = np.unpackbits(w.astype(">u8").view(np.uint8))[: k * d]
    return (2.0 * bits - 1).reshape(k, d)


def random_pairs(r, n, m):
    """m pairs (i, j) of distinct indices below n: i uniform, then j uniform among the other n - 1
    (sketch.RandomPairs)."""
    f = r.floats(2 * m).reshape(m, 2)
    i = (f[:, 0] * n).astype(int)
    j = (f[:, 1] * (n - 1)).astype(int)
    j = j + (j >= i)
    return i, j


def extremes(Z, D2, ks, scale):
    """For each k in ks, the smallest and the largest of scale(k) ||z_i - z_j||^2 / D2[i][j] over all pairs i < j,
    with the first k columns of Z (sketch.Extremes)."""
    iu = np.triu_indices(len(Z), 1)
    P = np.zeros((len(Z), len(Z)))
    lo, hi, r = [], [], 0
    for k in ks:
        P += sqdists(Z[:, r:k])
        r = k
        q = scale(k) * P[iu] / D2[iu]
        lo.append(q.min())
        hi.append(q.max())
    return np.array(lo), np.array(hi)


def recall(Z, D2, ks, m=10):
    """For each k in ks, the mean share of the m nearest neighbours in the first k columns of Z that are true
    neighbours: j counts for i when D2[i][j] is at most the m-th smallest true squared distance from i
    (sketch.Recall)."""
    n = len(Z)
    T = D2.copy()
    np.fill_diagonal(T, np.inf)
    thr = np.sort(T, axis=1)[:, m - 1]
    P = np.zeros((n, n))
    out, r = [], 0
    for k in ks:
        P += sqdists(Z[:, r:k])
        r = k
        Q = P.copy()
        np.fill_diagonal(Q, np.inf)
        nb = np.argsort(Q, axis=1, kind="stable")[:, :m]
        out.append((np.take_along_axis(D2, nb, 1) <= thr[:, None]).mean())
    return np.array(out)


def principal(X):
    """The centred rows of X, the eigenvalues of their scatter matrix in decreasing order, and the unit eigenvectors
    as the rows of a matrix."""
    Xc = X - X.mean(0)
    vals, vecs = np.linalg.eigh(Xc.T @ Xc)
    return Xc, vals[::-1], vecs[:, ::-1].T


def gap(eps):
    """eps^2/2 - eps^3/3."""
    return eps * eps / 2 - eps ** 3 / 3


def bound(n, eps):
    """4 ln n / (eps^2/2 - eps^3/3), the number of rows of the Johnson-Lindenstrauss lemma."""
    return 4 * math.log(n) / gap(eps)


def eps_for(n, k):
    """The eps in (0, 1] with bound(n, eps) = k, by bisection; None when k < bound(n, 1)."""
    if k < bound(n, 1):
        return None
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if bound(n, mid) > k else (lo, mid)
    return hi


def tail_bound(k, eps):
    """2 exp(-k (eps^2/2 - eps^3/3) / 2)."""
    return 2 * math.exp(-k * gap(eps) / 2)


def chi_tail(k, eps):
    """P(Q >= k(1 + eps)) + P(Q <= k(1 - eps)) for Q chi-squared with an even number k of degrees of freedom, by the
    Poisson sums of sketch.ChiTail."""
    h = k * (1 + eps) / 2
    t, up = math.exp(-h), 0.0
    for j in range(k // 2):
        if j > 0:
            t *= h / j
        up += t
    h = k * (1 - eps) / 2
    t = math.exp(-h)
    for j in range(1, k // 2 + 1):
        t *= h / j
    low, j = 0.0, k // 2
    while t > 1e-300 and (low == 0 or t > 1e-18 * low):
        low += t
        j += 1
        t *= h / j
    return up + low


def tall(r, n, d):
    """The simulated tall problem: n rows of d standard normal numbers, and y the sum of the row plus a standard
    normal noise; each row takes its d numbers and then its noise (sketch.Tall)."""
    A = r.normals(n * (d + 1)).reshape(n, d + 1)
    return A[:, :d], A[:, :d].sum(1) + A[:, d]


def lstsq(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]


def sketch_ratios(r, X, y, ms):
    """One sign sketch with max(ms) rows; for each m the residual of the solution on the first m rows of S X and S y
    over the least residual (sketch.SketchRatios)."""
    best = np.linalg.norm(X @ lstsq(X, y) - y)
    S = signs(r, ms[-1], len(X))
    SX, Sy = S @ X, S @ y
    return np.array([np.linalg.norm(X @ lstsq(SX[:m], Sy[:m]) - y) / best for m in ms])


def range_errors(r, A, lmax):
    """||A - Q Q^T A||_F^2 for l = 1, ..., lmax, where Q is an orthonormal basis of the first l columns of A Omega and
    Omega is an n by lmax Gaussian matrix drawn row by row (sketch.RangeErrors)."""
    Omega = gaussian(r, A.shape[1], lmax)
    Q, _ = np.linalg.qr(A @ Omega)
    return np.maximum((A * A).sum() - np.cumsum(((Q.T @ A) ** 2).sum(1)), 0)
