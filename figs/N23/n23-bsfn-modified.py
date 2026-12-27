"""N23, Chapter 9, fig:bsfn-modified. I_0, I_1, K_0 and K_1 on (0, 4), cut off at the height 4.

I comes from its series and K from Macdonald's integral with the trapezoidal rule.
"""

import math

from mhb.figlib import FULL, figure

TOP = 4.0


def i(n, x):
    return sum((x / 2) ** (n + 2 * m) / (math.factorial(m) * math.factorial(n + m)) for m in range(30))


def k(n, x):
    h = 0.02
    return h * (math.exp(-x) / 2 + sum(math.exp(-x * math.cosh(j * h)) * math.cosh(n * j * h) for j in range(1, 500)))


for _x in (0.5, 1.0, 3.0):
    assert abs(i(0, _x) * k(1, _x) + i(1, _x) * k(0, _x) - 1 / _x) < 1e-10
assert abs(k(0, 2) - 0.1138938727) < 1e-9 and abs(i(0, 1) - 1.2660658778) < 1e-9

ALT = ("Two solid curves rise to the right: I_0 starts at 1 and I_1 at 0, and both leave the picture at the top near 2.75 "
       "and 3.0. Two dashed curves come from the top near the left edge and fall towards the axis: K_1 is above K_0.")


@figure("n23-bsfn-modified", size=(FULL * 0.75, 2.6), aspect="auto", alt=ALT)
def modified(c):
    c.axes(0, 4, 0, TOP, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], over=0.12, zero="0")
    xs = [0.008 * j for j in range(1, 501)]
    for n, width in ((0, 1.5), (1, 1.0)):
        c.path([(0.0, 1.0 - n)] + [(x, i(n, x)) for x in xs if i(n, x) <= TOP], color="series1", width=width)
        c.path([(x, k(n, x)) for x in xs if k(n, x) <= TOP], color="series2", width=width, dash="dashed")
    c.label((2.1, i(0, 2.1)), "I_0", pos="above left", size="footnotesize", color="series1", gap=3)
    c.label((2.3, i(1, 2.3)), "I_1", pos="below right", size="footnotesize", color="series1", gap=3)
    c.label((0.25, k(0, 0.25)), "K_0", pos="below left", size="footnotesize", color="series2", gap=1)
    c.label((0.5, k(1, 0.5)), "K_1", pos="above right", size="footnotesize", color="series2", gap=3)
