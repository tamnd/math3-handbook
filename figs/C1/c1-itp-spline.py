"""C1, Chapter 3, fig:itp-spline. A natural cubic spline and the interpolating polynomial through the same 8 points.

The data are the points j = 0, ..., 7 with the values 0, 0, 0, 1, 1, 1, 0.5, 0.5, a smoothed step. The natural spline
solves the tridiagonal system of Section 3.7 for the second derivatives (M_0 = M_7 = 0), as the Go function Spline
does. The polynomial of degree 7 comes from the barycentric formula. The program checks that the slopes of the two pieces of the
spline agree at the inner knots, that both curves take the 8 values, and that the polynomial overshoots: it leaves [-0.3, 1.3] while
the spline stays inside [-0.2, 1.2].
"""

import numpy as np

from _itp import bary, weights
from mhb.figlib import FULL, figure, style

X = np.arange(8.0)
Y = np.array([0, 0, 0, 1, 1, 1, 0.5, 0.5])
n, h = 7, 1.0
A = np.zeros((8, 8))
r = np.zeros(8)
A[0, 0] = A[7, 7] = 1
for i in range(1, 7):
    A[i, i - 1:i + 2] = [h, 4 * h, h]
    r[i] = 6 * ((Y[i + 1] - Y[i]) / h - (Y[i] - Y[i - 1]) / h)
M = np.linalg.solve(A, r)


def spline(t):
    i = np.minimum(np.floor(t).astype(int), 6)
    a, b = X[i + 1] - t, t - X[i]
    return (M[i] * a ** 3 + M[i + 1] * b ** 3) / 6 + (Y[i] - M[i] / 6) * a + (Y[i + 1] - M[i + 1] / 6) * b


T = np.linspace(0, 7, 1401)
S, P = spline(T), bary(X, weights(X), Y, T)


def slope(i, t):
    """The derivative of the piece i of the spline at t."""
    a, b = X[i + 1] - t, t - X[i]
    return (-M[i] * a ** 2 + M[i + 1] * b ** 2) / 2 - (Y[i] - M[i] / 6) + (Y[i + 1] - M[i + 1] / 6)


assert all(abs(slope(k - 1, k) - slope(k, k)) < 1e-12 for k in range(1, 7))
assert np.allclose(spline(X), Y) and np.allclose(bary(X, weights(X), Y, X), Y)
assert P.min() < -0.3 or P.max() > 1.3
assert S.min() > -0.2 and S.max() < 1.2

ALT = ("A plot over x from 0 to 7 with eight dots: three at height 0, three at height 1 and two at height 0.5. The "
       "accent curve, the natural cubic spline, passes through the dots with small bumps near the steps. The black "
       "curve, the polynomial of degree 7 through the same dots, swings much further: up to about 0.95 between the "
       "first two dots, and down to about -0.35 near x = 1.5 and -0.28 near x = 6.6.")


@figure("c1-itp-spline", size=(FULL, 2.1), aspect="auto", alt=ALT)
def spl(c):
    lo, hi = min(P.min(), -0.4), max(P.max(), 1.4)
    c.axes(0, 7, lo, hi, xlabel="x", ylabel="", xticks=range(8), yticks=[0, 0.5, 1], origin=(0, lo), zero="",
           over=0.15, grid=True)
    c.polyline(list(zip(T[::4], P[::4])), color="ink", width=style.VECTOR)
    c.curve(list(zip(T[::4], S[::4])), color="accent", width=style.CURVE)
    for x, y in zip(X, Y):
        c.point((x, y), r=1.6)
    c.label((3.5, 1.05), r"\text{spline}", pos="above", size="footnotesize", color="accent", gap=5)
