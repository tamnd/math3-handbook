"""G1, Chapter 5, fig:tcpt-proper. A proper map and a map that is not proper.

Left: f(x) = x^3 - x. The preimage of [-1, 1] is the interval [-A, A], where A is the real root of x^3 - x = 1, found by
bisection; by oddness -A is the root of x^3 - x = -1. The program checks on a grid of [-3, 3] that |f(x)| <= 1 holds
exactly for |x| <= A. Right: g(x) = arctan x. Each value lies in (-pi/2, pi/2), inside [-2, 2], so the preimage of
[-2, 2] is the whole line; the drawn part of it runs to the edges.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

lo, hi = 1.0, 2.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mid ** 3 - mid < 1 else (lo, mid)
A = lo
for x in np.linspace(-3, 3, 6001):
    if abs(abs(x) - A) > 1e-6:
        assert (abs(x ** 3 - x) <= 1) == (abs(x) <= A)
assert all(abs(math.atan(x)) < math.pi / 2 < 2 for x in np.linspace(-50, 50, 1001))
ALT = ("Two panels. (a) The graph of x cubed minus x, an S-shaped curve; a shaded horizontal band between heights -1 "
       "and 1, and the part of the horizontal axis below it where the curve stays in the band, a closed bounded "
       "interval, drawn thick. (b) The graph of arctan x between two dashed horizontal asymptotes; a shaded band "
       "between heights -2 and 2 holds the whole graph, so the whole horizontal axis is drawn thick, with arrows at "
       "both ends.")


@figure("g1-tcpt-proper", size=(FULL, 2.2), panels=2, alt=ALT)
def proper(a, b):
    a.view(-2.2, 2.2, -2.3, 2.3)
    a.region([(-2.1, -1), (2.1, -1), (2.1, 1), (-2.1, 1)], color="accent", k=0.85)
    a.segment((-2.1, 0), (2.1, 0), color="muted", width=0.5)
    a.segment((0, -2.2), (0, 2.2), color="muted", width=0.5)
    xs = np.linspace(-1.62, 1.62, 200)
    a.path([(x, x ** 3 - x) for x in xs], color="ink", width=1.0)
    a.segment((-A, 0), (A, 0), color="accent", width=2.4)
    a.point((-A, 0), r=1.6, color="accent")
    a.point((A, 0), r=1.6, color="accent")
    a.label((0, 1), "1", pos="above left", size="scriptsize", gap=2)
    a.label((0, -1), "-1", pos="below left", size="scriptsize", gap=2)
    a.label((1.62, 1.62 ** 3 - 1.62), "x^3 - x", pos="right", size="scriptsize", gap=3)
    b.view(-4.4, 4.4, -2.3, 2.3)
    b.region([(-4.2, -2), (4.2, -2), (4.2, 2), (-4.2, 2)], color="accent", k=0.85)
    b.segment((0, -2.2), (0, 2.2), color="muted", width=0.5)
    for s in (1, -1):
        b.segment((-4.2, s * math.pi / 2), (4.2, s * math.pi / 2), color="muted", width=0.5, dash="dashed")
    b.path([(x, math.atan(x)) for x in np.linspace(-4.2, 4.2, 200)], color="ink", width=1.0)
    b.segment((-4.2, 0), (4.2, 0), color="accent", width=2.4, arrow="<->")
    b.label((0, 2), "2", pos="above left", size="scriptsize", gap=2)
    b.label((0, -2), "-2", pos="below left", size="scriptsize", gap=2)
    b.label((3.0, math.atan(3.0)), r"\arctan x", pos="below right", size="scriptsize", gap=3)
