"""P7, Chapter 10, fig:cgla-envelope. For shifts of the t law with 3 degrees of freedom: the bound Phi(h sqrt I - z) for the power at the
level 5 percent, and the limits for Wilcoxon's signed-rank test, the sign test and the t test. The slopes come from quadrature.
"""

from math import pi, sqrt
from statistics import NormalDist

from mhb.figlib import WIDE, figure, tint

C = 2 / (pi * sqrt(3))


def f(x):
    return C * (1 + x * x / 3) ** -2


def integral(g, n=20000):
    """The integral of g over the line by the substitution x = u/(1 - u^2)."""
    total = 0.0
    for i in range(n):
        u = -1 + (2 * i + 1) / n
        total += g(u / (1 - u * u)) * (1 + u * u) / (1 - u * u) ** 2
    return total * 2 / n


assert abs(integral(f) - 1) < 1e-6
VAR = integral(lambda x: x * x * f(x))
INFO = integral(lambda x: (4 * x / (3 + x * x)) ** 2 * f(x))
BOUND, RANK, SIGN, MEAN = sqrt(INFO), sqrt(12) * integral(lambda x: f(x) ** 2), 2 * f(0), 1 / sqrt(VAR)
for got, want in ((BOUND, 0.816), (RANK, 0.796), (SIGN, 0.735), (MEAN, 0.577)):
    assert abs(got - want) < 5e-4
Z = NormalDist().inv_cdf(0.95)

ALT = ("Four rising curves from the height 0.05 over h from 0 to 5. A wide pale curve is highest. A dashed curve lies on its lower edge, a "
       "dotted one is a little lower, and a thin solid one is clearly the lowest.")


@figure("p7-cgla-envelope", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def envelope(c):
    c.axes(0, 5, 0, 1, xlabel="h", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.05, 0.5, 1], over=0.12, zero="0")
    hs = [0.05 * i for i in range(101)]
    for slope, color, width, dash in ((BOUND, tint("accent", 0.45), 2.6, "solid"), (RANK, "ink", 0.9, "dashed"),
                                      (SIGN, "ink", 1.0, "dotted"), (MEAN, "ink", 0.6, "solid")):
        c.curve([(h, NormalDist().cdf(slope * h - Z)) for h in hs], color=color, width=width, dash=dash)
