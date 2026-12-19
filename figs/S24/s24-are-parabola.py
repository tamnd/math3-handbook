"""S24, Chapter 10, fig:are-parabola (02-are-sums.md).

The parabolic segment of Archimedes: the region between y = x^2 and the chord from (-1, 1) to (2, 4). The trapezoid
under the chord has area 15/2, the region under the parabola has area 1/3 + 8/3 = 3, so the segment has area 9/2. The
triangle with its third corner on the parabola at x = 1/2 has area 27/8, and 9/2 = (4/3)(27/8).
"""
from fractions import Fraction as F

from mhb.figlib import figure

a, b = F(-1), F(2)
trap = (b - a) * (a * a + b * b) / 2
under = (b ** 3 - a ** 3) / 3
seg = trap - under
m = (a + b) / 2
tri = abs((b - a) * (m * m - a * a) - (m - a) * (b * b - a * a)) / 2
assert trap == F(15, 2) and under == 3 and seg == F(9, 2) and tri == F(27, 8) and seg == F(4, 3) * tri

ALT = ("Axes with x from -1.5 to 2.5 and y from 0 to 4.5. The parabola y = x squared and the chord from (-1, 1) to "
       "(2, 4). The region between the chord and the parabola is shaded. A triangle inside it has its corners at the "
       "two ends of the chord and at the point (1/2, 1/4) on the parabola, where the tangent is parallel to the "
       "chord.")


@figure("s24-are-parabola", size=(2.6, 2.6), aspect="auto", alt=ALT)
def parabola(c):
    c.axes(-1.5, 2.4, 0, 4.4, xticks=[-1, 2], yticks=[4], over=0.2)
    pts = [(-1 + 3 * i / 100, (-1 + 3 * i / 100) ** 2) for i in range(101)]
    c.region(pts)
    c.segment((0, 0), (0, 2), color="ink", width=0.5)   # the y axis again, over the tinted region
    c.function(lambda x: x * x, -1.4, 2.1)
    c.segment((-1, 1), (2, 4))
    c.polygon([(-1, 1), (0.5, 0.25), (2, 4)], color="muted", width=0.6, dash="dashed")
    c.point((-1, 1))
    c.point((2, 4))
    c.point((0.5, 0.25))
