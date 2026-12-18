"""N10, Chapter 10, fig:chao-sensitive. Sensitive dependence for the logistic map f(x) = 4 x (1 - x).

Two orbits start at x_0 = 0.3 and y_0 = 0.3 + 10^-10. The program iterates both in decimal arithmetic with 60
digits and plots log10 |x_n - y_n| for n = 0, ..., 45, with the dashed line log10(10^-10 2^n) of slope log10 2 for
comparison. The distance grows like 2^n on average, the rate log 2 of the Lyapunov exponent of the map, until it is
of the size of the interval near n = 32; after that it wanders below 1. The program checks that 90 digits give the
same distances to 10^-40, that the points lie at most 0.05 above the line up to n = 32, that the mean slope over
n <= 32 is within 0.05 of log10 2, and that the distance passes 0.4 by n = 32.
"""

import math
from decimal import Decimal, localcontext

from mhb.figlib import WIDE, figure

N = 45


def distances(prec):
    with localcontext() as ctx:
        ctx.prec = prec
        x = Decimal("0.3")
        y = x + Decimal("1e-10")
        out = []
        for _ in range(N + 1):
            out.append(abs(x - y))
            x, y = 4 * x * (1 - x), 4 * y * (1 - y)
    return out


D60, D90 = distances(60), distances(90)
assert all(abs(a - b) < Decimal("1e-40") for a, b in zip(D60, D90))
L = [math.log10(float(d)) for d in D60]
L2 = math.log10(2)
assert all(L[n] <= -10 + n * L2 + 0.05 for n in range(33))
assert abs((L[32] - L[0]) / 32 - L2) < 0.05
assert max(float(d) for d in D60[:33]) > 0.4
SX = 0.1       # the canvas shrinks n by SX

ALT = ("Dots for the logarithm to base 10 of the distance between two orbits against n from 0 to 45. They climb "
       "from minus 10 along a dashed straight line, a little below it at times, reach about 0 near n = 32 and then "
       "stay between minus 1.5 and 0.")


@figure("n10-chao-sensitive", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def sensitive(c):
    c.view(-0.6, SX * N + 0.5, -11.2, 1.4)
    c.axes(0, SX * N, -10.5, 0.5, xlabel="n", ylabel=r"\log_{10} |x_n - y_n|",
           xticks=[SX * k for k in (10, 20, 30, 40)], xticklabels=["10", "20", "30", "40"],
           yticks=[-10, -5, 0], yticklabels=["-10", "-5", "0"], origin=(0, -10.5), zero="", over=0.3)
    c.segment((0, -10), (SX * 10 / L2, 0), color="muted", dash="dashed")
    for n in range(N + 1):
        c.point((SX * n, L[n]), color="accent", r=1.5)
