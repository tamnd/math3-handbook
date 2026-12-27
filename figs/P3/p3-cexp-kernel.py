"""P3, Chapter 9, fig:cexp-kernel. The kernel kappa(y, dx) = y e^{-yx} dx, with Y of density y e^{-y}.

Panel (a) draws the densities y e^{-yx} for y = 1/2, 1, 2, 4. Panel (b) draws 20000 values of X (numpy seed 6:
Y is gamma with the shape 2, then X is exponential with the rate Y) as a histogram of the values below 4 with bins of
width 0.2, and the density 2(1 + x)^{-3} of the disintegration formula. The program checks the fraction of values
above 1 against 1/4 and each bar against the exact mass of its bin.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(6)
M = 20_000
Y = rng.gamma(2.0, 1.0, size=M)
XS = rng.exponential(1.0 / Y)
assert abs((XS > 1).mean() - 0.25) < 0.01


def dens(x):
    return 2 * (1 + x) ** -3


W = 0.2
EDGES = np.arange(0, 4 + W / 2, W)
COUNT, _ = np.histogram(XS, bins=EDGES)
HEIGHT = COUNT / (M * W)
for j, h in enumerate(HEIGHT):
    lo, hi = EDGES[j], EDGES[j + 1]
    mass = (1 + lo) ** -2 - (1 + hi) ** -2
    assert abs(h * W - mass) < 4 * math.sqrt(mass / M) + 1e-4, (j, h * W, mass)

ALT = ("Two panels. (a) Four decreasing exponential densities that start at heights 0.5, 1, 2 and 4 on the vertical "
       "axis; the higher the start, the faster the fall. (b) A histogram that falls from about 1.5 near 0, with a "
       "smooth curve that follows the tops of the bars.")

YS = [(0.5, "series1", r"y = \tfrac12"), (1, "series2", "y = 1"), (2, "series3", "y = 2"), (4, "series4", "y = 4")]


@figure("p3-cexp-kernel", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def kernel(a, b):
    a.axes(0, 3, 0, 4, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3, 4], over=0.1)
    for y, col, lab in YS:
        a.function(lambda x, y=y: y * math.exp(-y * x), 0, 3, color=col, width=0.9)
    for (y, col, lab), x in zip(YS, (2.2, 1.3, 0.6, 0.25)):
        a.label((x, y * math.exp(-y * x)), lab, pos="above right", size="footnotesize", color=col)
    a.caption = r"the densities $y e^{-yx}$"
    b.axes(0, 4, 0, 2, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1, 1.5, 2], over=0.1)
    for j, h in enumerate(HEIGHT):
        lo, hi = float(EDGES[j]), float(EDGES[j + 1])
        b.region([(lo, 0), (hi, 0), (hi, float(h)), (lo, float(h))], color="series1", edge="series1", width=0.3)
    b.function(dens, 0, 4, color="series2", width=1.0)
    b.label((0.9, dens(0.9)), r"2(1 + x)^{-3}", pos="above right", size="footnotesize", color="series2")
    b.caption = r"the values of $X$ and their density"
