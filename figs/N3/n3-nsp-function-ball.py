"""N3, Chapter 7, fig:nsp-function-ball.

The ball B(f, epsilon) of C[0, 1] with the sup norm is a tube: g lies in it when its graph stays in the open band of
half width epsilon about the graph of f. Here f(x) = x(1 - x) + 0.3, epsilon = 0.15, g = f + 0.1 cos(6x) lies in
the ball, and h = f + 0.25 exp(-60 (x - 0.7)^2) leaves the band near 0.7 and lies outside it.

The method: the program checks on a grid that |g - f| < epsilon everywhere and that |h - f| > epsilon at 0.7.
"""

import math

from mhb.figlib import FULL, figure

EPS = 0.15
XS = [i / 500 for i in range(501)]


def f(x):
    return x * (1 - x) + 0.3


def g(x):
    return f(x) + 0.1 * math.cos(6 * x)


def h(x):
    return f(x) + 0.25 * math.exp(-60 * (x - 0.7) ** 2)


assert max(abs(g(x) - f(x)) for x in XS) < EPS
assert abs(h(0.7) - f(0.7)) > EPS
K = 2.0
ALT = ("Axes with x from 0 to 1. A shaded tube follows a hump-shaped graph f. A wavy graph g stays inside the "
       "tube. A dashed graph h follows f but has a narrow peak near x = 0.7 that leaves the tube.")


@figure("n3-nsp-function-ball", size=(FULL * 0.6, 1.9), alt=ALT)
def tube(c):
    c.view(-0.2, K + 0.3, -0.15, 0.95)
    up = [(K * x, f(x) + EPS) for x in XS]
    lo = [(K * x, f(x) - EPS) for x in XS[::-1]]
    c.region(up + lo, color="series1")
    c.axes(0, K * 1.02, 0, 0.82, xticks=(K,), xticklabels=("1",), yticks=(), over=0.06)
    c.curve([(K * x, f(x)) for x in XS], color="series1", width=1.1)
    c.curve([(K * x, g(x)) for x in XS], color="series2", width=0.8)
    c.curve([(K * x, h(x)) for x in XS], color="series3", width=0.8, dash="dashed")
    c.label((K * 0.12, f(0.12)), "f", pos="below right", size="footnotesize", color="series1")
    c.label((K * 0.33, g(0.33)), "g", pos="below", size="footnotesize", color="series2")
    c.label((K * 0.7, h(0.7)), "h", pos="above", size="footnotesize", color="series3")
