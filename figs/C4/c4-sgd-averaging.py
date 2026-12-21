"""C4, Chapter 11, fig:sgd-averaging. The last iterate against the average of the iterates, for SGD with a constant
step on least squares.

The problem is RandomLeastSquares(1000, 10, 1) of fig:sgd-opening, a strongly convex quadratic with mu = 0.0208277.
SGD runs with the constant step 0.1 from x_0 = 0, and xbar_k = (x_1 + ... + x_k)/k is the average of its iterates
(def:sgd-average). Each curve is the mean of the gap over 100 runs with the seeds 1 to 100. The gap of the last
iterate x_k stops near 2 10^-3: it is 2.13 10^-3 at k = 10^5. The gap of the average keeps falling: it is 9.97 10^-3
at k = 1000, 1.487 10^-4 at k = 10^4 and 5.75 10^-6 at k = 10^5, a fall by 25.9 over the last decade, where the
part 1/k^2 from the start still counts. The program checks these numbers."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4sgd import least_squares, ls_runs, ls_solution, scales

A, B = least_squares(1000, scales(10), [1.0] * 10, 0.5, 1)
XS, H, FSTAR = ls_solution(A, B)
AT = sorted(set(np.round(np.logspace(0, 5, 61)).astype(int).tolist()))
SEEDS = range(1, 101)
LAST = ls_runs(A, B, np.zeros(10), lambda k: 0.1, 100000, SEEDS, AT)
AVG = ls_runs(A, B, np.zeros(10), lambda k: 0.1, 100000, SEEDS, AT, average=True)


def near(x, y, rel=1e-3):
    return abs(x / y - 1) < rel


assert near(LAST[100000], 2.13e-3, 5e-3)
assert near(AVG[1000], 9.97e-3) and near(AVG[10000], 1.487e-4) and near(AVG[100000], 5.75e-6, 2e-3)
assert abs(AVG[10000] / AVG[100000] - 25.9) < 0.05

ALT = ("A plot of the mean gap over 100 runs against k from 1 to 100000, both on logarithmic scales, for SGD with "
       "the constant step 0.1. The curve of the last iterate falls fast and then stays near 2 10^-3. The curve of the "
       "average of the iterates falls more slowly at first, crosses below the other between k = 10^3 and 10^4, and keeps falling "
       "to 6 10^-6 at k = 100000.")


def pts(D):
    return [(math.log10(k), math.log10(D[k])) for k in AT]


@figure("c4-sgd-averaging", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def averaging(c):
    Y0 = -6.0
    c.view(-0.3, 5.9, Y0 - 1.0, 0.7)
    c.axes(0, 5, Y0, 0, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.3,
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    c.curve(pts(LAST), color="series2", width=1.1)
    c.curve(pts(AVG), color="series1", width=1.1)
    c.label((5, math.log10(LAST[100000])), r"x_k", pos="right", color="series2")
    c.label((5, math.log10(AVG[100000])), r"\bar x_k", pos="right", color="series1")
