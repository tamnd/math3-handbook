"""Shared data and fits for the figures of P2, Chapter 10 (no figure here).

ANSCOMBE holds the four data sets of Anscombe (1973), copied from the data set anscombe of R (the same values as
examples/P2/regress). fit() is least squares by numpy, with the hat values and Cook's distances of the chapter.
"""

import numpy as np

X123 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ANSCOMBE = {
    1: (X123, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    2: (X123, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    3: (X123, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    4: ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}


def fit(X, y):
    """Least squares of y on the columns of X: coefficients, residuals, hat values, s^2 and Cook's distances."""
    X, y = np.asarray(X, float), np.asarray(y, float)
    n, p = X.shape
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b
    Q, _ = np.linalg.qr(X)
    h = np.minimum((Q ** 2).sum(axis=1), 1.0)
    s2 = e @ e / (n - p)
    with np.errstate(divide="ignore", invalid="ignore"):
        d = e ** 2 * h / (p * s2 * (1 - h) ** 2)
    return b, e, h, s2, d


def line_design(x):
    x = np.asarray(x, float)
    return np.column_stack([np.ones_like(x), x])
