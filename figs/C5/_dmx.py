"""C5, helpers of the figure programs of Chapter 1. They read the CSV files of examples/C5/data, as the Go package
examples/C5/dataset does, and compute what examples/C5/describe computes: the sample covariance with the divisor
n - 1, standardized data, the shares of variance of the principal components, the Cholesky factor of a covariance
and whitening. A missing value, NA in the files, becomes NaN."""

import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "examples", "C5", "data")

PENGUIN_SPECIES = ["Adelie", "Chinstrap", "Gentoo"]
IRIS_SPECIES = ["setosa", "versicolor", "virginica"]


def read(name):
    """The header and the rows of a data file."""
    with open(os.path.join(DATA, name), newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def num(s):
    return float("nan") if s == "NA" else float(s)


def penguins():
    """The 342 by 4 matrix of the penguins with all four body measurements (bill length, bill depth, flipper length
    in mm, body mass in g) and their species, in the order of the file."""
    _, rows = read("penguins.csv")
    assert len(rows) == 344
    keep = [r for r in rows if all(v != "NA" for v in r[2:6])]
    X = np.array([[num(v) for v in r[2:6]] for r in keep])
    assert X.shape == (342, 4)
    return X, [r[0] for r in keep]


def iris():
    """The 150 by 4 iris matrix in cm and the species."""
    _, rows = read("iris.csv")
    X = np.array([[float(v) for v in r[:4]] for r in rows])
    assert X.shape == (150, 4)
    return X, [r[4] for r in rows]


def geyser():
    """The 221 by 2 matrix of the eruptions with a measured duration: the wait and the duration in minutes."""
    _, rows = read("geyser.csv")
    assert len(rows) == 299
    X = np.array([[float(r[0]), float(r[1])] for r in rows if r[2] == "0"])
    assert X.shape == (221, 2)
    return X


def wine():
    """The 1599 by 11 matrix of the chemical measurements of the red wines and their names."""
    h, rows = read("winequality-red.csv")
    X = np.array([[float(v) for v in r[:11]] for r in rows])
    assert X.shape == (1599, 11)
    return X, h[:11]


def auto():
    """The horsepower (NaN for the 6 missing), the weight in pounds and the name of the 398 cars."""
    _, rows = read("auto-mpg.csv")
    hp = np.array([num(r[3]) for r in rows])
    w = np.array([float(r[4]) for r in rows])
    assert len(rows) == 398 and int(np.isnan(hp).sum()) == 6
    return hp, w, [r[8] for r in rows]


def cov(X):
    return np.cov(X, rowvar=False, ddof=1)


def standardize(X):
    return (X - X.mean(0)) / X.std(0, ddof=1)


def shares(S):
    """The eigenvalues of S in decreasing order as percents of their sum."""
    ev = np.linalg.eigvalsh(S)[::-1]
    return 100 * ev / ev.sum()


def first_direction(S):
    """The unit eigenvector of the largest eigenvalue of S, with its largest entry positive."""
    _, V = np.linalg.eigh(S)
    v = V[:, -1]
    return v if v[np.argmax(np.abs(v))] > 0 else -v


def whiten(X):
    """Row i is L^-1 (x_i - m), with S = L L^T the Cholesky factorization of the sample covariance."""
    L = np.linalg.cholesky(cov(X))
    return np.linalg.solve(L, (X - X.mean(0)).T).T


def cross(c, p, s, t, color):
    """A cross of half width s and half height t at p, the mark of the third series. With aspect="auto" the units
    across and up differ, and t = s would give a flat cross."""
    x, y = p
    c.segment((x - s, y - t), (x + s, y + t), color=color, width=0.5)
    c.segment((x - s, y + t), (x + s, y - t), color=color, width=0.5)


def mark(c, p, k, s, t):
    """The mark of series k + 1: a filled dot, a hollow dot, or a cross of half width s and half height t."""
    if k == 0:
        c.point(p, color="series1", r=1.0)
    elif k == 1:
        c.point(p, color="series2", hollow=True, r=1.3)
    else:
        cross(c, p, s, t, "series3")
