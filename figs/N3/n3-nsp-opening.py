"""N3, Chapter 7, fig:nsp-opening.

Two views of one sequence. On the left, functions f_n on [0, 1] that converge uniformly to f: for n >= 4 the graphs
lie in the band of half width epsilon = 0.3 about the graph of f. On the right, the same functions as points of the
space C[0, 1]: the points f_n enter the ball of radius epsilon about the point f and stay there.

The method: f(x) = 0.5 + 0.3 sin(2 pi x) and f_n(x) = f(x) + sin(9 n x)/n. The program checks on a grid that
|f_n - f| <= 1/n < epsilon for n = 4 and 8, and that f_2 leaves the band. The points on the right lie on a spiral that
winds into f, with f_1, f_2 and f_3 outside the ball and the later points inside it.
"""

import math

from mhb.figlib import FULL, figure

EPS = 0.3
XS = [i / 600 for i in range(601)]


def f(x):
    return 0.5 + 0.3 * math.sin(2 * math.pi * x)


def fn(n):
    return lambda x: f(x) + math.sin(9 * n * x) / n


for n in (4, 8):
    assert max(abs(fn(n)(x) - f(x)) for x in XS) <= 1 / n < EPS
assert max(abs(fn(2)(x) - f(x)) for x in XS) > EPS
ALT = ("Two panels. On the left, axes with x from 0 to 1, a wave f in a shaded band of half width epsilon, and two "
       "wiggly graphs f_4 and f_8 inside the band. On the right, a shaded disc about a point f, labelled with radius "
       "epsilon, and dots f_1, f_2, f_3 and so on that spiral into the point f.")


@figure("n3-nsp-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    c.view(-0.12, 3.05, -0.2, 1.3)
    up = [(x, f(x) + EPS) for x in XS]
    lo = [(x, f(x) - EPS) for x in XS[::-1]]
    c.region(up + lo, color="series1")
    c.axes(0, 1.05, -0.15, 1.15, xticks=(), yticks=(), over=0.05)
    c.curve([(x, f(x)) for x in XS], color="series1", width=1.1)
    c.curve([(x, fn(4)(x)) for x in XS], color="series2", width=0.6)
    c.curve([(x, fn(8)(x)) for x in XS], color="series3", width=0.6)
    c.label((0.4, f(0.4) + EPS), r"f + \varepsilon", pos="above right", size="footnotesize", color="series1")
    c.label((0.75, f(0.75) - EPS), r"f - \varepsilon", pos="below", size="footnotesize", color="series1")
    ctr, rad = (2.25, 0.55), 0.38
    c.region([(ctr[0] + rad * math.cos(2 * math.pi * k / 120), ctr[1] + rad * math.sin(2 * math.pi * k / 120))
              for k in range(120)], color="series1")
    c.circle(ctr, rad, color="series1", width=0.6)
    c.point(ctr, r=1.6)
    c.label(ctr, "f", pos="below right", size="footnotesize")
    edge = (ctr[0] + rad * math.cos(3.8), ctr[1] + rad * math.sin(3.8))
    c.segment(ctr, edge, color="series1", width=0.5)
    c.label(((ctr[0] + edge[0]) / 2, (ctr[1] + edge[1]) / 2), r"\varepsilon", pos="above", size="scriptsize",
            color="series1")
    for n in range(1, 13):
        r = rad * 0.9 * 1.2 ** (4 - n)
        assert (r > rad) == (n <= 3)
        a = 0.9 + 0.75 * (n - 1)
        p = (ctr[0] + r * math.cos(a), ctr[1] + r * math.sin(a))
        c.point(p, r=1.1, color="series2")
        if n <= 3:
            c.label(p, f"f_{n}", pos="left" if n == 3 else "right", size="scriptsize", color="series2")
    c.text((2.25, -0.02), "the space C[0, 1]", size="footnotesize")
