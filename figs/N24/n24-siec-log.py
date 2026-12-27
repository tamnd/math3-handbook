"""N24, Chapter 7, fig:siec-log. The density 1/sqrt(1 - t^2) and its logarithmic potential L phi on the line.

The potential is log 2 on the interval and log 2 - log(|x| + sqrt(x^2 - 1)) outside. The program checks this with sums over
the nodes of Chebyshev. On the interval it uses points in the middle between two nodes.
"""

import math

from mhb.figlib import FULL, figure


def density(t):
    return 1 / math.sqrt(1 - t * t)


def potential(x):
    x = abs(x)
    return math.log(2) - (math.log(x + math.sqrt(x * x - 1)) if x > 1 else 0)


def total(x, n):
    return -sum(math.log(abs(x - math.cos(math.pi * (i + 0.5) / n))) for i in range(n)) / n


for _x in (1.2, -2.0, 2.7):
    assert abs(total(_x, 400) - potential(_x)) < 1e-10
for _k in (300, 1111):                                       # the sum is log 2 - (log 2)/n there
    assert abs(total(math.cos(math.pi * _k / 2000), 2000) - math.log(2)) < 1e-3
assert abs(potential(1.25)) < 1e-12

ALT = ("Two panels. Left, a curve over the interval from -1 to 1 with the smallest value 1 in the middle that goes to infinity "
       "at both ends. Right, a curve over the line that is flat with the value log 2 between -1 and 1. At both ends of the "
       "interval it has a corner and falls steeply, crosses 0 at 1.25 and goes on falling slowly.")


@figure("n24-siec-log", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def log(left, right):
    m = 4.0
    left.axes(-1.15, 1.2, 0, m, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[1, 2, 3], over=0.08, zero="", bare="y1")
    left.label((0, 1), "1", pos="below left", size="footnotesize", gap=4)
    for x in (-1, 1):
        left.construction((x, 0), (x, m), dash="dashed")
    b = math.sqrt(1 - 1 / m ** 2)
    left.function(density, -b, b, n=400, color="series1", width=1.4)
    left.label((0.55, density(0.55)), r"\frac{1}{\sqrt{1 - t^2}}", pos="above left", size="footnotesize", color="series1", gap=4)
    x1 = 3.0
    right.axes(-x1, x1, -1.2, 0.95, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-1], over=0.12, zero="")
    pts = [-1 - (x1 - 1) * (1 - i / 200) ** 2 for i in range(201)]
    pts += [1 + (x1 - 1) * (i / 200) ** 2 for i in range(201)]
    right.curve([(x, potential(x)) for x in pts], color="series2", width=1.4)
    for x in (-1, 1):
        right.construction((x, 0), (x, math.log(2)), dash="dashed")
    right.label((0, math.log(2)), r"\log 2", pos="above right", size="footnotesize", color="series2", gap=3)
    right.label((1.9, potential(1.9)), r"L\varphi", pos="above right", size="footnotesize", color="series2", gap=3)
