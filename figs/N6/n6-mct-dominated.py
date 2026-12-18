"""N6, Chapter 6, fig:mct-dominated. A sequence under an integrable envelope.

f_n(x) = n sin(x/n) / (x (1 + x^2)) for n = 1, 2, 4 in the series colours, under g(x) = 1/(1 + x^2), dashed, on
(0, 6]. The integrals of f_n over (0, infinity) are about 0.993, 1.236 and 1.390, and they tend to pi/2.

The program checks |f_n| <= g on a grid and the three integrals with a midpoint sum, cut at x = 4000. The tail
beyond the cut is at most 1/4000.
"""

import math

from mhb.figlib import FULL, figure


def g(x):
    return 1 / (1 + x * x)


def fn(n, x):
    return n * math.sin(x / n) / (x * (1 + x * x))


for i in range(1, 6001):
    x = i / 1000
    assert all(abs(fn(n, x)) <= g(x) + 1e-15 for n in (1, 2, 4))


def integral(n, cut=4000.0, m=800000):
    h = cut / m
    return sum(fn(n, (i + 0.5) * h) for i in range(m)) * h


for n, want in ((1, 0.993), (2, 1.236), (4, 1.390)):
    assert abs(integral(n) - want) < 1.5e-3

COLOURS = ["series1", "series2", "series3"]

ALT = ("A dashed bell-shaped curve, one over one plus x squared, from 1 at x = 0 down toward 0 at x = 6. Under it, "
       "three solid curves in three colours for n = 1, 2 and 4. The curve for n = 4 lies closest to the dashed curve, "
       "and the curve for n = 1 lies lowest.")


@figure("n6-mct-dominated", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def dominated(p):
    p.axes(0, 6.2, 0, 1.15, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], over=0.2)
    p.function(g, 0, 6, n=200, color="ink", dash="dashed", width=1.0)
    for i, n in enumerate((1, 2, 4)):
        p.function(lambda x, n=n: fn(n, x), 1e-6, 6, n=200, color=COLOURS[i], width=1.2)
    p.label((0.7, g(0.7)), "g", pos="above right", size="footnotesize")
    p.label((1.2, fn(1, 1.2)), "f_1", pos="below left", size="footnotesize", color="series1")
