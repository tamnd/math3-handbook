"""G9, Chapter 1, fig:msrd-opening. A function g of class C^1 that climbs on a Cantor set C of length 0.

Step n of C has 2^n intervals of length 2^-n/(n + 1). On a gap (a, b) of step n the derivative is s_n h'((x - a)/(b - a)),
with the slope s_n = (2/3)^n (n + 1)(n + 2)/3 and the smooth step h. So g maps C onto the middle thirds set K. Drawn are
the graph, the intervals of step 7 of C under the axis and those of step 5 of K beside it. The program checks the end
points, the derivative at the points of C and the largest slope.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def size(n):
    return 2.0 ** -n / (n + 1)


def steps(n, length):
    """The 2^n intervals of step n, for the lengths length(1), ..., length(n)."""
    ends = [(0.0, 1.0)]
    for i in range(1, n + 1):
        ends = [e for a, b in ends for e in ((a, a + length(i)), (b - length(i), b))]
    return ends


def climb(x, depth=30):
    """The pair g(x), g'(x)."""
    a, c, k = 0.0, 0.0, 1.0
    for n in range(depth):
        child, gap = size(n + 1), size(n) - 2 * size(n + 1)
        t = (x - a - child) / gap
        if 1e-6 < t < 1 - 1e-6:
            h = 1 / (1 + math.exp(min(700, 1 / t - 1 / (1 - t))))
            return c + k / 3 * (1 + h), k / 3 / gap * h * (1 - h) * (1 / t ** 2 + 1 / (1 - t) ** 2)
        if t > 0.5:
            a, c = a + child + gap, c + 2 * k / 3
        k /= 3
    return c, 0.0


C, K = steps(7, size), steps(7, lambda n: 3.0 ** -n)
for (a, b), (c, d) in zip(C, K):
    assert np.allclose([climb(a)[0], climb(b)[0]], [c, d], atol=1e-9)
    assert climb(a)[1] < 1e-9 and climb(b)[1] < 1e-9
XS = np.linspace(0, 1, 1601)
G = np.array([climb(x) for x in XS])
assert np.all(np.diff(G[:, 0]) >= -1e-12) and 3.9 < G[:, 1].max() <= 320 / 81 + 1e-9

ALT = ("The graph of an increasing function from the point (0, 0) to the point (1, 1). It has many small steps. Under the "
       "horizontal axis lies a set C of many short bars, and beside the vertical axis lies a set K of bars. The graph is "
       "flat at the points over C and climbs over the gaps between the bars.")


@figure("g9-msrd-opening", size=(FULL, 3.1), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.12, 1.12, -0.17, 1.08)
    c.segment((0, 0), (1.05, 0), color="muted", width=0.6)
    c.segment((0, 0), (0, 1.05), color="muted", width=0.6)
    for a, b in C:
        c.segment((a, -0.055), (b, -0.055), color="series2", width=3.2)
    for a, b in steps(5, lambda n: 3.0 ** -n):
        c.segment((-0.028, a), (-0.028, b), color="series3", width=3.2)
    c.curve(list(zip(XS, G[:, 0])), color="series1")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.label((1.01, -0.055), "C", pos="right", color="series2")
    c.label((-0.04, 1 / 2), "K", pos="left", color="series3")
    c.label((0.93, 0.8), "g", pos="right", color="series1")
