"""N4, Chapter 8, fig:strm-shooting. Shooting in lambda for the string -y'' = lambda w y, w(t) = 1/(1+t)^2, from
y(0) = 0, y'(0) = 1: lambda = 14 below the first eigenvalue, lambda_1 = 1/4 + (pi / ln 2)^2 and lambda = 28 above it.

The program checks that y(1) > 0 below lambda_1, y(1) = 0 at lambda_1 (where y is sqrt(1+t) sin(mu ln(1+t)) / mu), and
y(1) < 0 above it, with the first zero inside (0, 1).
"""

import math

import numpy as np
from n4kit import rk4

from mhb.figlib import WIDE, figure, style

L2 = math.log(2.0)
LAM1 = 0.25 + (math.pi / L2) ** 2
LAMS = [14.0, LAM1, 28.0]


def solve(lam):
    f = lambda t, x: np.array([x[1], -lam / (1 + t) ** 2 * x[0]])  # noqa: E731
    return rk4(f, [0.0, 1.0], 0.0, 1.0, 1000)


SOL = [solve(lam) for lam in LAMS]
mu = math.pi / L2
for t, x in zip(SOL[1][0][::50], SOL[1][1][::50]):
    assert abs(x[0] - math.sqrt(1 + t) * math.sin(mu * math.log(1 + t)) / mu) < 1e-9
assert SOL[0][1][-1][0] > 0.05 and abs(SOL[1][1][-1][0]) < 1e-9 and SOL[2][1][-1][0] < -0.05
assert np.all(SOL[0][1][1:, 0] > 0)
assert np.any(SOL[2][1][1:-1, 0] < 0)
ENDS = [float(s[1][-1][0]) for s in SOL]

ALT = ("Three curves start at 0 with slope 1 on the interval from 0 to 1. For lambda = 14 the curve rises and falls "
       "but is still positive at t = 1. For the first eigenvalue, about 20.8, it ends exactly at 0. For lambda = 28 "
       "it crosses 0 before t = 1 and ends below the axis.")
H_IN = 2.0
COL = ["series1", "series2", "series3"]
DASH = ["dashed", "solid", "dotted"]
LAB = [r"\lambda = 14", r"\lambda = \lambda_1", r"\lambda = 28"]


@figure("n4-strm-shooting", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def shooting(c):
    c.view(-0.08, 1.5, -0.16, 0.45)
    c.axes(0, 1.42, -0.12, 0.4, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[0.2, 0.4], over=0.04, halo=True)
    for k, (ts, xs) in enumerate(SOL):
        c.path(list(zip(ts.tolist(), xs[:, 0].tolist())), color=COL[k], width=style.CURVE if k == 1 else style.VECTOR,
               dash=DASH[k])
        c.label((1.0, ENDS[k]), LAB[k], pos="right", color=COL[k], size="footnotesize", halo=True)
