"""C1, Chapter 7, fig:dls-least-squares. Fitting a polynomial by least squares with QR and with the normal
equations.

The data are 50 equally spaced points t_i in [0, 1] and the values p(t_i) of p(t) = 1 + t + ... + t^d, so the exact
coefficients are all 1 and the residual is zero up to rounding. The columns of A are the monomials t^j. The program
solves with the Python copies of LeastSquares (Householder QR) and NormalEquations (Cholesky on A^T A) and plots the
largest error in a coefficient against d (an error of 0 is drawn as a hollow point at the bottom). It checks that QR is better than the normal equations at every degree
from 4 on where Cholesky runs, that the normal equations lose at least 4 more digits than QR at d = 9, and that
Cholesky meets a pivot <= 0 for some d <= 12. Such degrees are drawn as hollow points at the top."""

import math

from _c1 import logaxes
from _dls import least_squares, normal_equations
from mhb.figlib import WIDE, figure

M = 50
T = [i / (M - 1) for i in range(M)]
DEGS = list(range(1, 15))


def problem(d):
    A = [[t ** j for j in range(d + 1)] for t in T]
    b = [sum(row) for row in A]
    return A, b


def err(x):
    return max(abs(v - 1) for v in x) if x is not None else None


QR, NE = {}, {}
for d in DEGS:
    A, b = problem(d)
    QR[d], NE[d] = err(least_squares(A, b)), err(normal_equations(A, b))
FAIL = [d for d in DEGS if NE[d] is None]
assert FAIL and FAIL[0] <= 12, FAIL
assert all(QR[d] < NE[d] for d in DEGS if d >= 4 and NE[d] is not None)
assert NE[9] > 1e4 * QR[9], (QR[9], NE[9])

ALT = (f"A plot of the largest coefficient error against the degree d from 1 to 14, on a scale of powers of ten. "
       f"The black points, for QR, rise from 0 at d = 1, drawn hollow at the bottom, to about 10^-7 at d = 14. The accent points, for the normal "
       f"equations, rise about twice as fast and reach about 10^-4 at d = 9. From d = {FAIL[0]} on Cholesky "
       f"fails on the normal equations, and the accent points are drawn hollow at the top.")


def y(v):
    return max(math.log10(v), -16.5) if v else -16.5


@figure("c1-dls-least-squares", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def lsq(c):
    logaxes(c, 0.5, 14.5, -17, 1, xlabel="d", xticks=[2, 4, 6, 8, 10, 12, 14], yticks=[-16, -12, -8, -4, 0],
            xlog=False, xticklabels=[str(k) for k in (2, 4, 6, 8, 10, 12, 14)], over=0.2)
    pts = [(d, y(QR[d])) for d in DEGS]
    c.polyline(pts, color="ink", width=0.9)
    for d, p in zip(DEGS, pts):
        c.point(p, r=1.6, color="ink", hollow=QR[d] == 0)
    ok = [(d, y(NE[d])) for d in DEGS if NE[d] is not None]
    c.polyline(ok, color="accent", width=0.9)
    for p in ok:
        c.point(p, r=1.6, color="accent")
    for d in FAIL:
        c.point((d, 0), r=1.6, color="accent", hollow=True)
    c.label((FAIL[len(FAIL) // 2], 0), "Cholesky fails", pos="below", math=False, size="footnotesize", color="accent",
            gap=5)
    c.label((10, y(QR[10])), "QR", pos="below", math=False, size="footnotesize", gap=5)
    c.label(ok[6], "normal equations", pos="left", math=False, size="footnotesize", color="accent", gap=5)
