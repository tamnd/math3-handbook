"""P1, Chapter 3, fig:rv-ecdf. The empirical distribution function of 20 waiting times against the true one.

Twenty points X_i = -ln(1 - U_i) come from uniform numbers U_i by the quantile transform. The step function F_n(x) is
the fraction of points at most x; the curve is F(x) = 1 - e^{-x}. The accent segment marks the largest gap
D = sup |F_n - F|, which the program finds at a sample point and checks on a fine grid.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N = 20
RNG = random.Random(5)
XS = sorted(-math.log(1 - RNG.random()) for _ in range(N))


def Fn(x):
    return sum(1 for v in XS if v <= x) / N


def F(x):
    return 1 - math.exp(-x) if x > 0 else 0.0


best = (0.0, 0.0, 0.0, 0.0)      # gap, x, F_n side, F
for i, x in enumerate(XS):
    for side in ((i + 1) / N, i / N):
        g = abs(side - F(x))
        if g > best[0]:
            best = (g, x, side, F(x))
D, XD, YN, YF = best
GRID = max(abs(Fn(k / 2000) - F(k / 2000)) for k in range(0, 12001))
assert GRID <= D + 1e-12 and D - GRID < 5e-3

ALT = ("A step function that rises by 1/20 at each of 20 points between 0 and about 2.9, and the smooth curve 1 - "
       "e^(-x) close to it. Small marks on the x axis show the 20 points. A short accent segment marks the place "
       "where the steps and the curve are farthest apart.")

H = 2.4
XM = max(4.0, XS[-1] + 0.4)


@figure("p1-ecdf", size=(FULL, 2.3), aspect="auto", alt=ALT)
def ecdf(c):
    c.axes(-0.2, XM, 0, H, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[H / 2, H], yticklabels=[r"\tfrac12", "1"],
           origin=(0, 0))
    c.function(lambda x: H * F(x), 0, XM, color="muted")
    xs = [0.0] + XS + [XM]
    for k in range(len(xs) - 1):
        c.segment((xs[k], H * k / N), (xs[k + 1], H * k / N), color="ink", width=style.VECTOR)
    for k, x in enumerate(XS):
        c.construction((x, H * k / N), (x, H * (k + 1) / N))
        c.tick((x, 0), (0, 1), length=4, color="ink")
    c.segment((XD, H * YN), (XD, H * YF), color="accent", width=2.0)
    c.label((XD, H * (YN + YF) / 2), "D", pos="below right", color="accent", gap=4)
    c.label((XM, H * F(XM)), "F", pos="below", color="muted", gap=4)
    c.label((XS[-1] + 0.05, H), "F_{20}", pos="above")
