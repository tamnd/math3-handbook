"""N3, Chapter 10, fig:asc-grid-proof.

The proof that an equicontinuous sequence that converges on a dense set converges uniformly. The two functions
f(x) = 0.55 + 0.3 sin(2 pi x) and g(x) = f(x) + 0.05 + 0.05 sin(7 x + 1) on [0, 1] have slopes at most 1.9 and 2.3,
so with epsilon = 0.9 and delta = 0.12 each of them changes by less than epsilon / 3 over a step shorter than delta.
The points d_i = 0.1, 0.3, 0.5, 0.7, 0.9 form a delta-net of [0, 1], since the open intervals of radius delta
about them cover [0, 1], and |f(d_i) - g(d_i)| <= 0.1 < epsilon / 3.
At x = 0.82 the chain f(x), f(d_5), g(d_5), g(x) has three steps, each shorter than epsilon / 3.

The method: the program checks the slopes by the derivatives, the net, the gaps at the d_i and the chain at x.
"""

import math

from mhb.figlib import FULL, figure

EPS, DELTA = 0.9, 0.12
DS = (0.1, 0.3, 0.5, 0.7, 0.9)
X, D = 0.82, 0.9


def f(x):
    return 0.55 + 0.3 * math.sin(2 * math.pi * x)


def g(x):
    return f(x) + 0.05 + 0.05 * math.sin(7 * x + 1)


assert 0.3 * 2 * math.pi < 1.9 and 0.3 * 2 * math.pi + 0.35 < 2.3 and 2.3 * DELTA < EPS / 3
assert all(min(abs(x / 1000 - d) for d in DS) < DELTA for x in range(1001))
assert all(abs(f(d) - g(d)) <= 0.1 for d in DS)
assert abs(X - D) < DELTA and abs(f(X) - f(D)) < EPS / 3 and abs(g(X) - g(D)) < EPS / 3
XS = [i / 400 for i in range(401)]
ALT = ("Axes with x from 0 to 1. Two close wavy curves f_n and f_m. Five points d_1 to d_5 on the x-axis, each with "
       "a short bar of length 2 delta under it, and the bars cover the interval. Dots mark both curves above each "
       "d_i. Near d_5 a point x is marked, and dashed vertical lines join the two curves at x and at d_5.")


@figure("n3-asc-grid-proof", size=(FULL * 0.65, 2.3), aspect="auto", alt=ALT)
def grid(c):
    c.view(-0.1, 1.2, -0.2, 1.02)
    c.axes(0, 1.05, 0, 0.95, xlabel="x", ylabel="", xticks=(), yticks=(), over=0.08)
    c.curve([(x, f(x)) for x in XS], color="series1", width=0.8)
    c.curve([(x, g(x)) for x in XS], color="series2", width=0.8)
    c.label((0.25, f(0.25)), "f_n", pos="below", size="scriptsize", color="series1")
    c.label((0.2, g(0.2)), "f_m", pos="above", size="scriptsize", color="series2")
    for i, d in enumerate(DS):
        y = -0.08 if i % 2 else -0.13
        c.segment((max(d - DELTA, 0), y), (min(d + DELTA, 1), y), color="ink", width=0.6)
        c.point((d, 0), r=1.2)
        c.label((d, 0), f"d_{i + 1}", pos="above", size="scriptsize")
        c.point((d, f(d)), r=1.2, color="series1")
        c.point((d, g(d)), r=1.2, color="series2")
    c.segment((X, 0), (X, g(X)), color="muted", width=0.4, dash="dashed")
    c.segment((D, f(D)), (D, g(D)), color="ink", width=0.6, dash="dashed")
    c.point((X, f(X)), r=1.2, hollow=True)
    c.point((X, g(X)), r=1.2, hollow=True)
    c.label((X, 0), "x", pos="above", size="scriptsize")
