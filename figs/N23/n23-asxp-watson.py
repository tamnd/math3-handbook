"""N23, Chapter 5, fig:asxp-watson. The function f(t) = (1 + t)^(-1/2) and the weights e^(-xt) for x = 1, 5, 20.

The dashed curve is the start 1 - t/2 + 3t^2/8 of the Taylor series, drawn for t <= 1.4. The program checks that its error is
at most 5t^3/16, and that 98 percent of the integral of the weight for x = 20 is on [0, 0.2].
"""

import math

from mhb.figlib import FULL, figure


def f(t):
    return (1 + t) ** -0.5


def taylor(t):
    return 1 - t / 2 + 3 * t * t / 8


assert all(0 <= taylor(i / 100) - f(i / 100) <= 5 * (i / 100) ** 3 / 16 + 1e-15 for i in range(201))
assert 1 - math.exp(-20 * 0.2) > 0.98
assert all(f(i / 100) > math.exp(-i / 100) for i in range(1, 201))

ALT = ("Curves on the interval from 0 to 2, all with the value 1 at 0. The thick curve falls slowly to about 0.58. A dashed "
       "curve stays with it until about 0.4 and then turns up. Three weights are below: the first falls slowly to about "
       "0.14, the second is near 0 from about 1 on, and the third is near 0 from about 0.25 on.")


@figure("n23-asxp-watson", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def watson(c):
    c.axes(0, 2.08, 0, 1.1, xlabel="t", ylabel="", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1], over=0.05, zero="")
    for x, col, at in ((1, "series2", 1.3), (5, "series3", 0.36), (20, "series4", 0.1)):
        c.function(lambda t, x=x: math.exp(-x * t), 0, 2, color=col, width=1.0)
        c.label((at, math.exp(-x * at)), f"x = {x}", pos="above right", size="scriptsize", color=col, gap=1)
    c.function(taylor, 0, 1.4, color="series1", width=1.0, dash="dashed")
    c.function(f, 0, 2, color="series1", width=1.9)
    c.label((1.7, f(1.7)), "f", pos="above", size="footnotesize", color="series1", gap=3)
