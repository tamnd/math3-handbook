"""C3, Chapter 11, fig:gmr-opening. GMRES on A x = b with A = D + beta N, where D = diag(linspace(1, 2, 100)), N is
the shift up, (N x)_i = x_{i+1}, and b has all entries 0.1, as in the Go test TestOpening. The three matrices have
the same eigenvalues, the diagonal of D. The program checks that the relative residual falls below 1e-10 at step 14
for beta = 0 and at step 33 for beta = 1, and that for beta = 2 it stays between 0.0138 and 0.017 from step 10 to
step 60."""

import math

import numpy as np

from _arn import ylog_axes
from _gmr import first_below, gmres
from mhb.figlib import WIDE, figure

D = np.linspace(1, 2, 100)
B = np.full(100, 0.1)


def op(beta):
    return lambda x: D * x + beta * np.concatenate([x[1:], [0.0]])


RES = {beta: gmres(op(beta), B, 100, 60)[0] for beta in (0, 1, 2)}
assert first_below(RES[0], 1e-10) == 14 and first_below(RES[1], 1e-10) == 33
assert all(0.0138 < RES[2][k] < 0.017 for k in range(10, 61))

ALT = ("A plot on a log scale of the GMRES residual against the step k from 0 to 60 for three matrices with the same "
       "eigenvalues 1 to 2. For beta = 0 the curve falls in a straight line to about 4 times 10^{-15} at step 19; "
       "for beta = 1 it falls more slowly and reaches 10^{-14} near step 53; for beta = 2 it drops to about 10^{-2} "
       "by step 10 and then stays flat.")


@figure("c3-gmr-opening", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def opening(c):
    ylog_axes(c, 0, 62, -16, 0.5, "k", "", [0, 10, 20, 30, 40, 50, 60], [-16, -12, -8, -4, 0], over=0.3)
    for beta, col, pos, at in ((0, "accent", "above right", 15), (1, "muted", "above right", 42), (2, "ink", "above", 45)):
        h = [max(v / RES[beta][0], 1e-16) for v in RES[beta]]
        c.polyline([(k, math.log10(v)) for k, v in enumerate(h)], color=col, width=1.0)
        c.label((at, math.log10(h[at])), rf"\beta = {beta}", pos=pos, size="footnotesize", color=col)
