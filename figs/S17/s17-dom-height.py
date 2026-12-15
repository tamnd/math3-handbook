"""S17, Chapter 1, fig:dom-height (02-dom-notation.md).

The graph of f(x) = x^2 - 2x with the values f(3) = f(-1) = 3 as heights and f(1/2) = -3/4 as a depth.
"""
from fractions import Fraction as Q

from mhb.figlib import WIDE, figure

f = lambda x: x * x - 2 * x
assert f(3) == 3 and f(-1) == 3 and f(Q(1, 2)) == Q(-3, 4)


@figure("s17-dom-height", size=(WIDE, 2.4), aspect="auto", alt="An upward parabola through the origin and the point (2, 0). Vertical segments rise from -1 and from 3 on the x-axis to the graph at the height 3, and a short segment falls from 1/2 to the depth -3/4.")
def height(c):
    c.axes(-2, 4, -1.5, 5, xticks=[-1, 1, 2, 3], yticks=[1, 2, 3, 4], grid=True)
    c.function(f, -1.6, 3.6, color="ink", ymax=5)
    for x in (-1, 3):
        c.segment((x, 0), (x, 3), color="accent")
        c.point((x, 3), color="accent")
    c.segment((0.5, 0), (0.5, -0.75), color="accent")
    c.point((0.5, -0.75), color="accent")
    c.label((3, 1.5), "f(3)", pos="right", size="footnotesize", color="accent")
    c.label((-1, 1.5), "f(-1)", pos="left", size="footnotesize", color="accent")
    c.label((0.5, -0.75), r"f(\tfrac12)", pos="below right", size="footnotesize", color="accent")
