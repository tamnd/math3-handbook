"""N7, Chapter 10, fig:cst-mercer. Partial sums of the Mercer series of min(x, y) - xy on the diagonal.

On y = x the series of the kernel of K reads x(1 - x) = sum_n 2 sin^2(n pi x)/(n^2 pi^2). The program checks that
the partial sums for N = 1, 2, 4, 8 increase with N and stay below x(1 - x), that the sum to 20000 terms is within
2e-5 of x(1 - x), and that the largest gap for N = 8 is about 0.016.
"""

import math

import numpy as np

from mhb.figlib import figure

XS = np.linspace(0, 1, 401)


def partial(n, x):
    k = np.arange(1, n + 1)
    return float(np.sum(2 * np.sin(k * math.pi * x) ** 2 / (k * k * math.pi ** 2)))


NS = [1, 2, 4, 8]
GAPS = []
for x in XS:
    vals = [partial(n, x) for n in NS]
    assert all(a <= b + 1e-15 for a, b in zip(vals, vals[1:]))
    assert vals[-1] <= x * (1 - x) + 1e-15
    GAPS.append(x * (1 - x) - vals[-1])
assert 0.0155 < max(GAPS) < 0.0165
for x in XS[::20]:
    assert abs(partial(20000, x) - x * (1 - x)) < 2e-5

ALT = ("On the interval from 0 to 1, a thick parabola x(1 - x) that rises to 1/4 at the middle, and four thin "
       "curves below it, all equal to 0 at both ends. The lowest is 2 sin^2(pi x)/pi^2, a smooth hump of height "
       "about 0.20. The next ones, for N = 2, 4 and 8, rise closer and closer to the parabola, with small wiggles.")


@figure("n7-cst-mercer", size=(3.4, 2.0), aspect="auto", alt=ALT)
def mercer(c):
    c.axes(0, 1.08, 0, 0.28, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.1, 0.2], over=0.02)
    c.function(lambda x: x * (1 - x), 0, 1, n=200, color="accent", width=1.4)
    for n in NS:
        c.function(lambda x, n=n: partial(n, x), 0, 1, n=400, color="ink", width=0.5)
    c.label((0.3, 0.21), "x(1 - x)", pos="above left", size="scriptsize", color="accent", gap=2)
    c.label((0.8, partial(1, 0.8)), "N = 1", pos="below left", size="scriptsize", gap=2)
    c.segment((0.66, partial(8, 0.66)), (0.8, 0.25), color="muted", width=0.4)
    c.label((0.8, 0.25), "N = 8", pos="right", size="scriptsize", gap=2)
