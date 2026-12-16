"""S24, Chapter 10, fig:are-trapezoid (03-are-midpoint-trapezoid.md).

The trapezoid sum of y = x^2 on [0, 1] with n = 4: the chords join the points of the curve at the ends of the strips,
and the region under the chords is cut into four trapezoids. T_4 = (L_4 + R_4)/2 = 22/64, a little more than 1/3.
"""
from fractions import Fraction as F

from mhb.figlib import figure

N = 4
L = sum(F(k, N) ** 2 for k in range(N)) / N
R = sum(F(k, N) ** 2 for k in range(1, N + 1)) / N
T = sum((F(k, N) ** 2 + F(k + 1, N) ** 2) / 2 for k in range(N)) / N
assert T == (L + R) / 2 == F(22, 64) and T - F(1, 3) == F(1, 96)

ALT = ("Axes with x and y from 0 to 1. The parabola y = x squared on [0, 1]. Five points on the curve at x = 0, 1/4, "
       "1/2, 3/4 and 1 are joined by straight chords, and the region under the chords is cut into four shaded "
       "trapezoids. The chords lie a little above the curve.")


@figure("s24-are-trapezoid", size=(2.6, 2.3), alt=ALT)
def trapezoid(c):
    for k in range(N):
        x0, x1 = k / N, (k + 1) / N
        c.region([(x0, 0), (x1, 0), (x1, x1 * x1), (x0, x0 * x0)], edge="ink", width=0.5)
    c.axes(0, 1.1, 0, 1.1, xticks=[0.25, 0.5, 0.75, 1], yticks=[1], over=0.12,
           xticklabels=["$\\frac14$", "$\\frac12$", "$\\frac34$", "$1$"])
    c.function(lambda x: x * x, 0, 1.05)
    for k in range(N + 1):
        c.point((k / N, (k / N) ** 2), r=1.4)
