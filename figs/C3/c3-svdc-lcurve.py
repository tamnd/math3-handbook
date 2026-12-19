"""C3, Chapter 5, fig:svdc-lcurve. The L-curve of Tikhonov regularization for the deblurring problem of Section 5.6:
the norm of the solution x_lambda against the norm of the residual A x_lambda - b, both on log scales, for the 601
values lambda = 10^(-6 + i/100).

The program mirrors svd.LCurve and svd.Corner (central differences in log lambda) and checks the numbers in the text
and in the Go test TestRegularization: the corner is at lambda = 9.77e-4, where the residual is 3.05e-3, the norm of
x_lambda is 4.46 and the relative error of x_lambda is 0.205; the smallest error on the grid, 0.162, is at lambda =
5.37e-3; at lambda = 10^-6 the error is above 98, and the noise has the norm 3.98e-3."""

import math

import numpy as np

from _c3 import logaxes
from _svdc import problem
from mhb.figlib import WIDE, figure

A, X, BEX, B = problem()
U, S, Vt = np.linalg.svd(A)
C = U.T @ B
LAMS = 10 ** (-6 + np.arange(601) / 100)
RHO, ETA, ERR = [], [], []
for lam in LAMS:
    f = S ** 2 / (S ** 2 + lam ** 2)
    RHO.append(math.sqrt(np.sum(((1 - f) * C) ** 2)))
    ETA.append(math.sqrt(np.sum((f * C / S) ** 2)))
    ERR.append(np.linalg.norm(Vt.T @ (f * C / S) - X) / np.linalg.norm(X))
RHO, ETA, ERR = map(np.array, (RHO, ETA, ERR))
T, P, Q = np.log(LAMS), np.log(RHO), np.log(ETA)
P1, Q1 = np.gradient(P, T), np.gradient(Q, T)
P2, Q2 = np.gradient(P1, T), np.gradient(Q1, T)
K = (P1 * Q2 - P2 * Q1) / (P1 ** 2 + Q1 ** 2) ** 1.5
CI, BI = int(np.argmax(K)), int(np.argmin(ERR))
assert CI == 299 and abs(LAMS[CI] - 9.77e-4) < 5e-7
assert abs(RHO[CI] - 3.05e-3) < 5e-6 and abs(ETA[CI] - 4.46) < 5e-3 and abs(ERR[CI] - 0.205) < 5e-4
assert BI == 373 and abs(LAMS[BI] - 5.37e-3) < 5e-6 and abs(ERR[BI] - 0.162) < 5e-4
assert ERR[0] > 98 and abs(np.linalg.norm(B - BEX) - 3.98e-3) < 5e-6

ALT = ("A log-log plot of the solution norm against the residual norm, traced as lambda runs from 10 to the -6 "
       "to 1. For small lambda the curve is a nearly vertical branch at a residual near 2.4 times 10 to the "
       "-3, with solution norms up to about 440; for large lambda it is a nearly flat branch near norm 4.4 "
       "that bends down at the right. The corner, marked by an accent dot, is at lambda about 10 to the -3; "
       "a hollow circle a little to the right marks the lambda with the smallest error.")


def at(i):
    return math.log10(RHO[i]), math.log10(ETA[i])


@figure("c3-svdc-lcurve", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lcurve(c):
    logaxes(c, -2.8, 0.5, 0.2, 2.8, xlabel=r"\lVert A x_\lambda - b \rVert",
            ylabel=r"\lVert x_\lambda \rVert", xticks=[-2, -1, 0], yticks=[1, 2])
    c.polyline([at(i) for i in range(601)], color="ink", width=1.0)
    for i in (0, 200, 400, 600):
        c.point(at(i), r=1.3, color="ink")
        c.label(at(i), f"\\lambda = 10^{{{-6 + i // 100}}}" if i < 600 else r"\lambda = 1",
                pos="right" if i == 0 else "above right", size="footnotesize",
                gap=3)
    c.point(at(BI), r=2.0, color="muted", hollow=True)
    c.point(at(CI), r=1.8, color="accent")
    c.label(at(CI), r"\text{corner}", pos="below left", size="footnotesize", color="accent", gap=3)
