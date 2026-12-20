"""C5, helpers of the figure programs of Chapter 3. They read the CSV files of examples/C5/data, as the Go package
examples/C5/pca does, and compute what that package computes: principal components by the thin SVD of the centred
data, the errors of the truncated SVD, parallel analysis on simulated data, and classical scaling of squared
great-circle distances. Simulated data come from numpy's default generator with a fixed seed."""

import csv
import math
import os

import numpy as np

from mhb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "examples", "C5", "data")

PENGUIN_SPECIES = ["Adelie", "Chinstrap", "Gentoo"]
PENGUIN_VARS = ["bill length", "bill depth", "flipper", "body mass"]
EARTH_RADIUS = 6371.0


def read(name):
    """The header and the rows of a data file."""
    with open(os.path.join(DATA, name), newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def iris():
    """The 150 by 4 iris matrix in cm and the species."""
    _, rows = read("iris.csv")
    X = np.array([[float(v) for v in r[:4]] for r in rows])
    assert X.shape == (150, 4)
    return X, [r[4] for r in rows]


def penguins():
    """The 342 by 4 matrix of the penguins with all four body measurements and their species."""
    _, rows = read("penguins.csv")
    keep = [r for r in rows if all(v != "NA" for v in r[2:6])]
    X = np.array([[float(v) for v in r[2:6]] for r in keep])
    assert X.shape == (342, 4)
    return X, [r[0] for r in keep]


def digits():
    """The 1797 by 64 matrix of the 8 by 8 digits, grey levels 0 to 16 row by row, and the labels."""
    _, rows = read("digits8x8.csv")
    X = np.array([[float(v) for v in r[:64]] for r in rows])
    assert X.shape == (1797, 64)
    return X, np.array([int(r[64]) for r in rows])


def cities():
    """The names and the latitudes and longitudes in degrees of the 20 cities."""
    _, rows = read("cities.csv")
    assert len(rows) == 20
    return [r[0] for r in rows], np.array([[float(r[3]), float(r[4])] for r in rows])


def standardize(X):
    return (X - X.mean(0)) / X.std(0, ddof=1)


def pca(X):
    """Principal components by the thin SVD of the centred data: the mean, the variances lambda_j = sigma_j^2 / (n - 1),
    the loadings (columns of V, each with its largest entry positive), the scores X_c V and the singular values."""
    m = X.mean(0)
    U, s, Vt = np.linalg.svd(X - m, full_matrices=False)
    V = Vt.T
    for j in range(V.shape[1]):
        if V[np.argmax(np.abs(V[:, j])), j] < 0:
            V[:, j] = -V[:, j]
    return m, s ** 2 / (len(X) - 1), V, (X - m) @ V, s


def count_for(lam, share):
    """The least k whose first k variances hold at least the given share of the total."""
    return int(np.argmax(np.cumsum(lam) / lam.sum() >= share)) + 1


def parallel(X, reps=50, seed=20260301):
    """Parallel analysis in the form of the covariance matrix: the mean and the 95th percentile of the eigenvalues of
    the sample covariance of reps simulated matrices of the size of X with independent normal columns, each with the
    variance of the column of X."""
    rng = np.random.default_rng(seed)
    sd = X.std(0, ddof=1)
    ev = []
    for _ in range(reps):
        Y = rng.standard_normal(X.shape) * sd
        ev.append(np.linalg.eigvalsh(np.cov(Y, rowvar=False))[::-1])
    ev = np.array(ev)
    return ev.mean(0), np.percentile(ev, 95, axis=0)


def great_circle(lat_lon):
    """The matrix of great-circle distances in km between the points, on a sphere of radius 6371 km."""
    p = np.radians(lat_lon)
    U = np.column_stack([np.cos(p[:, 0]) * np.cos(p[:, 1]), np.cos(p[:, 0]) * np.sin(p[:, 1]), np.sin(p[:, 0])])
    return EARTH_RADIUS * np.arccos(np.clip(U @ U.T, -1, 1)), U


def double_centre(D):
    """B = -J D J / 2 with the centring matrix J = I - 11^T / n."""
    n = len(D)
    J = np.eye(n) - np.ones((n, n)) / n
    return -0.5 * J @ D @ J


def classical_mds(D, k):
    """The eigenvalues of B in decreasing order and the n by k configuration from the top k of them."""
    lam, V = np.linalg.eigh(double_centre(D))
    lam, V = lam[::-1], V[:, ::-1]
    return lam, V[:, :k] * np.sqrt(lam[:k])


def grey(c, M, x0, y0, side, lo=0.0, hi=16.0, levels=16):
    """Draws the 8 by 8 matrix M as a square of grey cells, lo white and hi black, with lower left corner (x0, y0)."""
    n = M.shape[0]
    h = side / n
    Q = np.clip(np.rint((M - lo) / (hi - lo) * levels), 0, levels).astype(int)
    for i in range(n):
        j = 0
        while j < n:
            k = j
            while k + 1 < n and Q[i, k + 1] == Q[i, j]:
                k += 1
            if Q[i, j] > 0:
                ya = y0 + side - (i + 1) * h - (0.3 * h if i < n - 1 else 0)
                yb = y0 + side - i * h
                c.polygon([(x0 + j * h, ya), (x0 + (k + 1) * h, ya), (x0 + (k + 1) * h, yb), (x0 + j * h, yb)],
                          fill=tint("ink", 1 - Q[i, j] / levels), color=None)
            j = k + 1
    c.polygon([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], color="ink", width=0.4)


def angle_deg(u, v):
    """The angle in degrees between the lines spanned by u and v."""
    return math.degrees(math.acos(min(1.0, abs(float(u @ v)) / (np.linalg.norm(u) * np.linalg.norm(v)))))
