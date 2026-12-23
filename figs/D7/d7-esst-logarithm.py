"""D7, Chapter 2, fig:esst-logarithm. How large a K_{t,t} is there in a graph with density 1/2?

The method: for n = 2^j the lower points are the largest t for which the bound of Kővári, Sós and Turán is below
n(n-1)/4, so every graph with n(n-1)/4 edges contains K_{t,t}. The upper points are the least t for which the mean
number of copies of K_{t,t} in the random graph with edge probability 1/2 is less than 1/2, computed with whole numbers.
Then some graph with at least n(n-1)/4 edges has no K_{t,t}.
"""

import math
from math import comb

from mhb.figlib import FULL, figure


def always(j):
    n = 2.0 ** j
    t = 1
    while True:
        s = t + 1
        bound = 0.5 * (s - 1) ** (1 / s) * n ** (2 - 1 / s) + 0.5 * (s - 1) * n
        if bound >= n * (n - 1) / 4:
            return t
        t = s


def avoided(j):
    n = 2 ** j
    t = 1
    while comb(n, t) * comb(n - t, t) >= 2 ** (t * t):
        t += 1
    return t


JS = list(range(4, 41, 2))
LOW, HIGH = [always(j) for j in JS], [avoided(j) for j in JS]
assert all(x < y for x, y in zip(LOW, HIGH))
print(list(zip(JS, LOW, HIGH)))

ALT = ("Two rising sequences of points against the logarithm of n to base 2, from 4 to 40. The lower one, the size of "
       "the parts in every graph of density one half, grows by about one when n doubles. The upper one, a size that "
       "some graph avoids, grows by about two.")


@figure("d7-esst-logarithm", size=(FULL, 2.6), aspect="auto", alt=ALT)
def logarithm(c):
    top = max(HIGH) + 6
    c.axes(0, 42, 0, top, xlabel=r"\log_2 n", ylabel="t", xticks=[10, 20, 30, 40], yticks=[20, 40, 60], origin=(0, 0))
    for ys, col in ((LOW, "series1"), (HIGH, "series2")):
        pts = list(zip(JS, ys))
        c.curve(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col, r=1.6)
    c.text((29, HIGH[JS.index(28)] + 4), "avoided by some graph", pos="left", size="footnotesize", color="series2")
    c.text((27, LOW[JS.index(28)] - 6), "in every graph", pos="right", size="footnotesize", color="series1")
