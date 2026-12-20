"""C4, Chapter 7, fig:nest-ripples. The ripples of Nesterov's method on a strongly convex function.

Nesterov's method with the sequence t_k (alg:nest-agd) and L = 100 runs on the valley f(x, y) = (x^2 + 100 y^2)/2
from (1, 1). The first step removes y, so the run is the method on x^2/2 with the step 1/100. The momentum
(t_k - 1)/t_{k+1} tends to 1 and the iterates x_k overshoot 0 again and again: x_k changes sign after k = 36, 68,
100, 131, ..., and f(x_k) has local minima at k = 37, 69, 100, 132, 163, ..., about pi sqrt(kappa) ~ 31.4 steps
apart. The values f(x_100) ~ 2.05e-8 and f(x_200) ~ 6.7e-6 show that the method is not monotone, and
f(x_300) ~ 2.1e-6 (TestRateAndRestart). The bound 2L||x_0 - x*||^2/(k + 1)^2 = 400/(k + 1)^2 of
thm:nest-convex-rate holds. The program runs the method and checks these numbers."""

import math

from mhb.figlib import WIDE, figure

KAP, K = 100.0, 300


def run():
    x, y, t = [1.0, 1.0], [1.0, 1.0], 1.0
    xs, fs = [x[:]], [(x[0] ** 2 + KAP * x[1] ** 2) / 2]
    for _ in range(K):
        nx = [y[0] - y[0] / KAP, y[1] - y[1]]
        tn = (1 + math.sqrt(1 + 4 * t * t)) / 2
        y = [nx[i] + (t - 1) / tn * (nx[i] - x[i]) for i in range(2)]
        x, t = nx, tn
        xs.append(x[:])
        fs.append((x[0] ** 2 + KAP * x[1] ** 2) / 2)
    return xs, fs


XS, F = run()
assert all(F[k] <= 400 / (k + 1) ** 2 for k in range(1, K + 1))
assert [k for k in range(K) if XS[k][0] * XS[k + 1][0] < 0][:4] == [36, 68, 100, 131]
MINS = [k for k in range(1, K) if F[k] < F[k - 1] and F[k] < F[k + 1]]
assert MINS[:5] == [37, 69, 100, 132, 163]
assert abs(F[100] / 2.054e-8 - 1) < 1e-3 and abs(F[200] / 6.698e-6 - 1) < 1e-3 and abs(F[300] / 2.127e-6 - 1) < 1e-3
Y0, Y1 = -9.0, 2.0

ALT = ("A plot of values on a logarithmic scale, from 10^-9 to 100, against k from 0 to 300. A dashed curve, the "
       "bound 400/(k+1)^2, falls smoothly. Below it the values of Nesterov's method fall with deep dips about every "
       "31 steps; after the dip at k = 100 near 10^-8 the values rise again above 10^-4 and then dip again.")


@figure("c4-nest-ripples", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def ripples(c):
    c.view(-12, 325, Y0 - 0.9, Y1 + 0.5)
    c.axes(0, K, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="",
           xticks=[0, 100, 200, 300], yticks=[-8, -6, -4, -2, 0, 2],
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1", "10^{2}"])
    c.curve([(k, math.log10(400 / (k + 1) ** 2)) for k in range(1, K + 1)], color="series2", width=0.8,
            dash="dashed")
    c.polyline([(k, max(Y0, math.log10(F[k]))) for k in range(K + 1)], color="series1", width=1.1)
    c.label((230, math.log10(400 / 231**2)), r"400/(k+1)^2", pos="above right", color="series2")
    c.label((60, math.log10(F[60])), r"f(x_k)", pos="above right", color="series1")
