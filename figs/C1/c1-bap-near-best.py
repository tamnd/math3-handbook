"""C1, Chapter 4, fig:bap-near-best. The best error E_n against the error of the Chebyshev interpolant.

For e^x (n = 1, ..., 12) and Runge's function 1/(1 + 25x^2) (even n = 2, ..., 40), both on [-1, 1], the program
runs the Remez algorithm for E_n and samples the error of the interpolant p_n at the n + 1 points cos(j pi/n) on
a grid of 20001 points. It checks that E_n <= ||f - p_n|| <= (1 + Lambda_n) E_n with the bound
Lambda_n <= (2/pi) log(n + 1) + 1 of Section 4.6, and that for e^x the ratio is near 2 (the Go example of the
section prints it).
"""

import math

import numpy as np

from _bap import cheb_coeffs, clenshaw, remez
from _c1 import logaxes
from mhb.figlib import FULL, figure, style

X = np.linspace(-1, 1, 20001)


def runge(x):
    return 1 / (1 + 25 * np.asarray(x, float) ** 2)


def row(f, n):
    _, _, best, _ = remez(f, n, rel=1e-9, steps=60)
    interp = float(np.abs(f(X) - clenshaw(cheb_coeffs(f, n), X)).max())
    return best, interp


NE = list(range(1, 13))
NR = list(range(2, 41, 2))
EXP = {n: row(np.exp, n) for n in NE}
RUN = {n: row(runge, n) for n in NR}
for table in (EXP, RUN):
    for n, (best, interp) in table.items():
        assert best <= interp * (1 + 1e-9) and interp <= (2 + 2 / math.pi * math.log(n + 1)) * best
assert all(1.7 < EXP[n][1] / EXP[n][0] < 2.05 for n in NE if n <= 10)

ALT = ("A plot against n from 0 to 40 on a scale of powers of ten from 10^-16 to 1. For e^x the dots for the best "
       "error and the hollow dots for the Chebyshev interpolant fall steeply together and reach about 10^-13 by n = "
       "12. For Runge's function, in the accent colour, both fall slowly along straight lines to about 10^-4 at n = "
       "40. In both cases the interpolant error is at most about twice the best error.")


@figure("c1-bap-near-best", size=(FULL, 2.2), aspect="auto", alt=ALT)
def near_best(c):
    logaxes(c, 0, 40, -16, 0, xlabel="n", xticks=[0, 10, 20, 30, 40], yticks=[-16, -12, -8, -4, 0], xlog=False,
            xticklabels=["0", "10", "20", "30", "40"], over=1)
    for table, col in ((EXP, "ink"), (RUN, "accent")):
        c.polyline([(n, math.log10(v[1])) for n, v in table.items()], color=col, width=style.CONSTR)
        for n, (best, interp) in table.items():
            c.point((n, math.log10(best)), r=1.4, color=col)
            c.point((n, math.log10(interp)), r=1.6, color=col, hollow=True)
    c.label((12, math.log10(EXP[12][0])), r"e^x", pos="right", size="footnotesize", gap=4)
    c.label((40, math.log10(RUN[40][1])), r"1/(1 + 25x^2)", pos="above left", size="footnotesize", color="accent",
            gap=5)
