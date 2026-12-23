"""G9, Chapter 1, fig:msrd-cantor. The function g between the Cantor set C with the lengths 2^-n/(n + 1) and the set K.

Drawn are the graph of g, the intervals of the steps 0 to 3 of C in rows under the horizontal axis, those of K in columns
beside the vertical axis, and for each gap of the steps 0, 1 and 2 the box gap of C times gap of K. The program checks
that the graph passes through two opposite corners of each box, and that the slopes of the boxes are
(2/3)^n (n + 1)(n + 2)/3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def size(n):
    return 2.0 ** -n / (n + 1)


def steps(n, length):
    ends = [(0.0, 1.0)]
    for i in range(1, n + 1):
        ends = [e for a, b in ends for e in ((a, a + length(i)), (b - length(i), b))]
    return ends


def climb(x, depth=30):
    a, c, k = 0.0, 0.0, 1.0
    for n in range(depth):
        child, gap = size(n + 1), size(n) - 2 * size(n + 1)
        t = (x - a - child) / gap
        if 1e-6 < t < 1 - 1e-6:
            return c + k / 3 * (1 + 1 / (1 + math.exp(min(700, 1 / t - 1 / (1 - t)))))
        if t > 0.5:
            a, c = a + child + gap, c + 2 * k / 3
        k /= 3
    return c


def third(n):
    return 3.0 ** -n


BOXES = []
for n in range(3):
    inC, inK = steps(n + 1, size), steps(n + 1, third)
    for i in range(0, 2 ** (n + 1), 2):
        p, q = (inC[i][1], inK[i][1]), (inC[i + 1][0], inK[i + 1][0])
        assert np.allclose([climb(p[0]), climb(q[0])], [p[1], q[1]], atol=1e-9)
        assert np.isclose((q[1] - p[1]) / (q[0] - p[0]), (2 / 3) ** n * (n + 1) * (n + 2) / 3)
        BOXES.append((n, p, q))
assert len(BOXES) == 7
XS = np.linspace(0, 1, 1601)

ALT = ("The graph of an increasing function from (0, 0) to (1, 1). Seven shaded boxes stand along the graph, one wide box "
       "in the middle, two smaller ones, and four small ones. The graph goes through each box from the lower left to the "
       "upper right corner. Under the horizontal axis are four rows of bars, the steps of the Cantor set C. Left of the "
       "vertical axis are four columns of bars, the steps of the set K.")


@figure("g9-msrd-cantor", size=(FULL, 3.6), aspect="auto", alt=ALT)
def cantor(c):
    c.view(-0.26, 1.08, -0.34, 1.05)
    for n, p, q in BOXES:
        c.region([p, (q[0], p[1]), q, (p[0], q[1])], color="series4", k=0.72, edge="series4")
    for n in range(4):
        y, x = -0.055 - 0.062 * n, -0.03 - 0.036 * n
        for a, b in steps(n, size):
            c.segment((a, y), (b, y), color="series2", width=3.0)
        for a, b in steps(n, third):
            c.segment((x, a), (x, b), color="series3", width=3.0)
        c.label((1.01, y), str(n), pos="right", size="footnotesize")
    c.segment((0, 0), (1.04, 0), color="muted", width=0.6)
    c.segment((0, 0), (0, 1.04), color="muted", width=0.6)
    c.curve([(x, climb(x)) for x in XS], color="series1")
    c.label((0.5, -0.26), "C", pos="below", color="series2")
    c.label((-0.15, 0.5), "K", pos="left", color="series3")
    c.label((0.93, 0.8), "g", pos="right", color="series1")
