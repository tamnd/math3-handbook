"""T3, Chapter 5, fig:anpr-lower-bound. S(x), the sum of r(n) e^(-n/x), for the character chi_{-163}.

The program checks that r(n) >= 0, that r(n) is 1 at the squares and 0 at the other numbers below 41, that S(x) is greater
than the sum over the squares, and that S(x) is within 0.6 of x L(1, chi) for x >= 25."""

import numpy as np

from _anch import MOD163, lvalue
from mhb.figlib import FULL, figure

M = 4000
R = np.zeros(M + 1)
for d in range(1, M + 1):
    R[d::d] += MOD163[d % 163]
assert R.min() >= 0 and all(R[n] == (round(n ** 0.5) ** 2 == n) for n in range(1, 41))
ONE = float(lvalue([1 + 1e-7], MOD163)[0].real)
n = np.arange(1, M + 1)
SQ = np.arange(1, 64) ** 2


def total(x):
    return float((R[1:] * np.exp(-n / x)).sum())


def squares(x):
    return float(np.exp(-SQ / x).sum())


X = np.linspace(0.25, 70, 160)
DOTS = np.concatenate([[1, 2, 3.5], np.arange(5, 71, 2.5)])
assert all(total(x) > squares(x) for x in X[4:]) and abs(ONE - 0.246069) < 2e-6
assert max(abs(total(x) - x * ONE) for x in np.linspace(25, 70, 46)) < 0.6
print(max(abs(total(x) - x * ONE) for x in np.linspace(25, 70, 46)), total(70), squares(70), total(10), squares(10))
ALT = ("The horizontal axis is x from 0 to 70. A solid line goes from 0 to %.1f. The dots of S(x) follow the dashed curve "
       "of the squares up to about x = 10, above the line, and then leave it and follow the line. The dashed curve bends "
       "down and ends near %.1f." % (70 * ONE, squares(70)))


@figure("t3-anpr-lower-bound", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def lower_bound(c):
    c.axes(0, 70, 0, 18, xlabel="x", ylabel="", xticks=[10, 20, 30, 40, 50, 60, 70], yticks=[5, 10, 15], over=2, zero="0")
    c.curve([(0, 0), (70, 70 * ONE)], color="series1", dash="solid", width=1.1)
    c.curve([(0, 0)] + [(x, squares(x)) for x in X], color="series2", dash="dashed", width=1.2)
    for x in DOTS:
        c.point((x, total(x)), color="ink", r=1.5)
    c.label((58, 58 * ONE), r"x\,L(1, \chi)", pos="above left", color="series1", size="small")
    c.label((58, squares(58)), r"\sum_m e^{-m^2/x}", pos="below", color="series2", size="small", gap=4)
    c.label((12.5, total(12.5)), "S(x)", pos="above left", color="ink", size="small", gap=3)
