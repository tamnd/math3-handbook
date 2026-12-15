"""S15, Chapter 8, fig:qf-fraction (05-qf-reducible.md).

The graph of y = x + 6/x for 0.75 <= x <= 7.5 and the line y = 5. They meet at (2, 5) and (3, 5). The lowest point
of the curve is at x = sqrt 6, y = 2 sqrt 6.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

f = lambda x: x + 6 / x
assert f(2) == 5 and f(3) == 5 and abs(f(sqrt(6)) - 2 * sqrt(6)) < 1e-12


@figure("s15-qf-fraction", size=(WIDE, 2.4), aspect="auto", alt="A curve that comes down steeply from the upper left, has a lowest point near x = 2.45 just below the height 5, and rises again on the right. A horizontal line at height 5 meets the curve at x = 2 and x = 3, both marked.")
def fraction(c):
    c.axes(-0.3, 8, -0.3, 9.5, xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[3, 5, 7, 9], grid=True)
    c.function(f, 0.72, 7.6, color="ink")
    c.segment((0, 5), (7.8, 5), color="accent")
    c.point((2, 5), "(2, 5)", pos="below left", color="accent")
    c.point((3, 5), "(3, 5)", pos="below right", color="accent")
    c.label((7.6, 5), "y = 5", pos="above left", size="footnotesize", color="accent")
    c.label((5.6, f(5.6)), r"y = x + \frac{6}{x}", pos="above left", size="footnotesize")
