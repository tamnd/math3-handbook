"""N3, Chapter 8, fig:cmap-picard-iterates.

The Picard iterates of y' = -2ty, y(0) = 1 on [0, 3/2]. From phi_0 = 1 the iterate phi_k is the Taylor polynomial
sum_(j <= k) (-t^2)^j/j! of the solution e^(-t^2). At t = 3/2 the values of phi_1, ..., phi_5 are -1.25, 1.28,
-0.62, 0.45 and -0.03, and e^(-9/4) = 0.105.

The method: the program runs the Picard step phi -> 1 - int_0^t 2s phi(s) ds exactly on the coefficients of the
polynomials, checks that it gives the Taylor polynomials, and checks the values at 3/2.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, style


def picard(coef):
    # coef[i] is the coefficient of t^i; the step integrates 2 s phi(s) from 0 to t.
    out = [F(0)] * (len(coef) + 2)
    out[0] = F(1)
    for i, a in enumerate(coef):
        out[i + 2] -= 2 * a / (i + 2)
    return out


PHI = [[F(1)]]
for _ in range(5):
    PHI.append(picard(PHI[-1]))
for k, coef in enumerate(PHI):
    taylor = [F(0)] * (2 * k + 1)
    for j in range(k + 1):
        taylor[2 * j] = F((-1) ** j, math.factorial(j))
    assert coef == taylor


def ev(coef, t):
    return sum(float(a) * t ** i for i, a in enumerate(coef))


assert [round(ev(PHI[k], 1.5), 2) for k in range(1, 6)] == [-1.25, 1.28, -0.62, 0.45, -0.03]
assert round(math.exp(-2.25), 3) == 0.105
TS = [1.5 * i / 300 for i in range(301)]
COLS = ("series1", "series2", "series3", "series4", "series5")
ALT = ("Axes with t from 0 to 1.5 and y from -1.3 to 1.3. A thick bell-shaped curve falls from 1 to about 0.1. "
       "Five thin curves start at 1 together with it. Near t = 0 they follow it, and near t = 1.5 they swing "
       "above and below it: the first down to -1.25, the second up to 1.28, and the later ones closer.")


@figure("n3-cmap-picard-iterates", size=(FULL * 0.65, 2.4), aspect="auto", alt=ALT)
def iterates(c):
    c.view(-0.2, 1.85, -1.45, 1.5)
    c.axes(0, 1.6, -1.35, 1.4, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[-1, 1])
    for k in range(1, 6):
        c.curve([(t, ev(PHI[k], t)) for t in TS], color=COLS[k - 1], width=0.8)
        c.label((1.5, ev(PHI[k], 1.5)), rf"\varphi_{k}", pos="below right" if k == 5 else "right", size="scriptsize", color=COLS[k - 1])
    c.curve([(t, math.exp(-t * t)) for t in TS], color="ink", width=style.CURVE)
    c.label((0.3, math.exp(-0.09)), "e^{-t^2}", pos="above right", size="scriptsize")
