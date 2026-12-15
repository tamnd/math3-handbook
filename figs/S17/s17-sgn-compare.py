"""S17, Chapter 12, fig:sgn-compare (03-sgn-rational.md).

y = 6/x and y = x - 1 meet at x = -2 and x = 3. 6/x > x - 1 exactly on (-oo, -2) and (0, 3).
"""
from mhb.figlib import WIDE, figure

h = lambda x: 6 / x
l = lambda x: x - 1
assert h(-2) == l(-2) == -3 and h(3) == l(3) == 2
assert h(-3) > l(-3) and h(-1) < l(-1) and h(1) > l(1) and h(4) < l(4)


@figure("s17-sgn-compare", size=(WIDE, 2.8), aspect="auto", alt="The two branches of the hyperbola y equals 6 over x and the line y equals x minus 1. They meet at minus 2 and at 3. Thick segments on the x-axis mark where the hyperbola is above the line: left of minus 2, and between 0 and 3.")
def compare(c):
    c.axes(-6.3, 6.3, -7, 7, xticks=[-6, -4, -2, 2, 4, 6], yticks=[-6, -4, -2, 2, 4, 6], grid=True)
    c.function(h, -6.2, -0.86, color="series1", ymax=7)
    c.function(h, 0.86, 6.2, color="series1", ymax=7)
    c.function(l, -6, 6.2, color="series2", dash="dashed", ymax=7)
    c.segment((-6.3, 0), (-2, 0), color="series1", width=2.4)
    c.segment((0, 0), (3, 0), color="series1", width=2.4)
    for p in ((-2, -3), (3, 2)):
        c.point(p, color="ink", r=2.0)
    for r in (-2, 0, 3):
        c.point((r, 0), color="series1", hollow=True, r=2.2)
    c.label((1.2, 5.4), "y = \\frac{6}{x}", pos="right", size="footnotesize", color="series1")
    c.label((5.0, 4.0), "y = x - 1", pos="below right", size="footnotesize", color="series2")
