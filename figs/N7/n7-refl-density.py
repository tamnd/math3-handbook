"""N7, Chapter 6, fig:refl-density. The function F(x) = x - x^2/2 and the density g(s) = 1 - s.

The functional phi(f) = int_0^1 int_0^t f(s) ds dt has nu([0, x]) = F(x) = x - x^2/2, and its density is g = F' = 1 - s.
The slope of the chord of F over an interval [a, a + h] is the difference quotient (F(a + h) - F(a))/h, which equals
g at the midpoint a + h/2, since F is a polynomial of degree 2. The program checks this for h = 1/4 and h = 1/8.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def F(x):
    return x - x * x / 2


def g(s):
    return 1 - s


STEPS = {}
for n in (4, 8):
    h = Q(1, n)
    STEPS[n] = []
    for i in range(n):
        a = i * h
        slope = (F(a + h) - F(a)) / h
        assert slope == g(a + h / 2)
        STEPS[n].append((float(a), float(a + h), float(slope)))
assert F(Q(1)) == Q(1, 2)

ALT = ("Two panels over the interval from 0 to 1. Left: the concave curve F rising from 0 to 1/2, with four "
       "straight chords over the quarters of the interval, just below the curve. Right: the line g falling from 1 "
       "to 0, and two staircases: one with four steps over the quarters and one with eight steps over the eighths. "
       "Each step meets the line at the middle of its interval.")


@figure("n7-refl-density", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def density(left, right):
    left.axes(0, 1.05, 0, 0.6, xlabel="x", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.5], over=0.08)
    left.path([(i / 100, F(i / 100)) for i in range(101)], color="series1", width=0.9)
    pts = [(i / 4, F(i / 4)) for i in range(5)]
    left.path(pts, color="series2", width=0.7, dash="dashed")
    for p in pts:
        left.point(p, r=1.2, color="series2")
    left.label((0.62, F(0.62)), "F", pos="above left", size="scriptsize")
    left.caption = r"$F(x) = x - \frac12 x^2$"
    right.axes(0, 1.05, 0, 1.15, xlabel="s", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.5, 1], over=0.08)
    right.path([(0, 1), (1, 0)], color="series1", width=0.9)
    for n, colour, dash in ((4, "series2", "solid"), (8, "muted", "dashed")):
        for a, b, y in STEPS[n]:
            right.path([(a, y), (b, y)], color=colour, width=0.8, dash=dash)
    right.label((0.88, g(0.88)), "g", pos="above right", size="scriptsize")
    right.caption = "$g(s) = 1 - s$ and the slopes"
