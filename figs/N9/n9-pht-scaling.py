"""N9, Chapter 5, fig:pht-scaling. The kernels for t = 1/4, 1, 4, and the same curves after scaling.

The program checks at the marks that sqrt(t) K_t(x) at y = x/sqrt(t) is the profile (4 pi)^(-1/2) exp(-y^2/4).
"""

import math

from mhb.figlib import FULL, figure

TIMES = (1 / 4, 1, 4)
COLORS = ("series2", "ink", "series1")
MARKS = {1 / 4: (-3, -1.5, 0, 1.5, 3), 1: (-2.5, -1, 0.5, 2, 3.5), 4: (-2, -0.5, 1, 2.5, 4)}     # values of y


def kernel(t):
    return lambda x: math.exp(-x * x / (4 * t)) / math.sqrt(4 * math.pi * t)


def profile(y):
    return math.exp(-y * y / 4) / math.sqrt(4 * math.pi)


for t in TIMES:
    for y in MARKS[t]:
        assert abs(math.sqrt(t) * kernel(t)(y * math.sqrt(t)) - profile(y)) < 1e-14

ALT = ("Two panels. (a) Three bell curves of the heights 0.56, 0.28 and 0.14 for t = 1/4, 1 and 4. (b) One bell curve of "
       "the height 0.28 over x divided by the square root of t, with five marks of each of the three curves on it.")


@figure("n9-pht-scaling", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def scaling(left, right):
    left.axes(-5, 5, 0, 0.6, xlabel="x", ylabel="", xticks=[-4, -2, 2, 4], yticks=[], over=0.05)
    for t, col, at, name in zip(TIMES, COLORS, (0.75, 1.5, 3.4), (r"t = \frac14", "t = 1", "t = 4")):
        left.function(kernel(t), -5, 5, n=400, color=col, width=1.0)
        left.label((at, kernel(t)(at)), name, pos="above right", size="scriptsize", color=col, gap=3)
    left.caption = "the three kernels"
    right.axes(-5, 5, 0, 0.6, xlabel=r"\frac{x}{\sqrt t}", ylabel="", xticks=[-4, -2, 2, 4], yticks=[], over=0.05)
    right.function(profile, -5, 5, n=400, color="muted", width=1.0)
    for t, col in zip(TIMES, COLORS):
        for y in MARKS[t]:
            right.point((y, math.sqrt(t) * kernel(t)(y * math.sqrt(t))), color=col, r=1.4)
    right.label((1.2, profile(1.2)), r"\sqrt t \, K_t(x)", pos="above right", size="scriptsize", gap=5)
    right.caption = "the same curves after scaling"
