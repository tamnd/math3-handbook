"""N7, Chapter 10, fig:cst-opening. The first four modes sin(n pi x) of a string fixed at 0 and 1.

The mode n solves -u'' = n^2 pi^2 u with u(0) = u(1) = 0. The program checks the equation by second differences on a
grid, the values at the ends, and that the mode n has exactly n - 1 sign changes inside the interval.
"""

import math

from mhb.figlib import figure

H = 1e-4
for n in range(1, 5):
    def u(x, n=n):
        return math.sin(n * math.pi * x)
    assert abs(u(0)) < 1e-15 and abs(u(1)) < 1e-12
    for i in range(1, 100):
        x = i / 100
        d2 = (u(x + H) - 2 * u(x) + u(x - H)) / H ** 2
        assert abs(-d2 - n * n * math.pi ** 2 * u(x)) < 1e-3
    signs = [u((i + 0.5) / 1000) > 0 for i in range(1000)]
    assert sum(a != b for a, b in zip(signs, signs[1:])) == n - 1

ALT = ("Four curves on the interval from 0 to 1, all with the value 0 at both ends. The first is one arch of a sine "
       "wave, up to 1 at the middle. The second makes one arch up and one down, the third three arches, and the "
       "fourth four arches, so that the curve n crosses the axis n - 1 times inside the interval.")

COLORS = ["series1", "series2", "series3", "series4"]
DASHES = ["solid", "dashed", "dotted", "dash dot"]


@figure("n7-cst-opening", size=(3.8, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 1.08, -1.1, 1.1, xlabel="x", ylabel="", xticks=[], yticks=[-1, 1], over=0.06)
    c.label((1, 0), "1", pos="below right", size="scriptsize", gap=2)
    for n in range(1, 5):
        c.function(lambda x, n=n: math.sin(n * math.pi * x), 0, 1, n=200, color=COLORS[n - 1],
                   dash=DASHES[n - 1], width=1.0)
    c.label((0.5, 1), "n = 1", pos="above", size="scriptsize", color=COLORS[0], gap=1.5)
    c.label((0.25, 1), "n = 2", pos="above left", size="scriptsize", color=COLORS[1], gap=1.5)
    c.label((0.5, -1), "n = 3", pos="below", size="scriptsize", color=COLORS[2], gap=1.5)
    c.label((0.875, 1), "n = 4", pos="above right", size="scriptsize", color=COLORS[3], gap=1.5)
