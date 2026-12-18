"""C3, Chapter 10, fig:arn-restart. The implicitly restarted Lanczos method for the five largest eigenvalues of
A = diag(1, ..., 100) from the vector of ones, with m = 15 and p = 10 shifts, as in the Go test TestIRLM.

(a) The filter polynomial psi(t) = (t - mu_1) ... (t - mu_10) of the first restart, scaled by psi(100), whose roots
mu_i are the ten smallest Ritz values of T_15. The program checks that |psi(t)/psi(100)| <= 0.013 on [1, 80], so
the restart keeps less than 1.3 percent of each component of the start vector along an eigenvector with eigenvalue
below 80, compared with the one along the top eigenvector. (b) The errors of the five wanted Ritz values after each
restart. The program checks that the method stops after 16 restarts with the five errors below 1e-12, at the cost
of 15 + 16 * 10 = 175 products with A."""

import math

import numpy as np

from _arn import diag_op, irlm, ylog_axes
from mhb.figlib import WIDE, figure

D = np.arange(1, 101.0)
HIST, SHIFTS = irlm(diag_op(D), np.ones(100), 5, 10)
assert len(SHIFTS) == 16 and all(abs(HIST[-1][-1 - i] - (100 - i)) < 1e-12 for i in range(5))
assert 15 + 10 * len(SHIFTS) == 175
MU = SHIFTS[0]


def psi(t):
    return float(np.prod([(t - m) / (100 - m) for m in MU]))


TS = [1 + 99 * i / 4000 for i in range(4001)]
assert max(abs(psi(t)) for t in TS if t <= 80) <= 0.013
ERR = [[max(abs(h[-1 - i] - (100 - i)), 1e-16) for i in range(5)] for h in HIST]

ALT = ("Two panels. (a) A plot on a log scale of |psi(t)/psi(100)| for t from 1 to 100: the curve dips to 0 at the "
       "ten shifts, marked as dots between 1 and 79, stays below about 10^{-2} up to 80, and rises steeply to 1 "
       "at 100. (b) The errors of the five wanted Ritz values on a log scale against the restart from 0 to 16, "
       "falling from between 0.2 and 17 to the level of rounding, the top eigenvalue first.")


@figure("c3-arn-restart", size=(WIDE, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def restart(a, b):
    ylog_axes(a, 0, 101, -8, 0.3, "t", "", [1, 50, 80, 100], [-8, -4, 0], over=0.3)
    run = []
    for t in TS:
        v = abs(psi(t))
        if v > 1e-8:
            run.append((t, math.log10(v)))
        elif run:
            a.path(run, color="accent", width=0.9)
            run = []
    a.path(run, color="accent", width=0.9)
    for m in MU:
        a.point((m, -8), r=1.4, color="ink")
    a.caption = r"$|\psi(t)/\psi(100)|$"
    ylog_axes(b, 0, 17, -16, 2, "", "", [0, 4, 8, 12, 16], [-16, -12, -8, -4, 0], over=0.3)
    for i, k in enumerate((0.95, 0.8, 0.65, 0.5, 0.35)):
        b.polyline([(r, math.log10(e[i])) for r, e in enumerate(ERR)], color="accent", width=0.4 + k)
    b.caption = "errors against the restart"
