"""N8, Chapter 12, fig:fpde-half-plane. The Poisson kernel for the half-plane at y = 0.1, 0.5 and 1.

P_y(x) = y/(pi (x^2 + y^2)). The program checks the heights 1/(pi y) = 3.183, 0.637 and 0.318, and by the arctangent
that each area is 1.
"""

import math

from mhb.figlib import FULL, figure

YS = ((0.1, 3.183, "series1", "solid"), (0.5, 0.637, "series2", "dashed"), (1.0, 0.318, "series3", "dotted"))


def P(y):
    return lambda x: y / (math.pi * (x * x + y * y))


for y, top, _, _ in YS:
    assert round(P(y)(0), 3) == top
    n, w = 200000, 40.0
    part = sum(P(y)(-w + 2 * w * (j + 0.5) / n) for j in range(n)) * 2 * w / n
    assert abs(part - 2 / math.pi * math.atan(w / y)) < 1e-7
    assert abs(2 / math.pi * math.atan(1e9) - 1) < 1e-8

ALT = ("Three curves centred at 0 for x from -3 to 3. At the height y = 0.1 the curve is a narrow spike of height "
       "3.183, at y = 0.5 it has the height 0.637, and at y = 1 it is low and broad with the height 0.318. The tails "
       "fall slowly. Each area is 1.")


@figure("n8-fpde-half-plane", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def half_plane(c):
    c.axes(-3, 3, 0, 3.4, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[0.318, 0.637, 3.183],
           yticklabels=["0.32", "0.64", "3.18"], over=0.12, zero="", origin=(-3, 0))
    for y, _, col, dash in YS:
        c.function(P(y), -3, 3, n=1200, color=col, width=0.9, dash=dash)
    c.label((0.1, 1.8), "y = 0.1", pos="right", size="scriptsize", color="series1", gap=4)
    c.label((0.45, P(0.5)(0.45)), "y = 0.5", pos="above right", size="scriptsize", color="series2", gap=4)
    c.label((1.7, P(1.0)(1.7)), "y = 1", pos="above", size="scriptsize", color="series3", gap=5)
