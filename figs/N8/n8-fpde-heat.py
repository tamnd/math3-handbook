"""N8, Chapter 12, fig:fpde-heat. The heat kernel on the line at t = 0.01, 0.1 and 1.

K_t(x) = (4 pi t)^(-1/2) e^(-x^2/(4t)). The program checks the heights 2.821, 0.892 and 0.282 at 0, the areas 1, and
that four times the time gives twice the width at half the height.
"""

import math

from mhb.figlib import FULL, figure

TS = ((0.01, 2.821, "series1", "solid"), (0.1, 0.892, "series2", "dashed"), (1.0, 0.282, "series3", "dotted"))


def K(t):
    return lambda x: math.exp(-x * x / (4 * t)) / math.sqrt(4 * math.pi * t)


for t, top, _, _ in TS:
    assert round(K(t)(0), 3) == top
    w = 40 * math.sqrt(t)
    assert abs(sum(K(t)(-w + 2 * w * j / 4000) for j in range(4000)) * 2 * w / 4000 - 1) < 1e-10
    assert abs(K(4 * t)(2 * 0.3) / K(4 * t)(0) - K(t)(0.3) / K(t)(0)) < 1e-12

ALT = ("Three bell shaped curves centred at 0 for x from -3 to 3. At t = 0.01 the curve is a tall narrow spike of "
       "height 2.821, at t = 0.1 it has the height 0.892, and at t = 1 it is low and broad with the height 0.282. "
       "Each area is 1.")


@figure("n8-fpde-heat", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def heat(c):
    c.axes(-3, 3, 0, 3, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[0.282, 0.892, 2.821],
           yticklabels=["0.28", "0.89", "2.82"], over=0.12, zero="", origin=(-3, 0))
    for t, _, col, dash in TS:
        c.function(K(t), -3, 3, n=900, color=col, width=0.9, dash=dash)
    c.label((0.12, 2.0), "t = 0.01", pos="right", size="scriptsize", color="series1", gap=4)
    c.label((0.5, K(0.1)(0.5)), "t = 0.1", pos="right", size="scriptsize", color="series2", gap=5)
    c.label((1.8, K(1.0)(1.8)), "t = 1", pos="above", size="scriptsize", color="series3", gap=5)
