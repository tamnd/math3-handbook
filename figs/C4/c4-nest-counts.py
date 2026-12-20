"""C4, Chapter 7, fig:nest-counts. The steps to reach 10^{-6} against the condition number.

On the valley f(x, y) = (x^2 + kappa y^2)/2 from (1, 1), with L = kappa and mu = 1, gradient descent with the step
1/L and Nesterov's method with the constant momentum (sqrt(kappa) - 1)/(sqrt(kappa) + 1) (alg:nest-agd-strong) run
until f(x_k) < 10^{-6}, for kappa = 10^{j/4}, j = 4, ..., 16. For kappa = 10, 100, 1000 and 10^4 the counts are 63,
653, 6558, 65609 for gradient descent and 23, 84, 275, 880 for Nesterov's method (TestCountsKappa). On logarithmic
axes the counts of gradient descent lie on a line of slope 1 and those of Nesterov's method near a line of slope 1/2.
The program runs both methods, checks the counts and the slopes between kappa = 100 and kappa = 10^4."""

import math

from mhb.figlib import WIDE, figure

EPS = 1e-6


def gd_count(kap):
    # with t = 1/kappa the first step removes y, then f = (1 - 1/kappa)^{2k}/2
    x, y, k = 1.0, 1.0, 0
    while (x * x + kap * y * y) / 2 >= EPS:
        x, y, k = x - x / kap, 0.0, k + 1
    return k


def agd_count(kap):
    b = (math.sqrt(kap) - 1) / (math.sqrt(kap) + 1)
    x, y = [1.0, 1.0], [1.0, 1.0]
    k = 0
    while (x[0] ** 2 + kap * x[1] ** 2) / 2 >= EPS:
        nx = [y[0] - y[0] / kap, y[1] - y[1]]
        y = [nx[i] + b * (nx[i] - x[i]) for i in range(2)]
        x, k = nx, k + 1
    return k


KAPS = [10 ** (j / 4) for j in range(4, 17)]
GD = [gd_count(k) for k in KAPS]
AGD = [agd_count(k) for k in KAPS]
assert [GD[i] for i in (0, 4, 8, 12)] == [63, 653, 6558, 65609]
assert [AGD[i] for i in (0, 4, 8, 12)] == [23, 84, 275, 880]
assert abs(math.log10(GD[12] / GD[4]) / 2 - 1) < 0.01
assert abs(math.log10(AGD[12] / AGD[4]) / 2 - 0.5) < 0.05

ALT = ("A plot on logarithmic axes with the condition number kappa from 10 to 10^4 across and the number of steps "
       "from 10 to 10^5 up. The dots of gradient descent lie on a straight line of slope 1, from 63 to 65609. The "
       "dots of Nesterov's method lie near a line of slope 1/2, from 23 to 880.")


@figure("c4-nest-counts", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def counts(c):
    c.view(0.75, 4.35, 0.6, 5.25)
    c.axes(1, 4, 1, 5, xlabel=r"\kappa", ylabel="", origin=(1, 1), zero="",
           xticks=[1, 2, 3, 4], xticklabels=["10", "10^{2}", "10^{3}", "10^{4}"],
           yticks=[1, 2, 3, 4, 5], yticklabels=["10", "10^{2}", "10^{3}", "10^{4}", "10^{5}"])
    for vals, col in ((GD, "series1"), (AGD, "series2")):
        pts = [(math.log10(k), math.log10(v)) for k, v in zip(KAPS, vals)]
        c.polyline(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, color=col, r=1.3)
    c.label((2.5, math.log10(GD[6])), r"\text{gradient descent}", pos="above left", color="series1")
    c.label((3.0, math.log10(AGD[8])), r"\text{Nesterov}", pos="below right", color="series2")
