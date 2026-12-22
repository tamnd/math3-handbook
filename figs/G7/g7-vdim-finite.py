"""G7, Chapter 4, fig:vdim-finite. The hyperbola xy = 1 mapped to a line in two ways.

Left: along the lines x + y = t; the fibre over t is the set of the roots of x^2 - tx + 1. Right: along the lines x = c;
the fibre over c is one point for c != 0 and empty for c = 0. The program computes the real fibres that are drawn.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style


def fibre_sum(t):
    d = t * t - 4
    return [] if d < 0 else sorted({(t - math.sqrt(d)) / 2, (t + math.sqrt(d)) / 2})


assert [len(fibre_sum(t)) for t in (-3, -2, -1, 0, 1, 2, 3)] == [2, 1, 0, 0, 0, 1, 2]
for t in (-3, -2, 2, 3):
    for x in fibre_sum(t):
        assert abs(x + 1 / x - t) < 1e-12

ALT = ("Two panels with the hyperbola xy = 1. Left: slanted parallel lines x + y = t. The outer ones meet the hyperbola in "
       "two points, two of them touch it, and the dashed one in the middle misses it. Right: vertical lines x = c, each "
       "with one point of the hyperbola, except the dashed line x = 0, which has none.")

L = 3.3


def base(c):
    c.view(-L - 0.3, L + 0.3, -L - 0.3, L + 0.5)
    c.axes(-L, L, -L, L, xticks=(), yticks=(), zero="", over=0.3, xlabel="")
    c.label((L + 0.3, 0), "x", pos="right", gap=2)
    for s in (1, -1):
        x = np.geomspace(1 / L, L, 60)
        c.curve([(s * a, s / a) for a in x])


@figure("g7-vdim-finite", size=(WIDE * 0.95, 2.3), panels=2, alt=ALT)
def finite(a, b):
    base(a)
    for t in (-3, -2, 0, 2, 3):
        lo, hi = max(-L, t - L), min(L, t + L)
        a.segment((lo, t - lo), (hi, t - hi), color="muted", width=style.CONSTR, dash="dashed" if t == 0 else "solid")
        for x in fibre_sum(t):
            a.point((x, 1 / x))
    a.label((L, 2 - L), "t = 2", pos="right", size="footnotesize", gap=2)
    a.label((L, -L), "t = 0", pos="right", size="footnotesize", gap=2)
    base(b)
    for x in (-2, -1, -0.5, 0.5, 1, 2):
        b.segment((x, -L), (x, L), color="muted", width=style.CONSTR)
        b.point((x, 1 / x))
    b.segment((0, -L), (0, L), color="ink", width=1.2, dash="dashed")
    b.label((2, -L), "c = 2", pos="below", size="footnotesize", gap=2)
    b.label((0, -L), "c = 0", pos="below", size="footnotesize", gap=2)
