"""C23, Chapter 1, fig:popu-ricker. The Ricker map f(x) = x e^{r(1-x)} for r = 1.5 and r = 2, between the lines
y = x and y = 2 - x.

For 0 < r <= 2 the graph lies strictly between the two lines when x is not 1, which is |f(x) - 1| < |x - 1|. At
r = 2 the graph touches the line y = 2 - x at x = 1. The program checks the inequality on a grid, and draws the
orbit of 0.2 for r = 1.5 as a cobweb.
"""

import math

from mhb.figlib import FULL, figure


def f(r, x):
    return x * math.exp(r * (1 - x))


GRID = [k / 1000 for k in range(1, 3001) if k != 1000]
assert all(abs(f(r, x) - 1) < abs(x - 1) for r in (1.5, 2) for x in GRID)
COB = [(0.2, 0.0)]
x = 0.2
for _ in range(6):
    y = f(1.5, x)
    COB += [(x, y), (y, y)]
    x = y
assert abs(COB[2][0] - 0.6640) < 5e-5

ALT = ("A frame from 0 to 3 in x and from 0 to 2.2 in y. Two straight lines cross at the point (1, 1): the diagonal y = x and the "
       "falling line y = 2 - x. Two humped curves start at the origin, rise to a top and fall back towards 0. Each "
       "stays inside the wedge between the two lines on both sides of 1. The curve for r = 2 touches the falling "
       "line at (1, 1). A staircase path from x = 0.2 between the curve for r = 1.5 and the diagonal spirals into "
       "the point (1, 1).")


@figure("c23-popu-ricker", size=(0.6 * FULL, 2.6), aspect="auto", alt=ALT)
def ricker(c):
    c.axes(0, 3, 0, 2.2, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2], over=0.15)
    c.segment((0, 0), (2.2, 2.2), color="muted")
    c.segment((0, 2), (2.2, -0.0), color="muted", dash="dashed")
    c.polyline(COB, color="light")
    c.curve([(k / 100, f(1.5, k / 100)) for k in range(0, 301)], color="series1")
    c.curve([(k / 100, f(2, k / 100)) for k in range(0, 301)], color="series2")
    c.label((2.2, 2.2), "y = x", pos="right", size="footnotesize", color="muted")
    c.label((0, 2), "y = 2 - x", pos="above right", size="footnotesize", color="muted")
    c.label((2.3, 1.45), "r = 1.5", pos="right", size="footnotesize", color="series1")
    c.label((2.3, 1.2), "r = 2", pos="right", size="footnotesize", color="series2")
