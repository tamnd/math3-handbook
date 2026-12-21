"""C4, Chapter 12, fig:ncvx-pl. A function that is not convex and satisfies the Polyak-Lojasiewicz inequality.

f(x) = x^2 + 3 sin^2 x has f'(x) = 2x + 3 sin 2x and f''(x) = 2 + 6 cos 2x, which is -4 at x = pi/2, so f is not
convex; f'' <= 8, so f is 8-smooth; f_inf = 0 at x = 0 only. The right panel plots the ratio f'(x)^2 / (2 f(x)) on a
grid of [-4, 4] with a logarithmic axis. The PL inequality with the constant mu asks that the ratio be at least mu.
The program checks that the least ratio on the grid is about 0.1755 (near x = -2.2017 and x = 2.2017), above the
constant 1/32 of prop:ncvx-pl-example, and that the ratio tends to 8 at 0."""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return x * x + 3 * math.sin(x) ** 2


def fp(x):
    return 2 * x + 3 * math.sin(2 * x)


GRID = [x for x in np.linspace(-4, 4, 80001) if abs(x) > 1e-9]
RATIO = [fp(x) ** 2 / (2 * f(x)) for x in GRID]
LOW = min(RATIO)
XLOW = GRID[RATIO.index(LOW)]
assert 0.1754 < LOW < 0.1756 and abs(abs(XLOW) - 2.2017) < 1e-3 and LOW > 1 / 32
assert abs(fp(1e-4) ** 2 / (2 * f(1e-4)) - 8) < 1e-5
assert min(2 + 6 * math.cos(2 * x) for x in GRID) < -3.99 and max(2 + 6 * math.cos(2 * x) for x in GRID) <= 8
assert all(abs(fp(x)) >= abs(x) / 2 for x in GRID)          # the bound of the proof of prop:ncvx-pl-example

ALT = ("Two panels. Left: the graph of x^2 + 3 sin^2 x for x from -4 to 4, a valley with its bottom at 0 and two "
       "shoulders near x = 2 and x = -2 where the curve bends the wrong way, so the function is not convex. Right: "
       "the ratio f'(x)^2/(2 f(x)) on a logarithmic axis, equal to 8 at the origin and never below 0.1755, which it "
       "reaches near x = 2.2 and x = -2.2; a dashed line marks the constant 1/32 of the text, below the whole curve.")


def lg(v):
    return math.log10(v)


@figure("c4-ncvx-pl", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def pl(a, b):
    a.view(-4.6, 4.9, -1.6, 20.5)
    a.axes(-4.2, 4.2, 0, 18, xticks=[-4, -2, 2, 4], yticks=[5, 10, 15], over=0.3)
    a.function(f, -4.1, 4.1, color="series1")
    a.caption = r"$f(x) = x^2 + 3\sin^2 x$"
    b.view(-4.6, 4.9, -2.3, 1.45)
    b.axes(-4.2, 4.2, -2, 1.1, ylabel="", origin=(0, -2), zero="", xticks=[-4, -2, 2, 4],
           yticks=[-2, -1, 0, 1], yticklabels=["0.01", "0.1", "1", "10"], over=0.25)
    pts = [(x, lg(r)) for x, r in zip(GRID[::40], RATIO[::40])]
    b.curve(pts, color="series1")
    b.segment((-4.2, lg(1 / 32)), (4.2, lg(1 / 32)), color="series2", width=0.8, dash="dashed")
    b.label((4.2, lg(1 / 32)), r"1/32", pos="right", color="series2", size="footnotesize")
    b.point((XLOW, lg(LOW)), color="ink", r=1.4)
    b.point((-XLOW, lg(LOW)), color="ink", r=1.4)
    b.caption = r"$f'(x)^2 / (2 f(x))$, log scale"
