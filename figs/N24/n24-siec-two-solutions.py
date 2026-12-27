"""N24, Chapter 7, fig:siec-two-solutions. Two solutions of the equation of the plate, divided by alpha U.

The program checks both at two points: the principal value of g(t)/(x - t) over 2 pi is 1. With t = cos(theta) and the
nodes of Chebyshev the point x lies in the middle between two nodes, so the sum gives the principal value.
"""

import math

from mhb.figlib import FULL, figure


def first(x):
    return 2 * math.sqrt((1 - x) / (1 + x))


def second(x):
    return -2 * x / math.sqrt(1 - x * x)


def value(g, k, n):
    """The integral of g(t)/(x - t) dt over 2 pi at x = cos(pi k / n)."""
    x = math.cos(math.pi * k / n)
    nodes = (math.cos(math.pi * (i + 0.5) / n) for i in range(n))
    return sum(g(t) * math.sqrt(1 - t * t) * math.pi / n / (x - t) for t in nodes) / (2 * math.pi)


for _g in (first, second):
    for _k in (13, 40):
        assert abs(value(_g, _k, 64) - 1) < 1e-10

ALT = ("Two curves over x from -1 to 1. The first one falls from large positive values at the left end through 2 at x = 0 to "
       "0 at the right end. The second one falls from large positive values at the left end through 0 at x = 0 to large "
       "negative values at the right end.")
M = 5.0


@figure("n24-siec-two-solutions", size=(FULL * 0.72, 2.6), aspect="auto", alt=ALT)
def two(c):
    c.axes(-1.1, 1.15, -M, M, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-4, -2, 2, 4], over=0.05, zero="", halo=("x-1", "x1"),
           bare="y2")
    c.label((0, 2), "2", pos="below left", size="footnotesize", gap=4)
    for x in (-1, 1):
        c.construction((x, -M), (x, M), dash="dashed")
    a = (4 - M * M) / (4 + M * M)
    b = M / math.sqrt(4 + M * M)
    c.function(first, a, 1, n=400, color="series1", width=1.4)
    c.function(second, -b, b, n=400, color="series2", width=1.4)
    c.label((0.3, first(0.3)), r"2\sqrt{\frac{1 - x}{1 + x}}", pos="above right", size="footnotesize", color="series1", gap=4)
    c.label((0.55, second(0.55)), r"-\frac{2x}{\sqrt{1 - x^2}}", pos="below left", size="footnotesize", color="series2", gap=4)
