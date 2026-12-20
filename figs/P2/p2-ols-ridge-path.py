"""P2, Chapter 10, fig:ols-ridge-path (07-ols-ridge.md). Ridge coefficients and the mean squared error.

Simulated, seed 3. A centred and scaled design with n = 30 and three regressors, where x1 and x2 have sample
correlation 0.97 and x3 is nearly uncorrelated with both; beta = (1, 1, 1) and sigma = 1. Panel (a): the ridge
coefficients of one simulated y against log10 lambda; at lambda = 0 they are the least squares values (0.35, 1.54,
1.20). Panel (b): the exact total mean squared error E||b_lambda - beta||^2, split into the trace of the covariance
and the squared bias (thm:ols-ridge-mse). It is 1.11 at lambda = 0 and has its minimum 0.098 near lambda = 5.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(3)
N = 30
Z = RNG.standard_normal((N, 3))
X = np.column_stack([Z[:, 0], 0.95 * Z[:, 0] + np.sqrt(1 - 0.95**2) * Z[:, 1], Z[:, 2]])
X = X - X.mean(0)
X = X / np.sqrt((X**2).mean(0))
G = X.T @ X
BETA = np.ones(3)
Y = X @ BETA + RNG.standard_normal(N)
Y = Y - Y.mean()
assert abs(np.corrcoef(X[:, 0], X[:, 1])[0, 1] - 0.968) < 1e-3


def ridge(lam):
    return np.linalg.solve(G + lam * np.eye(3), X.T @ Y)


def mse(lam):
    A = np.linalg.inv(G + lam * np.eye(3))
    bias = A @ G @ BETA - BETA
    return bias @ bias, np.trace(A @ G @ A)


assert np.allclose(ridge(0), np.linalg.lstsq(X, Y, rcond=None)[0])
assert np.allclose(ridge(0), [0.355, 1.543, 1.201], atol=1e-3)
LS = np.logspace(-2, 3, 301)
TOT = np.array([sum(mse(lam)) for lam in LS])
assert abs(sum(mse(0)) - 1.110) < 1e-3 and abs(TOT.min() - 0.098) < 1e-3 and 4 < LS[TOT.argmin()] < 6
assert TOT[0] > TOT[1]  # the error falls as lambda leaves 0

ALT = ("Two panels against log base 10 of lambda from -2 to 3. (a) Three coefficient curves start at 0.35, 1.54 and "
       "1.20, come together near 0.8 to 0.9 when lambda is about 10, and fall to 0 as lambda grows. (b) The mean squared "
       "error curve starts at 1.11, falls to a minimum of 0.10 near lambda 5, then rises; it is the sum of a falling "
       "variance curve and a rising squared bias curve.")


@figure("p2-ols-ridge-path", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def ridge_path(a, b):
    t = np.log10(LS)
    a.axes(-2, 3, 0, 1.7, xlabel=r"\log_{10}\lambda", ylabel=r"\hat\beta_j", xticks=[-2, -1, 0, 1, 2, 3],
           yticks=[0.5, 1, 1.5], origin=(-2, 0), zero="", over=0.5)
    path = np.array([ridge(lam) for lam in LS])
    for j, (col, gap) in enumerate(zip(("series1", "series2", "series3"), (2.2, 2.2, 0.5))):
        a.curve(list(zip(t, path[:, j])), color=col, width=style.CURVE)
        a.label((-1.6, path[0, j]), rf"\hat\beta_{j + 1}", pos="above", size="scriptsize", color=col, gap=gap)
    a.segment((-2, 1), (3, 1), color="muted", width=style.CONSTR, dash="dashed")
    b.axes(-2, 3, 0, 2.9, xlabel=r"\log_{10}\lambda", ylabel=r"\text{MSE}", xticks=[-2, -1, 0, 1, 2, 3],
           yticks=[1, 2], origin=(-2, 0), zero="", over=0.5)
    parts = np.array([mse(lam) for lam in LS])
    b.curve(list(zip(t, parts[:, 1])), color="series1", width=style.CONSTR)
    b.curve(list(zip(t, parts[:, 0])), color="series2", width=style.CONSTR)
    b.curve(list(zip(t, TOT)), color="ink", width=style.CURVE)
    b.label((2.6, 0), r"\text{variance}", pos="above", size="scriptsize", color="series1")
    b.label((-1.3, 0), r"\text{bias}^2", pos="above", size="scriptsize", color="series2")
    b.label((2.1, 2.2), r"\text{total}", pos="left", size="scriptsize")
    a.caption = "the ridge path of one sample"
    b.caption = "exact mean squared error"
