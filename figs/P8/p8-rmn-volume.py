"""P8, Chapter 6, fig:rmn-volume. The bounds for the size of a net of the unit disc, and greedy nets.

For seven radii the program takes 20,000 random points of the disc with a fixed seed and keeps each one with a distance
of at least eps from the points before. It checks that the sizes are between eps^(-2) and (1 + 2/eps)^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

RADII = (1.0, 0.7, 0.5, 0.35, 0.25, 0.18, 0.125)
rng = np.random.default_rng(1)


def greedy(eps):
    x = rng.uniform(-1, 1, (26000, 2))
    x = x[np.sum(x * x, axis=1) <= 1][:20000]
    count = 0
    while len(x):
        count += 1
        x = x[np.sum((x - x[0]) ** 2, axis=1) >= eps * eps]
    return count


SIZE = [greedy(e) for e in RADII]
for e, k in zip(RADII, SIZE):
    assert e**-2 <= k <= (1 + 2 / e) ** 2

ALT = ("A graph with logarithmic axes. Over the radius from 0.125 to 1 the upper bound falls from 289 to 9 and the "
       "lower bound from 64 to 1. Seven dots for greedy sets are between the two curves, nearer to the lower one.")


@figure("p8-rmn-volume", size=(0.72 * FULL, 1.9), aspect="auto", alt=ALT)
def volume(c):
    lg = math.log10
    c.axes(lg(0.11), 0.04, 0, 2.6, xlabel=r"\varepsilon", ylabel="", xticks=[lg(0.125), lg(0.25), lg(0.5), 0],
           xticklabels=[r"\frac18", r"\frac14", r"\frac12", "1"], yticks=[1, 2], yticklabels=["10", "100"],
           origin=(lg(0.11), 0), over=0.03)
    xs = np.linspace(lg(0.125), 0, 81)
    c.curve([(float(x), 2 * lg(1 + 2 / 10**x)) for x in xs], color="accent")
    c.segment((lg(0.125), 2 * lg(8)), (0, 0), color="accent")
    for e, k in zip(RADII, SIZE):
        c.point((lg(e), lg(k)), color="ink", r=1.8)
    c.label((lg(0.4), 2 * lg(6)), r"(1 + 2/\varepsilon)^2", pos="above right", size="footnotesize")
    c.label((lg(0.4), 2 * lg(2.5)), r"\varepsilon^{-2}", pos="below left", size="footnotesize")
