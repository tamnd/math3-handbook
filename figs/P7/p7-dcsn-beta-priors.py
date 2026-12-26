"""P7, Chapter 2, fig:dcsn-beta-priors. The least favorable priors Beta(r/2, r/2), r = sqrt(n), for a proportion after
n = 4, 16 and 100 tosses. The program checks that each density has the integral 1 and the variance 1/(4(r + 1)).
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

XS = np.linspace(0, 1, 2001)


def density(n):
    a = math.sqrt(n) / 2
    c = math.gamma(2 * a) / math.gamma(a) ** 2
    return c * (XS * (1 - XS)) ** (a - 1)


DENS = {n: density(n) for n in (4, 16, 100)}
for n, d in DENS.items():
    w = (d[1:] + d[:-1]) / 2 / 2000
    m = (XS[1:] + XS[:-1]) / 2
    assert abs(np.sum(w) - 1) < 1e-4
    assert abs(np.sum(w * (m - 0.5) ** 2) - 1 / (4 * (math.sqrt(n) + 1))) < 1e-4

ALT = ("Three densities on [0, 1]. For n = 4 it is a horizontal line at the height 1. For n = 16 it is a parabola with "
       "the top 1.5 at 1/2. For n = 100 it is a bell with the top near 2.5 at 1/2.")


@figure("p7-dcsn-beta-priors", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def priors(c):
    c.axes(0, 1, 0, 2.6, xlabel="p", ylabel="", xticks=[0.5, 1], yticks=[1, 2], over=0.03)
    for n, col, dash in ((4, "ink", "dashed"), (16, "ink", "solid"), (100, "accent", "solid")):
        c.curve([(float(x), float(y)) for x, y in zip(XS[::20], DENS[n][::20])], color=col, dash=dash)
    c.label((0.66, 1.85), "n = 100", pos="right", color="accent", size="footnotesize")
    c.label((0.77, 1.08), "n = 16", pos="above right", size="footnotesize")
    c.label((0.03, 1.0), "n = 4", pos="above right", size="footnotesize")
