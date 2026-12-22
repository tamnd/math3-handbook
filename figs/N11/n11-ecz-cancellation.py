"""N11, Chapter 7, fig:ecz-cancellation. T_12 of two functions on the unit square, along the diagonal ray.

The integral of the mixed derivative of Phi over a rectangle is a sum of four values of Phi. The program checks this
closed form against the midpoint rule and the two slopes -2 and -3 on log scales.
"""

import math

from mhb.figlib import FULL, figure


def phi(x, y):
    return -math.log(x * x + y * y) / (4 * math.pi)


def box(x, y, a, b, c, d):
    """The integral of K(x - s, y - t) over a < s < b, c < t < d."""
    return phi(x - a, y - c) - phi(x - b, y - c) - phi(x - a, y - d) + phi(x - b, y - d)


def one_sign(r):
    h = r / math.sqrt(2)
    return box(h, h, -0.5, 0.5, -0.5, 0.5)


def mean_zero(r):
    h = r / math.sqrt(2)
    return box(h, h, -0.5, 0, -0.5, 0.5) - box(h, h, 0, 0.5, -0.5, 0.5)


M = 100
P = 2 / math.sqrt(2)
for F, SIGN in ((one_sign, lambda s: 1), (mean_zero, lambda s: 1 if s < 0 else -1)):
    TOTAL = 0.0
    for I in range(M):
        for J in range(M):
            S, U = (I + 0.5) / M - 0.5, (J + 0.5) / M - 0.5
            X, Y = P - S, P - U
            TOTAL += SIGN(S) * X * Y / (math.pi * (X * X + Y * Y) ** 2) / M ** 2
    assert abs(TOTAL - F(2)) < 1e-4, (TOTAL, F(2))
for F, SLOPE in ((one_sign, -2), (mean_zero, -3)):
    assert abs(math.log(F(60) / F(30)) / math.log(2) - SLOPE) < 0.03
assert all(mean_zero(1 + k / 10) < 0 for k in range(600))

ALT = ("Logarithmic axes, the distance r from 1 to 64 and values from 10^-7 to 1. A dashed line falls with the slope "
       "-2. A solid line starts a little lower and falls with the slope -3, so it is far below at r = 64.")


@figure("n11-ecz-cancellation", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def draw(c):
    rs = [i / 20 for i in range(0, 121)]
    c.axes(0, 6, -7, 0, xlabel="r", ylabel=r"\lvert Tb \rvert", origin=(0, -7), xticks=[0, 1, 2, 3, 4, 5, 6],
           xticklabels=["1", "2", "4", "8", "16", "32", "64"], yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.35)
    c.path([(x, math.log10(abs(one_sign(2 ** x)))) for x in rs], color="ink", width=1.1, dash="dashed")
    c.path([(x, math.log10(abs(mean_zero(2 ** x)))) for x in rs], color="accent", width=1.3)
    c.label((4.4, math.log10(one_sign(2 ** 4.4))), "r^{-2}", pos="above right")
    c.label((3.6, math.log10(-mean_zero(2 ** 3.6))), "r^{-3}", pos="below left")
