"""C4, Chapter 11, fig:sgd-two-phases. The two phases of SGD with a constant step on the mean example.

The data are MeanData(1000, 1) of examples/C4/stochastic: abar = -0.0362309 and sigma^2 = 0.328754. From x_0 = 3, so
e_0 = (x_0 - abar)^2 = 9.21870, the constant step alpha gives the exact mean square error
E(x_k - abar)^2 = (1 - alpha)^(2k) e_0 + F (1 - (1 - alpha)^(2k)) with the noise floor F = alpha sigma^2/(2 - alpha)
(prop:sgd-mean-example). The floors are 0.0173028, 0.00165203 and 0.000164459 for alpha = 0.1, 0.01 and 0.001. The
steps 1/(k + 1) give sigma^2/k. The program also runs 1000 runs with the seeds 1 to 1000 (all four rules use the same
indices in a run) and checks that the mean of (x_k - abar)^2 over the runs is within 10% of the formula at
k = 10, 100, 1000, 10000 and 100000, as TestNoiseFloor does at k = 1000 for alpha = 0.1."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4sgd import VRand, mean_data

A, ABAR, S2 = mean_data(1000, 1)
E0 = (3 - ABAR) ** 2
ALPHAS = (0.1, 0.01, 0.001)
AT = (10, 100, 1000, 10000, 100000)


def floor(al):
    return al * S2 / (2 - al)


def exact(al, k):
    q = (1 - al) ** (2 * k)
    return q * E0 + floor(al) * (1 - q)


v = VRand(range(1, 1001))
X = {al: np.full(1000, 3.0) for al in ALPHAS}
XM = np.full(1000, 3.0)
MC = {al: {} for al in ALPHAS + (0,)}
for k in range(AT[-1]):
    ai = A[v.intn(1000)]
    for al in ALPHAS:
        X[al] = X[al] - al * (X[al] - ai)
    XM = XM - (XM - ai) / (k + 1)
    if k + 1 in AT:
        for al in ALPHAS:
            MC[al][k + 1] = float(np.mean((X[al] - ABAR) ** 2))
        MC[0][k + 1] = float(np.mean((XM - ABAR) ** 2))

assert abs(E0 - 9.21870) < 1e-5
assert [round(floor(al), 9) for al in ALPHAS] == [0.017302828, 0.001652029, 0.000164459]
for k in AT:
    assert abs(MC[0][k] / (S2 / k) - 1) < 0.1
    for al in ALPHAS:
        assert abs(MC[al][k] / exact(al, k) - 1) < 0.1

COLS = {0.1: "series1", 0.01: "series2", 0.001: "series3"}

ALT = ("A plot of the mean square error E(x_k - abar)^2 against k from 1 to 100000, both on logarithmic scales. Three "
       "curves for the constant steps 0.1, 0.01 and 0.001 start near 9, stay flat for a while, fall steeply, and then "
       "level off at the floors 0.017, 0.0017 and 0.00016, drawn as dotted lines. The larger the step, the earlier "
       "the fall and the higher the floor. A dashed line of slope -1 for the steps 1/(k + 1) passes below all three "
       "floors in the end. Dots mark Monte Carlo means over 1000 runs and lie on the curves.")


@figure("c4-sgd-two-phases", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def phases(c):
    Y0 = -6.0
    c.view(-0.3, 5.9, Y0 - 1.0, 1.8)
    c.axes(0, 5, Y0, 1, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.3,
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    ks = np.unique(np.round(np.logspace(0, 5, 400)).astype(int))
    c.curve([(math.log10(k), math.log10(S2 / k)) for k in ks], color="ink", width=0.8, dash="dashed")
    for al in ALPHAS:
        lf = math.log10(floor(al))
        c.segment((0, lf), (5, lf), color="muted", width=0.4, dash="dotted")
        c.curve([(math.log10(k), math.log10(exact(al, k))) for k in ks], color=COLS[al], width=1.1)
        for k in AT:
            c.point((math.log10(k), math.log10(MC[al][k])), color=COLS[al], r=1.3)
    for k in AT:
        c.point((math.log10(k), math.log10(MC[0][k])), color="ink", r=1.3)
    c.label((5, math.log10(floor(0.1))), r"\alpha = 0.1", pos="right", color="series1", size="footnotesize")
    c.label((5, math.log10(floor(0.01))), r"\alpha = 0.01", pos="right", color="series2", size="footnotesize")
    c.label((5, math.log10(floor(0.001))), r"\alpha = 0.001", pos="right", color="series3", size="footnotesize")
    c.label((4.3, math.log10(S2) - 4.3), r"\sigma^2/k", pos="below left", size="footnotesize")
