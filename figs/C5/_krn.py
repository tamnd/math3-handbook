"""C5, helpers of the figure programs of Chapter 11. They compute what the Go package examples/C5/kernel computes:
Gaussian Gram matrices, kernel ridge regression, sequential minimal optimization for the dual of the support vector
machine with the pair of the largest violation, kernel principal components and random Fourier features.

The simulated rings are those of Chapter 7: 150 points on each circle of radius 1 and 3, with normal noise 0.1 in the
radius, from the generator SplitMix64 with seed 20261223. A second draw with seed 20261224 is the test set. The
random splits shuffle the indices by the method of Fisher and Yates with the same generator, as the Go package does."""

import math

import numpy as np

from _kmc import Rng, blobs, read, rings
from _linm import cars

RING_SEED, RING_TEST_SEED = 20261223, 20261224
CARS_SEED, TUMOUR_SEED, BLOB_SEED, RFF_SEED = 20261101, 20261111, 20261226, 20261225


def ring_data(seed=RING_SEED):
    """The 300 ring points and their labels: +1 on the inner ring and -1 on the outer ring."""
    X, g = rings(Rng(seed), 150, [1.0, 3.0], 0.1)
    return X, np.where(g == 0, 1.0, -1.0)


def blob_data():
    """40 points around (0, 0) with label -1 and around (2.5, 2.5) with label +1, standard deviation 1."""
    X, g = blobs(Rng(BLOB_SEED), [(0.0, 0.0), (2.5, 2.5)], [20, 20], 1.0)
    return X, np.where(g == 0, -1.0, 1.0)


def shuffle(seed, n):
    """A random permutation of 0, ..., n - 1 by Fisher and Yates."""
    rng, idx = Rng(seed), list(range(n))
    for i in range(n - 1, 0, -1):
        j = rng.intn(i + 1)
        idx[i], idx[j] = idx[j], idx[i]
    return np.array(idx)


def gauss(A, B, s):
    """The matrix of exp(-|a - b|^2 / (2 s^2)) over the rows a of A and b of B."""
    A, B = np.atleast_2d(A), np.atleast_2d(B)
    d = ((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)
    return np.exp(-d / (2 * s * s))


def gauss1(a, b, s):
    """The Gaussian kernel matrix of two lists of numbers."""
    return np.exp(-(np.asarray(a)[:, None] - np.asarray(b)[None, :]) ** 2 / (2 * s * s))


# ------------------------------------------------------------------------------------------------ ridge

def car_data():
    """Horsepower and mpg of the 392 cars, and the split: 98 test cars and 294 training cars."""
    mpg, _, hp, _, _ = cars()
    idx = shuffle(CARS_SEED, len(hp))
    return hp, mpg, idx[98:], idx[:98]


def ridge(x, y, s, lam):
    """Gaussian kernel ridge regression of y on the numbers x with the mean of y as the offset: the coefficients
    alpha = (K + lam I)^(-1) (y - mean) and the mean."""
    m = y.mean()
    return np.linalg.solve(gauss1(x, x, s) + lam * np.eye(len(x)), y - m), m


def ridge_predict(x, alpha, m, s, t):
    return gauss1(t, x, s) @ alpha + m


# ------------------------------------------------------------------------------------------------ SVM

def smo(K, y, C, tol=1e-9, maxit=10 ** 7):
    """Sequential minimal optimization for the dual of the soft-margin SVM with the Gram matrix K. G_i is the
    partial derivative 1 - y_i sum_l lam_l y_l K_il of the dual objective. Each step takes the pair (r, s) with the
    largest y_r G_r that may move up and the least y_s G_s that may move down, and stops when the gap is at most
    tol. It returns the multipliers, the offset beta and the number of steps."""
    n = len(y)
    lam, G = np.zeros(n), np.ones(n)
    steps = 0
    while steps < maxit:
        yG = y * G
        up = ((y > 0) & (lam < C)) | ((y < 0) & (lam > 0))
        lo = ((y > 0) & (lam > 0)) | ((y < 0) & (lam < C))
        r = np.flatnonzero(up)[np.argmax(yG[up])]
        s = np.flatnonzero(lo)[np.argmin(yG[lo])]
        if yG[r] - yG[s] <= tol:
            break
        a = K[r, r] + K[s, s] - 2 * K[r, s]
        t = (yG[r] - yG[s]) / a if a > 0 else math.inf
        t = min(t, C - lam[r] if y[r] > 0 else lam[r], lam[s] if y[s] > 0 else C - lam[s])
        lam[r] += y[r] * t
        lam[s] -= y[s] * t
        G -= t * y * (K[:, r] - K[:, s])
        steps += 1
    yG = y * G
    free = (lam > 0) & (lam < C)
    if free.any():
        beta = yG[free].mean()
    else:
        up = ((y > 0) & (lam < C)) | ((y < 0) & (lam > 0))
        lo = ((y > 0) & (lam > 0)) | ((y < 0) & (lam < C))
        beta = (yG[up].max() + yG[lo].min()) / 2
    return lam, beta, steps


def kkt_gap(K, y, C, lam):
    """The largest violation of the KKT conditions: max over up of y G minus min over low of y G, or 0."""
    G = 1 - y * (K @ (lam * y))
    yG = y * G
    up = ((y > 0) & (lam < C)) | ((y < 0) & (lam > 0))
    lo = ((y > 0) & (lam > 0)) | ((y < 0) & (lam < C))
    return max(0.0, yG[up].max() - yG[lo].min())


def tumour_data():
    """The 10 mean measurements of the 569 tumours, standardized by the mean and the standard deviation of the
    training tumours, the labels (+1 malignant, -1 benign), and the split: 169 test and 400 training tumours."""
    h, rows = read("wdbc.csv")
    cols = [j for j, name in enumerate(h) if name.endswith("_mean")]
    assert len(cols) == 10 and len(rows) == 569
    X = np.array([[float(r[j]) for j in cols] for r in rows])
    y = np.array([1.0 if r[1] == "M" else -1.0 for r in rows])
    idx = shuffle(TUMOUR_SEED, 569)
    te, tr = idx[:169], idx[169:]
    Z = (X - X[tr].mean(0)) / X[tr].std(0, ddof=1)
    return Z, y, tr, te


TUMOUR_WIDTHS = [0.5, 1.0, 2.0, 4.0, 8.0]
TUMOUR_PENALTIES = [0.1, 1.0, 10.0, 100.0, 1000.0]


def tumour_grid():
    """The test errors of the Gaussian kernel SVM on the tumours, a row for each width and a column for each C."""
    Z, y, tr, te = tumour_data()
    E = np.zeros((len(TUMOUR_WIDTHS), len(TUMOUR_PENALTIES)), dtype=int)
    for a, s in enumerate(TUMOUR_WIDTHS):
        K, Kt = gauss(Z[tr], Z[tr], s), gauss(Z[te], Z[tr], s)
        for b, C in enumerate(TUMOUR_PENALTIES):
            lam, beta, _ = smo(K, y[tr], C, tol=1e-6)
            E[a, b] = int((np.sign(Kt @ (lam * y[tr]) + beta) != y[te]).sum())
    return E


# ------------------------------------------------------------------------------------------------ kernel PCA

def kpca(K, k):
    """The first k kernel principal components: the eigenvalues mu of the centred Gram matrix JKJ, in decreasing
    order, and the scores sqrt(mu_j) u_j, with the sign that makes the largest entry of u_j in size positive."""
    n = len(K)
    J = np.eye(n) - 1.0 / n
    mu, U = np.linalg.eigh(J @ K @ J)
    mu, U = mu[::-1][:k], U[:, ::-1][:, :k]
    for j in range(k):
        if U[np.argmax(np.abs(U[:, j])), j] < 0:
            U[:, j] = -U[:, j]
    return mu, U * np.sqrt(mu)


# ------------------------------------------------------------------------------------------------ random features

def rff(seed, D, p, s):
    """D random frequencies w_j with normal coordinates of standard deviation 1/s and phases b_j uniform in
    [0, 2 pi), drawn in the order w_j then b_j for j = 1, ..., D."""
    rng = Rng(seed)
    W, b = np.zeros((D, p)), np.zeros(D)
    for j in range(D):
        for q in range(p):
            W[j, q] = rng.normal() / s
        b[j] = 2 * math.pi * rng.float()
    return W, b


def features(X, W, b):
    """The rows z(x) = sqrt(2 / D) cos(W x + b)."""
    return math.sqrt(2.0 / len(b)) * np.cos(np.atleast_2d(X) @ W.T + b)


# ------------------------------------------------------------------------------------------------ drawing

def contour(f, x0, x1, y0, y1, n, level=0.0):
    """The segments of the level set f = level on an n by n grid of cells, by marching squares with linear
    interpolation on the edges."""
    xs, ys = np.linspace(x0, x1, n + 1), np.linspace(y0, y1, n + 1)
    P = np.array([[x, y] for y in ys for x in xs])
    F = (f(P) - level).reshape(n + 1, n + 1)
    segs = []
    for r in range(n):
        for c in range(n):
            corners = [(xs[c], ys[r], F[r, c]), (xs[c + 1], ys[r], F[r, c + 1]),
                       (xs[c + 1], ys[r + 1], F[r + 1, c + 1]), (xs[c], ys[r + 1], F[r + 1, c])]
            cuts = []
            for k in range(4):
                (xa, ya, fa), (xb, yb, fb) = corners[k], corners[(k + 1) % 4]
                if (fa < 0) != (fb < 0):
                    t = fa / (fa - fb)
                    cuts.append((xa + t * (xb - xa), ya + t * (yb - ya)))
            if len(cuts) == 2:
                segs.append(tuple(cuts))
            elif len(cuts) == 4:
                segs += [(cuts[0], cuts[1]), (cuts[2], cuts[3])]
    return segs


def chain(segs, eps=1e-9):
    """The segments of a contour joined into polylines."""
    segs = [list(s) for s in segs]
    lines = []
    while segs:
        line = segs.pop()
        grown = True
        while grown:
            grown = False
            for k, (p, q) in enumerate(segs):
                for a, b in ((p, q), (q, p)):
                    if math.dist(a, line[-1]) < eps:
                        line.append(b)
                    elif math.dist(b, line[0]) < eps:
                        line.insert(0, a)
                    else:
                        continue
                    segs.pop(k)
                    grown = True
                    break
                if grown:
                    break
        lines.append(line)
    return lines
