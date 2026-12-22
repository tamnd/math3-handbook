"""N8, Chapter 12, fig:fpde-heat-solution. The indicator of [-1, 1] under the heat equation.

u(x, t) = (erf((x + 1)/(2 sqrt t)) - erf((x - 1)/(2 sqrt t)))/2 at t = 0.01, 0.1 and 1. The program checks the values
1.000, 0.975 and 0.520 at 0, the value 1/2 at x = 1 for t = 0.01, and that each area is 2.
"""

import math

from mhb.figlib import FULL, figure

TS = ((0.01, 1.000, "series1", "solid"), (0.1, 0.975, "series2", "dashed"), (1.0, 0.520, "series3", "dotted"))


def u(t):
    s = 2 * math.sqrt(t)
    return lambda x: (math.erf((x + 1) / s) - math.erf((x - 1) / s)) / 2


for t, mid, _, _ in TS:
    assert f"{u(t)(0):.3f}" == f"{mid:.3f}"
    assert abs(sum(u(t)(-20 + j * 0.01) for j in range(4001)) * 0.01 - 2) < 1e-9
assert abs(u(0.01)(1) - 0.5) < 1e-12

ALT = ("On the interval from -3 to 3, a box equal to 1 on [-1, 1] in a thin line and three smooth curves. At "
       "t = 0.01 the curve is close to the box with rounded steps through 1/2 at -1 and 1. At t = 0.1 it is a hill "
       "of height 0.975, and at t = 1 a low broad hill of height 0.520. All areas are 2.")


@figure("n8-fpde-heat-solution", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def heat_solution(c):
    c.axes(-3, 3, 0, 1.2, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[0.5, 1], over=0.1, zero="",
           origin=(-3, 0))
    c.path([(-3, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (3, 0)], color="muted", width=0.6)
    for t, _, col, dash in TS:
        c.function(u(t), -3, 3, n=600, color=col, width=0.9, dash=dash)
    c.label((0, 1.0), "t = 0.01", pos="above", size="scriptsize", color="series1", gap=3)
    c.label((0, u(0.1)(0)), "t = 0.1", pos="below", size="scriptsize", color="series2", gap=4)
    c.label((2.2, u(1.0)(2.2)), "t = 1", pos="above", size="scriptsize", color="series3", gap=6)
