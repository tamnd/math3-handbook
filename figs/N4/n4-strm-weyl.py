"""N4, Chapter 8, fig:strm-weyl. The eigenvalues lambda_n of -((1+t) y')' + t y = lambda y on [0, 1] with y(0) = 0
and y'(1) + y(1) = 0, against the Weyl term (n pi / ell)^2 with ell = int_0^1 dt / sqrt(1+t) = 2 (sqrt 2 - 1)
(thm:strm-oscillation, eq:strm-weyl).

The eigenvalues come from bisection on the Pruefer angle, theta(1) = beta + (n - 1) pi with cot beta = -2, for all n at
once with numpy. The program checks the first two against 6.63741 and 35.70979, that the eigenvalues increase, and that
the ratio lambda_n / (n pi / ell)^2 increases toward 1. The finer statement sqrt(lambda_n) = (n - 1/2) pi / ell + o(1)
shows in the deviation ell sqrt(lambda_n) / pi - n, which is within 0.015 of -1/2 for n = 12.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

ELL = 2 * (math.sqrt(2.0) - 1)
BETA = math.pi - math.atan(0.5)
NS = np.arange(1, 13)
TARGET = BETA + (NS - 1) * math.pi


def theta1(lam, n=12000):
    h = 1.0 / n
    th = np.zeros_like(lam)

    def f(t, x):
        return np.cos(x) ** 2 / (1 + t) + (lam - t) * np.sin(x) ** 2

    t = 0.0
    for _ in range(n):
        k1 = f(t, th)
        k2 = f(t + h / 2, th + h / 2 * k1)
        k3 = f(t + h / 2, th + h / 2 * k2)
        k4 = f(t + h, th + h * k3)
        th = th + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
    return th


lo = np.full(len(NS), -10.0)
hi = np.full(len(NS), 3000.0)
assert np.all(theta1(lo) < TARGET) and np.all(theta1(hi) > TARGET)
for _ in range(40):
    mid = (lo + hi) / 2
    below = theta1(mid) < TARGET
    lo = np.where(below, mid, lo)
    hi = np.where(below, hi, mid)
LAM = (lo + hi) / 2
assert abs(LAM[0] - 6.63741) < 1e-4 and abs(LAM[1] - 35.70979) < 1e-4
assert np.all(np.diff(LAM) > 0)
WEYL = (NS * math.pi / ELL) ** 2
RATIO = LAM / WEYL
DEV = ELL * np.sqrt(LAM) / math.pi - NS
assert abs(RATIO[-1] - 1) < 0.1 and np.all(np.diff(RATIO) > 0)
assert np.all(np.abs(DEV[3:] + 0.5) < 0.05) and abs(DEV[-1] + 0.5) < 0.015

ALT = ("Two panels. Left: dots for the eigenvalues lambda n for n from 1 to 12, rising to about 2000, on a dashed "
       "parabola for n pi over ell squared. Right: the deviation ell times the square root of lambda n over pi "
       "minus n, which starts near minus 0.32 for n = 1 and settles on the dashed line at minus one half.")
H_IN = 2.1


@figure("n4-strm-weyl", size=(FULL, H_IN), panels=2, aspect="auto", share=False, alt=ALT)
def weyl(a, b):
    a.view(-1.6, 13.6, -200, 2350)
    a.axes(0, 13, 0, 2250, xlabel="n", ylabel=r"\lambda_n", xticks=[4, 8, 12], yticks=[1000, 2000], over=0.4)
    xs = np.linspace(0.0, 12.6, 200)
    a.path([(float(x), float((x * math.pi / ELL) ** 2)) for x in xs], color="muted", width=style.CTRL, dash="dashed")
    for n, lam in zip(NS, LAM):
        a.point((float(n), float(lam)), color="series1")
    b.view(-1.6, 13.6, -0.66, -0.2)
    b.axes(0, 13, -0.6, -0.24, xlabel="n", ylabel=r"\ell \sqrt{\lambda_n} / \pi - n", xticks=[4, 8, 12],
           yticks=[-0.5, -0.4, -0.3], origin=(0, -0.6), zero="", over=0.02)
    b.path([(0.0, -0.5), (12.8, -0.5)], color="muted", width=style.CTRL, dash="dashed")
    for n, d in zip(NS, DEV):
        b.point((float(n), float(d)), color="series1")
