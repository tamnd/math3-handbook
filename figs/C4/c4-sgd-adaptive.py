"""C4, Chapter 11, fig:sgd-adaptive. SGD, AdaGrad and Adam on a badly scaled least squares problem in two variables.

The problem is RandomLeastSquares with n = 1000, the column scales (1, 0.05), x° = (1, 10), the noise 0.05 and the
seed 4, as in TestAdaptive of examples/C4/stochastic. The Hessian A^T A/n has the eigenvalues 0.000818832 and
0.343549, a condition number of 419.56, and max ||a_i||^2 = 1.00170. From x_0 = 0, where f - f* = 0.209271, each
method runs 20000 steps for each of the seeds 1 to 50, and the curves are the means of f(x_k) - f*. SGD with the step
0.5 is at 2.02 10^-2 after 1000 steps and reaches its floor 4.4 10^-5 near k = 10^4. AdaGrad with the step 0.5 is at
3.24 10^-5 after 1000 steps. Adam with the step 0.05 and beta_1 = 0.9, beta_2 = 0.999 is at 6.69 10^-5 after 1000
steps and then rises to 3.30 10^-4 at k = 20000, a floor set by its constant step. The program checks these numbers."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4sgd import adaptive_runs, least_squares, ls_solution, ls_value

A, B = least_squares(1000, [1.0, 0.05], [1.0, 10.0], 0.05, 4)
XS, H, FSTAR = ls_solution(A, B)
EV = np.linalg.eigvalsh(H)
AT = sorted(set(np.round(np.concatenate([np.logspace(0, 4, 41), np.logspace(4, math.log10(20000), 5)])).astype(int)
                .tolist()))
SEEDS = range(1, 51)
RUNS = {m: adaptive_runs(A, B, m, p, 20000, SEEDS, AT) for m, p in (("sgd", 0.5), ("adagrad", 0.5), ("adam", 0.05))}


def near(x, y, rel=2e-3):
    return abs(x / y - 1) < rel


assert near(EV[0], 0.000818832, 1e-5) and near(EV[1], 0.343549, 1e-5) and near(EV[1] / EV[0], 419.56, 1e-4)
assert near(float(np.max(np.sum(A**2, 1))), 1.00170, 1e-5) and near(ls_value(A, B, np.zeros(2)) - FSTAR, 0.209271, 1e-5)
assert near(RUNS["sgd"][1000], 2.02e-2) and near(RUNS["sgd"][10000], 4.41e-5) and near(RUNS["sgd"][20000], 4.17e-5)
assert near(RUNS["adagrad"][1000], 3.24e-5)
assert near(RUNS["adam"][1000], 6.69e-5) and near(RUNS["adam"][20000], 3.30e-4)

ALT = ("A plot of the mean gap f(x_k) - f* over 50 runs against k from 1 to 20000, both on logarithmic scales, for "
       "three methods on a least squares problem with the condition number 420. The SGD curve stays above 10^-2 for "
       "the first 1000 steps and then falls to 4 10^-5 near k = 10^4. The AdaGrad curve falls much earlier and is "
       "near 3 10^-5 at k = 1000. The Adam curve falls as early, to 7 10^-5 at k = 1000, and then rises a little "
       "and stays near 2 10^-4.")

COLS = {"sgd": "series2", "adagrad": "series1", "adam": "series3"}
NAMES = {"sgd": r"\text{SGD}", "adagrad": r"\text{AdaGrad}", "adam": r"\text{Adam}"}


@figure("c4-sgd-adaptive", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def adaptive(c):
    Y0 = -6.0
    xmax = math.log10(20000)
    c.view(-0.3, 5.6, Y0 - 1.0, 0.7)
    c.axes(0, xmax, Y0, 0, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.3,
           xticks=[0, 1, 2, 3, 4], xticklabels=["1", "10", "10^2", "10^3", "10^4"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for m, D in RUNS.items():
        c.curve([(math.log10(k), math.log10(D[k])) for k in AT], color=COLS[m], width=1.1)
    c.label((xmax, math.log10(RUNS["sgd"][20000])), NAMES["sgd"], pos="right", color=COLS["sgd"], size="footnotesize")
    c.label((xmax, math.log10(RUNS["adagrad"][20000])), NAMES["adagrad"], pos="right", color=COLS["adagrad"],
            size="footnotesize")
    c.label((xmax, math.log10(RUNS["adam"][20000])), NAMES["adam"], pos="right", color=COLS["adam"],
            size="footnotesize")
