"""P1, Chapter 4, fig:exp-density. The mean of a density as the point where the area under it balances.

Panel (a): the density 2x on [0, 1] balances at 2/3, to the right of the middle 1/2. Panel (b): the exponential
density e^(-x) balances at its mean 1, and its median ln 2 is smaller. The program checks the masses and the means
with the midpoint rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style


def lin(x):
    return 2 * x


def expo(x):
    return math.exp(-x)


def mid(f, a, b, n=200000):
    x = a + (np.arange(n) + 0.5) * (b - a) / n
    return float(np.sum(f(x)) * (b - a) / n)


assert abs(mid(lambda x: 2 * x, 0, 1) - 1) < 1e-9 and abs(mid(lambda x: 2 * x * x, 0, 1) - 2 / 3) < 1e-9
assert abs(mid(lambda x: x * np.exp(-x), 0, 40) - 1) < 1e-6
assert abs(mid(lambda x: np.exp(-x), 0, math.log(2)) - 0.5) < 1e-9

ALT = ("Two panels. (a) The density 2x on the interval from 0 to 1, a line rising to 2, with the area under it "
       "shaded and a triangle under the axis at 2/3. (b) The density e to the minus x, falling from 1, with the area "
       "shaded, a triangle under the axis at 1, and a dashed line at the median ln 2.")


def fulcrum(c, x, s, h, text):
    c.polygon([(x, 0), (x - s, -h), (x + s, -h)], fill="ink", color="ink", width=0.5)
    c.label((x, -h), text, pos="below", size="footnotesize", gap=1.5)


@figure("p1-expectation-density", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def density(a, b):
    a.region([(0, 0), (1, 0), (1, 2)], k=0.8)
    a.axes(0, 1.25, 0, 2.2, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2],
           xticklabels=[r"\tfrac12", "1"])
    a.curve([(0, 0), (1, 2)], color="accent", width=style.CURVE)
    a.segment((1, 0), (1, 2), color="accent", width=style.VECTOR)
    a.label((0.55, 1.1), "2x", pos="above left", size="footnotesize")
    fulcrum(a, 2 / 3, 0.035, 0.34, r"\tfrac23")
    a.caption = "the density $2x$"
    xs = np.linspace(0, 5, 120)
    b.region([(0, 0)] + [(x, math.exp(-x)) for x in xs] + [(5, 0)], k=0.8)
    b.axes(0, 5.2, 0, 1.1, xlabel="x", ylabel="", xticks=[2, 3, 4, 5], yticks=[1])
    b.function(expo, 0, 5.2, color="accent", width=style.CURVE)
    b.helper((math.log(2), 0), (math.log(2), 0.5))
    b.label((0.9, 0.62), r"\text{median } \ln 2", pos="right", size="footnotesize")
    fulcrum(b, 1, 0.14, 0.17, "1")
    b.label((2.2, math.exp(-2.2)), "e^{-x}", pos="above right", size="footnotesize")
    b.caption = "the density $e^{-x}$"
