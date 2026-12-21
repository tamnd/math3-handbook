"""C4, Chapter 11, fig:sgd-rates. The mean gap of SGD against k on logarithmic scales: decreasing steps and constant
steps.

The problem is RandomLeastSquares(1000, 10, 1) of fig:sgd-opening, with mu = 0.0208277 and f* = 0.0407933. Each curve
is the mean of f(x_k) - f* over 100 runs with the seeds 1 to 100, all from x_0 = 0. The steps
alpha_k = 1/(mu (k + k_0)) with k_0 = 1/(0.1 mu) = 480.129 start at 0.1 and follow thm:sgd-strong-rate. Their mean gap
is 3.797 10^-3 at k = 1000, 1.338 10^-4 at k = 10^4 and 1.192 10^-5 at k = 10^5: it falls by a factor 11.2 over the
last decade, close to the slope -1 of the dashed line, drawn a factor 3 below the curve. The constant step 0.1 reaches a floor near 2 10^-3 (the mean
over the recorded k >= 10^4 is 2.04 10^-3), and the constant step 0.01 a floor near 2 10^-4 (1.98 10^-4 over
k >= 3 10^4), ten times lower and reached ten times later (thm:sgd-constant-step). The program checks these numbers."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

from _c4sgd import least_squares, ls_runs, ls_solution, scales

A, B = least_squares(1000, scales(10), [1.0] * 10, 0.5, 1)
XS, H, FSTAR = ls_solution(A, B)
MU = float(np.linalg.eigvalsh(H)[0])
K0 = 1 / (0.1 * MU)
AT = sorted(set(np.round(np.logspace(0, 5, 61)).astype(int).tolist()))
SEEDS = range(1, 101)
X0 = np.zeros(10)
DEC = ls_runs(A, B, X0, lambda k: 1 / (MU * (k + K0)), 100000, SEEDS, AT)
C1 = ls_runs(A, B, X0, lambda k: 0.1, 100000, SEEDS, AT)
C2 = ls_runs(A, B, X0, lambda k: 0.01, 100000, SEEDS, AT)

assert abs(MU - 0.0208277) < 1e-7 and abs(K0 - 480.129) < 1e-3


def near(x, y, rel=1e-3):
    return abs(x / y - 1) < rel


assert near(DEC[1000], 3.797e-3) and near(DEC[10000], 1.338e-4) and near(DEC[100000], 1.192e-5)
assert abs(DEC[10000] / DEC[100000] - 11.2) < 0.05
assert near(float(np.mean([C1[k] for k in AT if k >= 10000])), 2.04e-3, 5e-3)
assert near(float(np.mean([C2[k] for k in AT if k >= 30000])), 1.98e-4, 5e-3)

ALT = ("A plot of the mean gap E f(x_k) - f* over 100 runs against k from 1 to 100000, both on logarithmic scales. "
       "The curve for the decreasing steps 1/(mu (k + k_0)) falls slowly at first and then along a straight line of "
       "slope -1, parallel to a dashed guide line, to 1.2 10^-5. The curve for the constant step 0.1 falls fast and stops near "
       "2 10^-3. The curve for the constant step 0.01 falls later and stops near 2 10^-4.")


def pts(D):
    return [(math.log10(k), math.log10(D[k])) for k in AT]


@figure("c4-sgd-rates", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def rates(c):
    Y0 = -6.0
    c.view(-0.3, 5.9, Y0 - 1.0, 0.7)
    c.axes(0, 5, Y0, 0, xlabel="k", ylabel="", origin=(0, Y0), zero="", over=0.3,
           xticks=[0, 1, 2, 3, 4, 5], xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    top = DEC[100000] * 100000 / 3
    c.curve([(t, math.log10(top) - t) for t in np.linspace(2.5, 5, 30)], color="ink", width=0.6, dash="dashed")
    c.curve(pts(C1), color="series2", width=1.1)
    c.curve(pts(C2), color="series3", width=1.1)
    c.curve(pts(DEC), color="series1", width=1.1)
    c.label((5, math.log10(C1[100000])), r"\alpha = 0.1", pos="right", color="series2", size="footnotesize")
    c.label((5, math.log10(C2[100000])), r"\alpha = 0.01", pos="right", color="series3", size="footnotesize")
    c.label((5, math.log10(DEC[100000])), r"\alpha_k = \frac{1}{\mu (k + k_0)}", pos="right", color="series1",
            size="footnotesize")
    c.label((3.3, math.log10(top) - 3.3), r"\text{slope } {-1}", pos="below left", size="footnotesize")
