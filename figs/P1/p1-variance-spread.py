"""P1, Chapter 4, fig:exp-variance-spread. The standard deviation as the scale of the spread around the mean.

Panel (a): normal densities with the mean 0 and the standard deviations 1/2, 1, 2, with a dot at x = -sigma and
x = sigma on each curve. Panel (b): uniform densities on [-sqrt(3) sigma, sqrt(3) sigma] for the same sigma. The
program checks with the midpoint rule that each uniform density has the variance sigma^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

SIGMAS = (0.5, 1.0, 2.0)
COLORS = ("series1", "series2", "series3")
for s in SIGMAS:
    w = math.sqrt(3) * s
    x = -w + (np.arange(200000) + 0.5) * 2 * w / 200000
    assert abs(np.mean(x * x) - s * s) < 1e-8


def normal(s):
    return lambda x: math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


ALT = ("Two panels. (a) Three bell curves centred at 0: the narrow tall one has sigma 1/2, the middle one sigma 1, "
       "the wide flat one sigma 2; dots mark plus and minus sigma on each. (b) Three rectangles centred at 0 for the "
       "same three values of sigma; the narrowest is the tallest.")


@figure("p1-variance-spread", size=(FULL, 2.3), panels=2, share=True, aspect="auto", alt=ALT)
def spread(a, b):
    for c in (a, b):
        c.axes(-5, 5, 0, 0.85, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.4, 0.8], origin=(-5, 0), xticklabels=None)
    for s, col in zip(SIGMAS, COLORS):
        f = normal(s)
        a.function(f, -5, 5, n=300, color=col, width=style.CURVE if s == 1 else style.VECTOR)
        for x in (-s, s):
            a.point((x, f(x)), color=col, r=1.5)
        w = math.sqrt(3) * s
        h = 1 / (2 * w)
        b.path([(-5, 0), (-w, 0), (-w, h), (w, h), (w, 0), (5, 0)], color=col,
               width=style.CURVE if s == 1 else style.VECTOR)
    a.label((0.5, normal(0.5)(0)), r"\sigma = \tfrac12", pos="right", size="scriptsize")
    a.label((1.3, normal(1)(1.3)), r"\sigma = 1", pos="above right", size="scriptsize")
    a.label((3.2, normal(2)(3.2)), r"\sigma = 2", pos="above right", size="scriptsize")
    a.caption = "normal densities"
    for s in SIGMAS:
        w = math.sqrt(3) * s
        name = r"\tfrac12" if s == 0.5 else str(int(s))
        b.label((w, 1 / (2 * w)), r"\sigma = " + name, pos="above right", size="scriptsize")
    b.caption = "uniform densities"
