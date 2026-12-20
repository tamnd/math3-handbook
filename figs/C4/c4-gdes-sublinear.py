"""C4, Chapter 6, fig:gdes-sublinear. The rate 1/k on a convex function that is not strongly convex in practice.

f(x) = sum_{i=0}^{29} 2^{-i} x_i^2 / 2 on R^30 has L = 1 and mu = 2^{-29}. Gradient descent with t = 1/L = 1 from
x_0 = (1, ..., 1) gives x_i = (1 - 2^{-i})^k, so f(x_k) = sum_i 2^{-i} (1 - 2^{-i})^{2k} / 2, while f* = 0. The bound
of thm:gdes-convex-rate is L ||x_0 - x*||^2/(2k) = 15/k. On log-log axes both are lines of slope -1 for large k:
k f(x_k) is 0.238 at k = 1, 0.3435 at 10, 0.3589 at 100, 0.3605 at 1000 and 0.3606 at 10^4 and 10^5 (the numbers of
TestConvexRate in examples/C4/gradient). The program checks these numbers and the bound."""

import math

from mhb.figlib import WIDE, figure

W = [2.0 ** -i for i in range(30)]


def fk(k):
    return sum(w * (1 - w) ** (2 * k) for w in W) / 2


assert abs(fk(0) - sum(W) / 2) < 1e-12
for k, v in ((1, 0.2381), (10, 0.3435), (100, 0.3589), (1000, 0.3605), (10**4, 0.3606), (10**5, 0.3606)):
    assert abs(k * fk(k) - v) < 6e-5, (k, k * fk(k))
    assert fk(k) <= 15 / k
KS = sorted({round(10 ** (j / 40)) for j in range(0, 201)})
Y0, Y1 = -6.0, 1.5

ALT = ("A plot on logarithmic axes with k from 1 to 100000 across and values from 10^-6 to 10 up. A dashed straight "
       "line, the bound 15/k, falls with slope -1. Below it a solid curve, the values f(x_k), bends at first and then "
       "runs parallel to the dashed line, about 40 times lower.")


@figure("c4-gdes-sublinear", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def sublinear(c):
    c.view(-0.4, 5.5, Y0 - 0.6, Y1 + 0.4)
    c.axes(0, 5, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="",
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["1", "10", "10^{2}", "10^{3}", "10^{4}", "10^{5}"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    c.polyline([(0, math.log10(15)), (5, math.log10(15) - 5)], color="series2", width=1.0, dash="dashed")
    c.curve([(math.log10(k), math.log10(fk(k))) for k in KS], color="series1", width=1.2)
    c.label((1.6, math.log10(15) - 1.6), r"15/k", pos="above right", color="series2")
    c.label((3.0, math.log10(fk(1000))), r"f(x_k)", pos="below left", color="series1")
