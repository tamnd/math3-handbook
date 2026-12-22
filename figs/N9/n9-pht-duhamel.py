"""N9, Chapter 5, fig:pht-duhamel. The source exp(-x^2) on 0 <= s <= 2, replaced by four starts.

A start exp(-x^2) has after the time r the temperature (1 + 4r)^(-1/2) exp(-x^2/(1 + 4r)). The exact temperature at
t = 2 is the integral of this over 0 < r < 2, and the four starts are the midpoint rule with step 1/2. The program checks
the values 1 and 0.984 at x = 0.
"""

import math

from mhb.figlib import WIDE, figure


def one(x, r):
    return math.exp(-x * x / (1 + 4 * r)) / math.sqrt(1 + 4 * r)


STARTS = (0.25, 0.75, 1.25, 1.75)


def partial(x, m):
    return sum(0.5 * one(x, 2 - s) for s in STARTS[:m])


def exact(x, n=400):
    h = 2 / n                                    # Simpson's rule
    return h / 3 * sum((1 if j in (0, n) else 4 if j % 2 else 2) * one(x, j * h) for j in range(n + 1))


assert abs(exact(0) - 1) < 1e-8 and round(partial(0, 4), 3) == 0.984

ALT = ("Five even curves with the peak at x = 0. Four thin ones, the sums of the first one, two, three and four starts, "
       "have the peaks 0.18, 0.38, 0.63 and 0.98. The thick curve, the exact temperature, has the peak 1 and is nearly "
       "equal to the highest thin curve.")


@figure("n9-pht-duhamel", size=(WIDE * 0.95, 2.4), aspect="auto", alt=ALT)
def duhamel(c):
    c.axes(-6, 6, 0, 1.1, xlabel="x", ylabel="", xticks=[-4, -2, 2, 4], yticks=[], over=0.08)
    c.function(exact, -6, 6, n=240, color="series1", width=1.4)
    for m in (1, 2, 3, 4):
        c.function(lambda x: partial(x, m), -6, 6, n=300, color="series2", width=0.5)
    for m in (1, 2, 3):
        c.label((0, partial(0, m)), str(m), pos="above right", size="scriptsize", color="series2", gap=2.5)
    c.text((1.6, exact(1.6)), "exact", pos="above right", size="footnotesize", color="series1", gap=3)
