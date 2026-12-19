"""N7, Chapter 1, fig:bsp-opening. Two functions on [0, 1] and the sup distance between them.

The functions are g(x) = x and f(x) = x^2. Their difference x - x^2 is largest at x = 1/2, where it is 1/4. So f lies
in the band of half-width 1/4 around g and touches its lower edge at x = 1/2. The program checks the largest gap on a
fine grid, and the integral distances 1/6 and sqrt(1/30) that the text quotes.
"""

import math

from mhb.figlib import figure


def g(x):
    return x


def f(x):
    return x * x


EPS = 0.25
GRID = [i / 4000 for i in range(4001)]
GAP = max(g(x) - f(x) for x in GRID)
assert abs(GAP - EPS) < 1e-12 and abs(g(0.5) - f(0.5) - EPS) < 1e-15
assert all(g(x) - EPS - 1e-12 <= f(x) <= g(x) + EPS for x in GRID)       # f stays in the band
L1 = sum(g(x) - f(x) for x in [(i + 0.5) / 4000 for i in range(4000)]) / 4000
L2 = math.sqrt(sum((g(x) - f(x)) ** 2 for x in [(i + 0.5) / 4000 for i in range(4000)]) / 4000)
assert abs(L1 - 1 / 6) < 1e-7 and abs(L2 - math.sqrt(1 / 30)) < 1e-7

ALT = ("On the interval from 0 to 1, the straight line g(x) = x inside a shaded band of half-width 1/4 above and below "
       "it, and the parabola f(x) = x squared. The parabola stays inside the band and touches its lower edge at "
       "x = 1/2, where a short vertical segment of length 1/4 joins the two graphs.")


@figure("n7-bsp-opening", size=(3.4, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 1.1, -0.3, 1.3, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    band = [(x, g(x) + EPS) for x in (0, 1)] + [(x, g(x) - EPS) for x in (1, 0)]
    c.region(band, color="accent", k=0.85)
    c.segment((0, -EPS), (1, 1 - EPS), color="accent", width=0.4, dash="dashed")
    c.segment((0, EPS), (1, 1 + EPS), color="accent", width=0.4, dash="dashed")
    c.function(g, 0, 1, n=2, color="accent", width=1.2)
    c.function(f, 0, 1, n=200, color="ink", width=1.2)
    c.segment((0.5, f(0.5)), (0.5, g(0.5)), color="ink", width=0.8)
    c.point((0.5, f(0.5)), r=1.6)
    c.point((0.5, g(0.5)), r=1.6, color="accent")
    c.label((0.5, 0.375), r"\varepsilon", pos="left", size="footnotesize", gap=2)
    c.label((0.9, g(0.9)), "g", pos="above left", color="accent", size="footnotesize", gap=3)
    c.label((0.75, f(0.75)), "f", pos="above left", size="footnotesize", gap=2)
