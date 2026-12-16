"""S24, Chapter 10, fig:are-left-right (01-are-rectangles.md).

The left sum and the right sum of y = x^2 on [0, 1] with n = 4 strips. The left rectangles lie under the curve and
the right ones stick out above it: L_4 = 14/64 and R_4 = 30/64.
"""
from fractions import Fraction

from mhb.figlib import WIDE, figure

N = 4
L = sum(Fraction(k, N) ** 2 for k in range(N)) / N
R = sum(Fraction(k, N) ** 2 for k in range(1, N + 1)) / N
assert L == Fraction(14, 64) and R == Fraction(30, 64) and L < Fraction(1, 3) < R

ALT = ("Two panels, each with the parabola y = x squared on [0, 1] and four rectangles of width 1/4. Left panel, the "
       "left sum: each rectangle has the height of the curve at its left edge, so all four lie under the curve and "
       "the first has height 0. Right panel, the right sum: each rectangle has the height at its right edge, so all "
       "four stick out above the curve and the last has height 1.")


def bars(c, start):
    for k in range(N):
        x0, x1 = k / N, (k + 1) / N
        h = ((k + start) / N) ** 2
        c.region([(x0, 0), (x1, 0), (x1, h), (x0, h)], edge="ink", width=0.5)
    c.axes(0, 1.1, 0, 1.1, xticks=[0.25, 0.5, 0.75, 1], yticks=[1], over=0.12,
           xticklabels=["$\\frac14$", "$\\frac12$", "$\\frac34$", "$1$"])
    c.function(lambda x: x * x, 0, 1.05)


@figure("s24-are-left-right", size=(WIDE, 2.3), panels=2, alt=ALT)
def left_right(a, b):
    bars(a, 0)
    a.caption = "left sum $L_4 = \\frac{14}{64}$"
    bars(b, 1)
    b.caption = "right sum $R_4 = \\frac{30}{64}$"
