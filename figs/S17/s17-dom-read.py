"""S17, Chapter 1, fig:dom-read (03-dom-graph.md).

The graph of f(x) = (x + 1)(x - 1)(x - 3)/2 on [-1.7, 4.1] and the line y = 3/2, which meets it at x = 0 and
x = (3 +- sqrt 13)/2.
"""
import math

from mhb.figlib import WIDE, figure

f = lambda x: (x + 1) * (x - 1) * (x - 3) / 2
XS = [0, (3 - math.sqrt(13)) / 2, (3 + math.sqrt(13)) / 2]
assert all(math.isclose(f(x), 1.5) for x in XS) and f(0) == 1.5
assert all(f(r) == 0 for r in (-1, 1, 3))


@figure("s17-dom-read", size=(WIDE, 2.6), aspect="auto", alt="A curve that rises through -1, turns down near the y-axis, falls through 1, turns up near 2 and rises through 3. A horizontal dashed line at the height 1.5 meets it three times, near -0.3, at 0 and near 3.3.")
def read(c):
    c.axes(-2, 4.5, -5, 9, xticks=[-1, 1, 2, 3, 4], yticks=[-4, -2, 2, 4, 6, 8], grid=True)
    c.function(f, -1.7, 4.1, color="ink", ymax=9)
    c.segment((-2, 1.5), (4.5, 1.5), color="muted", dash="dashed")
    for x in XS:
        c.point((x, 1.5), color="accent")
        c.segment((x, 1.5), (x, 0), color="accent", dash="dotted")
    for r in (-1, 1, 3):
        c.point((r, 0), color="ink", hollow=True)
    c.label((4.4, 1.5), r"y = \tfrac32", pos="above left", size="footnotesize", color="muted")
