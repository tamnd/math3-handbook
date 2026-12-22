"""N11, Chapter 1, fig:esb-loglog. The function log log(e/r) in the unit disc and its energy near 0.

The energy inside radius r is 2 pi / log(e/r). The program checks it by the substitution s = log(e/r), where the energy is
2 pi times the integral of s^(-2) from log(e/r) to infinity, and the value 2.7 at r = 1e-6.
"""

import math

from mhb.figlib import FULL, figure


def u(r):
    return math.log(1 - math.log(r))


def energy(r):
    return 2 * math.pi / (1 - math.log(r))


for r in (0.5, 0.1, 0.01):
    # d energy / dr = 2 pi r u'(r)^2
    h = r * 1e-4
    slope = (u(r + h) - u(r - h)) / (2 * h)
    assert abs((energy(r + h) - energy(r - h)) / (2 * h) - 2 * math.pi * r * slope ** 2) < 1e-4 * energy(r) / r
assert abs(u(1e-6) - 2.695) < 1e-3 and u(1) == 0

RS = [10 ** (-6 + 6 * i / 300) for i in range(301)]
ALT = ("Two panels over r from 0 to 1. (a) A falling curve that ends at height 0 for r = 1 and rises steeply along the "
       "vertical axis near 0. (b) A rising curve that starts at height 0, jumps up almost vertically near 0, and then "
       "bends up to the height 6.28 at r = 1.")


@figure("n11-esb-loglog", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 1, 0, 3.2, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.07)
    one.path([(r, u(r)) for r in RS], color="accent", width=1.4)
    one.label((0.18, u(0.18)), r"\log \log \tfrac{e}{r}", pos="above right", size="footnotesize", gap=4)
    two.axes(0, 1, 0, 7, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[2, 4, 6], over=0.07)
    two.path([(0, 0)] + [(r, energy(r)) for r in RS], color="accent", width=1.4)
    two.label((0.55, energy(0.55)), r"\tfrac{2\pi}{\log(e/r)}", pos="above left", size="footnotesize", gap=4)
