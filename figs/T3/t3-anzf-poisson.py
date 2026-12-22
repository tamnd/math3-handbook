"""T3, Chapter 2, fig:anzf-poisson. The shifts of f(x) = exp(-4 pi x^2), their sum F, and its Fourier sums.

The Fourier coefficients of F are (1/2) exp(-pi n^2/4) by thm:anzf-poisson. The program checks the largest gaps between
F and the sums of 1, 2 and 3 terms (n and -n count as one term): 0.5000, 0.0441 and 0.0009."""

import math

from mhb.figlib import FULL, figure


def f(x):
    return math.exp(-4 * math.pi * x * x)


def F(x):
    return sum(f(n + x) for n in range(-6, 7))


def partial(x, terms):
    return 0.5 + sum(math.exp(-math.pi * n * n / 4) * math.cos(2 * math.pi * n * x) for n in range(1, terms))


GRID = [i / 1000 for i in range(-1000, 2001)]
for terms, gap in ((1, 0.5000), (2, 0.0441), (3, 0.0009)):
    assert abs(max(abs(F(x) - partial(x, terms)) for x in GRID) - gap) < 5e-5

ALT = ("Two plots for x from -1 to 2. Left: narrow bells with height 1 at the integers and a thick curve through their "
       "tops, their sum. Right: the same thick curve, a horizontal dotted line at height one half, a dashed cosine wave "
       "that is a little below the curve at the integers, and a thin curve that lies on the thick one.")


@figure("t3-anzf-poisson", size=(FULL, 1.8), panels=2, aspect="auto", share=False, alt=ALT)
def poisson(a, b):
    for c in (a, b):
        c.axes(-1, 2, 0, 1.1, xlabel="x", ylabel="", xticks=[-1, 0, 1, 2], yticks=[1], over=0.12, zero="",
               bare=("y1",))
        c.label((-0.03, 1.1), "1", pos="left", size="footnotesize")
    a.function(F, -1, 2, n=600, color="series1", width=1.6)
    for n in range(-3, 3):
        lo, hi = max(-1, -n - 0.62), min(2, -n + 0.62)
        if lo < hi:
            a.function(lambda x, n=n: f(n + x), lo, hi, n=160, color="series2", width=0.6)
    a.caption = "the shifts and their sum"
    b.function(F, -1, 2, n=600, color="series1", width=1.6)
    b.segment((-1, 0.5), (2, 0.5), color="series3", width=0.9, dash="dotted")
    b.function(lambda x: partial(x, 2), -1, 2, n=600, color="series2", width=0.9, dash="dashed")
    b.function(lambda x: partial(x, 3), -1, 2, n=600, color="ink", width=0.5)
    b.caption = "the Fourier sums"
