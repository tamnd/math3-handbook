"""S17, Chapter 3, fig:eo-even (01-eo-even.md).

y = x^4 - 4x^2 + 3, even, with the roots +-1, +-sqrt 3 and the lowest points (+-sqrt 2, -1).
"""
import math

from mhb.figlib import WIDE, figure

f = lambda x: x ** 4 - 4 * x * x + 3
r = math.sqrt(3)
assert f(1) == 0 and abs(f(r)) < 1e-12 and abs(f(math.sqrt(2)) + 1) < 1e-12 and f(-1.7) == f(1.7)


@figure("s17-eo-even", size=(WIDE, 2.6), aspect="auto", alt="A W-shaped curve, symmetric in the y-axis, with its top in the middle at (0, 3), two low points at height -1, and four roots at plus and minus 1 and plus and minus the square root of 3.")
def even(a):
    a.axes(-2.3, 2.3, -1.6, 4.4, xticks=[-2, -1, 1, 2], yticks=[-1, 1, 2, 3, 4])
    a.function(f, -2.15, 2.15, color="ink", ymax=4.4)
    for x in (-r, -1, 1, r):
        a.point((x, 0), color="accent")
    a.point((-math.sqrt(2), -1), color="accent")
    a.point((math.sqrt(2), -1), color="accent")
    a.segment((-math.sqrt(2), -1), (math.sqrt(2), -1), color="muted", dash="dotted")
    a.label((2.1, f(2.1)), "y = x^4 - 4x^2 + 3", pos="left", size="footnotesize")
