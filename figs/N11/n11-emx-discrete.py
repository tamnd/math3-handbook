"""N11, Chapter 5, fig:emx-discrete. Centered differences for -u'' + 40u' = 0 on (0, 1), u(0) = 0, u(1) = 1.

The grid function is W_i = (r^i - 1)/(r^n - 1) with r = (1 + bh/2)/(1 - bh/2). For n = 10 we have bh = 4 and r = -3,
and for n = 40 we have bh = 1 and r = 3. The program checks the difference equation and the values at the last points.
"""

import math

from mhb.figlib import FULL, figure

B = 40


def grid(n):
    p = B / n
    r = (1 + p / 2) / (1 - p / 2)
    w = [(r ** i - 1) / (r ** n - 1) for i in range(n + 1)]
    for i in range(1, n):
        assert abs(-(1 + p / 2) * w[i - 1] + 2 * w[i] - (1 - p / 2) * w[i + 1]) < 1e-12
    return w


def exact(x):
    return math.expm1(B * x) / math.expm1(B)


COARSE, FINE = grid(10), grid(40)
assert abs(COARSE[9] + 0.3334) < 1e-4 and abs(FINE[39] - 0.3333) < 1e-4 and abs(exact(0.975) - 0.3679) < 1e-4
assert all(a <= b for a, b in zip(FINE, FINE[1:])) and COARSE[8] > 0 > COARSE[9]

ALT = ("Two panels over the interval from 0.4 to 1, each with a smooth curve that stays near 0 and rises to 1 close to the "
       "right end. (a) Points at the distance 0.1, joined by segments, swing above and below the axis with a growing "
       "size and reach -0.33 before the end. (b) Points at the distance 0.025 rise and stay close to the curve.")


@figure("n11-emx-discrete", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    for c, w in ((one, COARSE), (two, FINE)):
        n = len(w) - 1
        c.axes(0.4, 1, -0.4, 1.05, xlabel="", ylabel="u", xticks=[0.6, 0.8, 1], yticks=[0.5, 1],
               origin=(0.4, 0), over=0.04)
        c.label((1.04, 0), "x", pos="right", gap=2)
        c.label((0.4, 0), "0", pos="left", size="footnotesize", gap=5)
        c.label((0.405, -0.09), "0.4", pos="right", size="footnotesize", gap=2)
        c.path([(0.4 + 0.6 * i / 200, exact(0.4 + 0.6 * i / 200)) for i in range(201)], color="muted", width=1.2)
        pts = [(i / n, w[i]) for i in range(n + 1) if i / n > 0.399]
        c.path(pts, color="accent", width=0.9)
        for p in pts:
            c.point(p, color="accent", r=1.6)
