"""Shared data for the figures of A1, Chapter 14 (no figure here): the iris table of
examples/A1/pca/testdata/iris.csv, the five points of ex:pca-five-points, and a checked PCA with the sign rule of the
Go package examples/A1/pca (the entry of largest size of each direction is positive).
"""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
IRIS_CSV = os.path.join(HERE, "..", "..", "examples", "A1", "pca", "testdata", "iris.csv")
FIVE = np.array([[1.0, 2.0], [3.0, 4.0], [4.0, 5.0], [5.0, 8.0], [7.0, 6.0]])
SPECIES = ("setosa", "versicolor", "virginica")


def iris():
    """The 150 x 4 matrix (sepal length, sepal width, petal length, petal width, in cm) and the species names."""
    rows, names = [], []
    with open(IRIS_CSV, newline="") as f:
        r = csv.reader(f)
        head = next(r)
        assert head == ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]
        for row in r:
            rows.append([float(v) for v in row[:4]])
            names.append(row[4])
    X = np.array(rows)
    assert X.shape == (150, 4) and all(names.count(s) == 50 for s in SPECIES)
    assert np.allclose(X.mean(axis=0), [5.8433, 3.0573, 3.7580, 1.1993], atol=5e-5)
    return X, names


def pca(X):
    """The mean, the covariance matrix S (divided by N - 1), the variances (largest first), the directions as the
    columns of W, and the scores Z = X_c W, checked: S W = W diag(lam), W^T W = I, and the scores are uncorrelated."""
    X = np.asarray(X, float)
    m = X.mean(axis=0)
    Xc = X - m
    S = Xc.T @ Xc / (len(X) - 1)
    lam, W = np.linalg.eigh(S)
    lam, W = lam[::-1], W[:, ::-1].copy()
    for k in range(W.shape[1]):
        j = int(np.argmax(np.abs(W[:, k])))
        if W[j, k] < 0:
            W[:, k] = -W[:, k]
    assert np.allclose(S @ W, W * lam) and np.allclose(W.T @ W, np.eye(len(lam)))
    Z = Xc @ W
    assert np.allclose(Z.T @ Z / (len(X) - 1), np.diag(lam), atol=1e-9)
    return m, S, lam, W, Z


def ellipse(m, S, scale=2.0, n=200):
    """The points m + scale * S^{1/2} (cos t, sin t): the ellipse at `scale` standard deviations from the mean."""
    lam, Q = np.linalg.eigh(np.asarray(S, float))
    R = Q @ np.diag(np.sqrt(np.maximum(lam, 0.0))) @ Q.T
    t = np.linspace(0, 2 * math.pi, n + 1)
    return [tuple(np.asarray(m) + scale * R @ (math.cos(a), math.sin(a))) for a in t]


def cross(c, p, s, color):
    """A small cross (an x) of half-size s at p, in data units."""
    x, y = p
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=0.5)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=0.5)
