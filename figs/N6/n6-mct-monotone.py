"""N6, Chapter 6, fig:mct-monotone. Cut-offs of x^(-1/2) rise to fill the area under it.

f(x) = x^(-1/2) on (0, 1], dashed, and f_n = min(f, n) for n = 1, 2, 3, 4 in the series colours. The cut-off f_n has
the flat top n on (0, n^-2) and agrees with f on [n^-2, 1]. Its area is 2 - 1/n.

The program checks the areas 2 - 1/n with a midpoint sum.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return x ** -0.5


def fn(n, x):
    return min(f(x), n)


for n in (1, 2, 3, 4):
    m = 200000
    area = sum(fn(n, (i + 0.5) / m) for i in range(m)) / m
    assert abs(area - (2 - 1 / n)) < 1e-3

COLOURS = ["series1", "series2", "series3", "series4"]

ALT = ("The graph of one over the square root of x on the interval from 0 to 1, dashed, rising steeply near 0. Under "
       "it, four cut-off functions with flat tops at the heights 1, 2, 3 and 4 that join the dashed curve at x = 1, one "
       "quarter, one ninth and one sixteenth.")


@figure("n6-mct-monotone", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def monotone(p):
    p.axes(0, 1.05, 0, 4.8, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1], yticks=[1, 2, 3, 4], over=0.2)
    p.function(f, 1 / 23, 1, n=200, color="ink", dash="dashed", width=1.0)
    for i, n in enumerate((1, 2, 3, 4)):
        a = n ** -2
        p.path([(0, n), (a, n)], color=COLOURS[i], width=1.2)
        p.function(f, a, 1, n=120, color=COLOURS[i], width=1.2)
        p.label((a, n), f"f_{n}", pos="above right", size="footnotesize", color=COLOURS[i])
    p.label((1 / 23, 4.6), "f", pos="right", size="footnotesize")
    assert math.isclose(f(1 / 23), math.sqrt(23))
