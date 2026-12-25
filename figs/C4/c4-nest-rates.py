"""C4, Chapter 7, fig:nest-rates. The rates 1/k and 1/k^2 on logarithmic axes.

The problem is the diagonal quadratic f(x) = (1/2) sum_i lambda_i (x_i - x*_i)^2 on R^N with N = 20000,
lambda_i = 1/i^2 and x*_i = 1/sqrt(i), so L = 1, f* = 0 and ||x_0 - x*||^2 = sum 1/i = H_N ~ 10.48 from x_0 = 0.
Gradient descent with the step 1/L and Nesterov's method of def:nest-accelerated run from 0 for k = 1, ..., 1000.
Between k = 100 and k = 1000 the slope of log f(x_k) against log k is about -1.00 for gradient descent and -1.95 for
Nesterov's method. The program checks the slopes, the upper bounds L||x_0 - x*||^2/(2k) (thm:gdes-convex-rate) and
2L||x_0 - x*||^2/(k + 1)^2 (thm:nest-convex-rate), and draws the lower bound 3L||x_0 - x*||^2/(32(k + 1)^2) of
thm:nest-lower-convex, which holds for the worst function of the chapter and not for this one."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

N, K = 20000, 1000
I = np.arange(1, N + 1, dtype=float)
LAM, XS = 1 / I**2, 1 / np.sqrt(I)
R2 = float(np.sum(XS**2))


def gap(e):
    return 0.5 * float(np.sum(LAM * e * e))


def runs():
    e = -XS.copy()
    gd = [gap(e)]
    for _ in range(K):
        e = (1 - LAM) * e
        gd.append(gap(e))
    x, y, t = -XS.copy(), -XS.copy(), 1.0  # errors x_k - x*, y_k - x*
    agd = [gap(x)]
    for _ in range(K):
        xn = y - LAM * y
        tn = (1 + math.sqrt(1 + 4 * t * t)) / 2
        y = xn + (t - 1) / tn * (xn - x)
        x, t = xn, tn
        agd.append(gap(x))
    return gd, agd


GD, AGD = runs()
assert abs(R2 - 10.4807) < 1e-3
for k in range(1, K + 1):
    assert GD[k] <= R2 / (2 * k) and AGD[k] <= 2 * R2 / (k + 1) ** 2


def slope(v):
    return (math.log10(v[1000]) - math.log10(v[100])) / 1


assert abs(slope(GD) + 1.00) < 0.02 and abs(slope(AGD) + 1.95) < 0.03
for k, g, a in ((1, 6.83e-2, 6.83e-2), (10, 1.19e-2, 5.64e-3), (100, 1.24e-3, 8.63e-5), (1000, 1.25e-4, 9.60e-7)):
    assert abs(GD[k] / g - 1) < 0.01 and abs(AGD[k] / a - 1) < 0.01, (k, GD[k], AGD[k])

KS = sorted({round(10 ** (j / 40)) for j in range(0, 121)})
Y0, Y1 = -7.0, 1.0

ALT = ("A plot on logarithmic axes with k from 1 to 1000 across and values from 10^-7 to 10 up. Two dashed lines are "
       "the upper bounds, one of slope -1 and one of slope -2, and a dotted line of slope -2 below them is the lower "
       "bound. The values of gradient descent run below the first dashed line with slope -1. The values of "
       "Nesterov's method run below the second dashed line with slope near -2 and reach about 10^-6 at k = 1000.")


@figure("c4-nest-rates", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def rates(c):
    c.view(-0.3, 3.4, Y0 - 0.6, Y1 + 0.4)
    c.axes(0, 3, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="",
           xticks=[0, 1, 2, 3], xticklabels=["1", "10", "10^{2}", "10^{3}"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    lk = [math.log10(k) for k in KS]
    c.polyline([(u, math.log10(R2 / (2 * 10**u))) for u in (0, 3)], color="series1", width=0.8, dash="dashed")
    c.curve([(u, math.log10(2 * R2 / (10**u + 1) ** 2)) for u in lk], color="series2", width=0.8, dash="dashed")
    c.curve([(u, math.log10(3 * R2 / (32 * (10**u + 1) ** 2))) for u in lk], color="muted", width=0.8,
            dash="dotted")
    c.curve([(math.log10(k), math.log10(GD[k])) for k in KS], color="series1", width=1.2)
    c.curve([(math.log10(k), math.log10(AGD[k])) for k in KS], color="series2", width=1.2)
    c.label((2.2, math.log10(GD[158])), r"\text{gradient descent}", pos="above right", color="series1")
    c.label((1.6, math.log10(AGD[40])), r"\text{Nesterov}", pos="below left", color="series2")
    c.label((2.9, math.log10(3 * R2 / (32 * (10**2.9 + 1) ** 2)) - 0.25), r"\text{lower bound}",
            pos="below left", color="muted")
