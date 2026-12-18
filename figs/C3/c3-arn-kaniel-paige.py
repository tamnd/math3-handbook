"""C3, Chapter 10, fig:arn-kaniel-paige. The error lambda_1 - theta_1 of the largest Ritz value of k Lanczos steps
for A = diag(1, ..., 100) from the vector of ones, against the bound of Kaniel and Paige,
(lambda_1 - lambda_n) (tan phi_1 / T_{k-1}(1 + 2 gamma))^2 with gamma = (lambda_1 - lambda_2)/(lambda_2 - lambda_n)
= 1/98 and tan^2 phi_1 = 99.

The program checks that the bound holds for k = 1, ..., 50, that at k = 30 the error is 6.4e-4 against the bound
0.33, and that at k = 40 the error is 7.2e-7 against 5.8e-3, and it fits the slope of the two curves between
k = 20 and k = 40: the error falls by a factor 0.57 a step, faster than the factor 0.67 of the bound."""

import math

import numpy as np

from _arn import cheb, diag_op, lanczos, ritz, ylog_axes
from mhb.figlib import WIDE, figure

D = np.arange(1, 101.0)
ALPHA, BETA, _ = lanczos(diag_op(D), np.ones(100), 50)
KS = range(1, 51)
ERR = {k: 100 - ritz(ALPHA, BETA, k)[-1] for k in KS}
GAM = 1 / 98
BOUND = {k: 99 * 99 / cheb(k - 1, 1 + 2 * GAM) ** 2 for k in KS}
assert all(0 < ERR[k] <= BOUND[k] for k in KS)
assert f"{ERR[30]:.1e}" == "6.4e-04" and round(BOUND[30], 2) == 0.33
assert f"{ERR[40]:.1e}" == "7.2e-07" and f"{BOUND[40]:.1e}" == "5.8e-03"
assert round((ERR[40] / ERR[20]) ** (1 / 20), 2) == 0.57 and round((BOUND[40] / BOUND[20]) ** (1 / 20), 2) == 0.67
# the power method from the same vector: its Rayleigh quotient after 30 products, and the factor 0.99^2 per step
X = np.ones(100)
for _ in range(29):
    X = D * X / np.linalg.norm(D * X)
assert round(100 - X @ (D * X) / (X @ X), 2) == 1.22 and round(0.99**2, 4) == 0.9801
assert round(cheb(29, 1 + 2 * GAM), 2) == 173.44

ALT = ("A plot on a log scale of the error of the largest Ritz value against k from 1 to 50, falling from about "
       "10 to below 10^{-10} as dots, and of the Chebyshev bound as a curve, which starts near 10^4 and falls "
       "to about 10^{-4}. The bound stays above the error everywhere and falls more slowly.")


@figure("c3-arn-kaniel-paige", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def kaniel_paige(c):
    ylog_axes(c, 0, 51, -12, 4.5, "k", r"\lambda_1 - \theta_1^{(k)}", [10, 20, 30, 40, 50], [-12, -8, -4, 0, 4],
              over=0.4)
    c.polyline([(k, math.log10(BOUND[k])) for k in KS], color="muted", width=0.9, dash="dashed")
    for k in KS:
        c.point((k, math.log10(ERR[k])), r=1.2, color="accent")
    c.label((14, math.log10(BOUND[14])), r"\text{bound}", pos="above right", size="footnotesize", color="muted",
            gap=3)
    c.label((30, math.log10(ERR[30])), r"\text{error}", pos="below left", size="footnotesize", color="accent",
            gap=3)
