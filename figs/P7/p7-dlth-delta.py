"""P7, Chapter 6, fig:dlth-delta. The normal law with the mean 1 and the standard deviation 0.2 goes through the curve 1/t. The
program draws the density of the result, f(1/y)/y^2, and the normal density with the slope -1 of the tangent. It compares
the chance that the result is above 1.4 with the one of the tangent.
"""

import math
from statistics import NormalDist

from mhb.figlib import WIDE, figure

T = NormalDist(1, 0.2)


def image(y):
    return T.pdf(1 / y) / y**2


STEP = 1e-4
TOTAL = STEP * sum(image(0.3 + STEP * (i + 0.5)) for i in range(97000))
assert abs(TOTAL - (T.cdf(1 / 0.3) - T.cdf(0.1))) < 1e-5
ABOVE = STEP * sum(image(1.4 + STEP * (i + 0.5)) for i in range(86000))
assert abs(ABOVE - (T.cdf(1 / 1.4) - T.cdf(0.1))) < 1e-5 and ABOVE > 3 * (1 - T.cdf(1.4))

SCALE = 0.16
XS = [0.35 + 0.01 * i for i in range(131)]
YS = [0.42 + 0.01 * i for i in range(209)]
ALT = ("A falling curve 1/t over a bell curve with its center at 1 on the horizontal axis. On the vertical axis there are two "
       "densities turned to the right: a solid one that is higher below 1 and has a long tail above, and a dashed bell curve with its center at 1. A "
       "dashed line touches the curve at the point (1, 1).")


@figure("p7-dlth-delta", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def delta(c):
    c.axes(0, 1.75, 0, 2.5, xlabel="t", ylabel="\\varphi(t)", xticks=[1], yticks=[1, 2], over=0.08, zero="")
    c.helper((1, 0), (1, 1))
    c.helper((0, 1), (1, 1))
    c.curve([(x, SCALE * T.pdf(x)) for x in XS if SCALE * T.pdf(x) > 0.002], color="ink", width=0.9)
    c.curve([(SCALE * T.pdf(y), y) for y in YS if SCALE * T.pdf(y) > 0.002], color="ink", width=0.9, dash="dashed")
    c.curve([(SCALE * image(y), y) for y in YS if SCALE * image(y) > 0.002])
    c.curve([(x, 1 / x) for x in XS if 1 / x <= 2.4])
    c.segment((0.45, 1.55), (1.65, 0.35), color="ink", width=0.8, dash="dashed")
    c.point((1, 1), r=1.6)
