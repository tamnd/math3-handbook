"""Shared data and laws for the figures of P2, Chapter 12 (no figure here).

SX and SY are the spring of Chapter 10 (the loads 1 to 5 and the lengths 2, 3, 5, 4, 6). The densities of the
central and noncentral chi-squared and F laws are written out with math; the noncentral ones are Poisson mixtures
of central densities (def:nlm-noncentral-chi-squared). tail() integrates a density from 0 to c and returns the rest.
"""

import math

import numpy as np

SX = np.arange(1.0, 6.0)
SY = np.array([2.0, 3, 5, 4, 6])
SPRING = np.column_stack([np.ones(5), SX])


def ols(X, y):
    """The least squares coefficients and residuals of y on the columns of X."""
    X, y = np.asarray(X, float), np.asarray(y, float)
    b = np.linalg.solve(X.T @ X, X.T @ y)
    return b, y - X @ b


def chi2_pdf(x, k):
    if x <= 0:
        return 0.0 if k > 2 else (0.5 if k == 2 else math.inf)
    return math.exp((k / 2 - 1) * math.log(x) - x / 2 - (k / 2) * math.log(2) - math.lgamma(k / 2))


def poisson(j, lam):
    return math.exp(-lam / 2 + j * math.log(lam / 2) - math.lgamma(j + 1)) if lam > 0 else float(j == 0)


def ncx2_pdf(x, k, lam, terms=80):
    return sum(poisson(j, lam) * chi2_pdf(x, k + 2 * j) for j in range(terms if lam > 0 else 1))


def f_pdf(x, d1, d2):
    if x <= 0:
        return 1.0 if d1 == 2 else 0.0
    lb = math.lgamma(d1 / 2) + math.lgamma(d2 / 2) - math.lgamma((d1 + d2) / 2)
    return math.exp(0.5 * d1 * math.log(d1 * x) + 0.5 * d2 * math.log(d2) - 0.5 * (d1 + d2) * math.log(d1 * x + d2)
                    - math.log(x) - lb)


def ncf_pdf(x, d1, d2, lam, terms=80):
    out = 0.0
    for j in range(terms if lam > 0 else 1):
        c = d1 / (d1 + 2 * j)
        out += poisson(j, lam) * c * f_pdf(x * c, d1 + 2 * j, d2)
    return out


def tail(pdf, c, n=8001):
    """P(X > c) for a law on (0, inf) with the density pdf, finite at 0."""
    xs = np.linspace(0, c, n)
    return 1 - float(np.trapezoid([pdf(x) for x in xs], xs))


def ellipse(center, S, k, n=240):
    """The boundary of {u : (u - center)^T S^{-1} (u - center) <= k}."""
    L = np.linalg.cholesky(np.asarray(S, float))
    t = np.linspace(0, 2 * math.pi, n)
    return [tuple(np.asarray(center, float) + math.sqrt(k) * L @ np.array([math.cos(a), math.sin(a)])) for a in t]


def steps(edges, h):
    """The outline of a histogram with the bin edges and heights h, as a closed list of points."""
    pts = [(edges[0], 0.0)]
    for e0, e1, v in zip(edges[:-1], edges[1:], h):
        pts += [(e0, v), (e1, v)]
    pts.append((edges[-1], 0.0))
    return pts
