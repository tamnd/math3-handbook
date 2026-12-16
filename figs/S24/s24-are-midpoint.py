"""S24, Chapter 10, fig:are-midpoint (03-are-midpoint-trapezoid.md).

The midpoint sum of y = x^2 on [0, 1] with n = 4: each rectangle has the height of the curve at the middle of its
strip. A small piece sticks out on one side and a small gap opens on the other, so the errors nearly cancel:
M_4 = 21/64, against the area 1/3 = 21.33/64.
"""
from fractions import Fraction as F

from mhb.figlib import figure

N = 4
M = sum(F(2 * k + 1, 2 * N) ** 2 for k in range(N)) / N
assert M == F(21, 64) and F(1, 3) - M == F(1, 192)

ALT = ("Axes with x and y from 0 to 1. The parabola y = x squared on [0, 1] and four rectangles of width 1/4. Each "
       "rectangle has the height of the curve at the middle of its strip, marked by a dot. In each strip the "
       "rectangle sticks out above the curve on the left and leaves a small gap under it on the right.")


@figure("s24-are-midpoint", size=(2.6, 2.3), alt=ALT)
def midpoint(c):
    for k in range(N):
        x0, x1, xm = k / N, (k + 1) / N, (2 * k + 1) / (2 * N)
        c.region([(x0, 0), (x1, 0), (x1, xm * xm), (x0, xm * xm)], edge="ink", width=0.5)
        c.point((xm, xm * xm), r=1.4)
    c.axes(0, 1.1, 0, 1.1, xticks=[0.25, 0.5, 0.75, 1], yticks=[1], over=0.12,
           xticklabels=["$\\frac14$", "$\\frac12$", "$\\frac34$", "$1$"])
    c.function(lambda x: x * x, 0, 1.05)
