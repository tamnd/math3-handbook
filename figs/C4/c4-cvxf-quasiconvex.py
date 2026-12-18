"""C4, Chapter 2, fig:cvxf-quasiconvex. Two quasiconvex functions that are not convex.

(a) f(x) = sqrt|x|. Its sublevel set at the level 1 is the interval [-1, 1], drawn on the axis; the dashed chord from
(0, 0) to (1, 1) lies below the graph, so f is not convex. (b) f(x, y) = (x + 1)/(y + 1) on y > -1. The level curve
f = c is the line x + 1 = c (y + 1) through (-1, -1); the lines for c = -1/2, 0, 1/2, 1, 2 and 4 are drawn, and the
sublevel set f <= 1, the half-plane x <= y within y > -1, is tinted. The program checks the chord and that points of
each line have the value c."""

import math

import numpy as np

from mhb.figlib import FULL, figure

assert all(math.sqrt(abs(x)) >= x for x in np.linspace(0, 1, 1001))
assert math.sqrt(0.25) > 0.25
CS = (-0.5, 0, 0.5, 1, 2, 4)
BOX = (-1.5, 3.0, -1.0, 3.0)
for c in CS:
    for y in (0.0, 1.5, 2.9):
        x = c * (y + 1) - 1
        assert abs((x + 1) / (y + 1) - c) < 1e-12

ALT = ("Two panels. (a) A curve shaped like a gull's wing, the square root of |x|, with a dashed chord from the origin "
       "to (1, 1) below it, a dashed horizontal line at height 1, and the interval from -1 to 1 marked thick on the "
       "axis. (b) A fan of straight lines through the point (-1, -1), with the region above the line y = x tinted.")


@figure("c4-cvxf-quasiconvex", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def quasiconvex(a, b):
    a.view(-2.7, 2.9, -0.4, 2.0)
    a.axes(-2.5, 2.5, 0, 1.7, xlabel="x", ylabel="", xticks=[-1, 1], yticks=())
    a.segment((-2.5, 1), (2.5, 1), color="muted", width=0.5, dash="dashed")
    a.segment((-1, 0), (1, 0), color="accent", width=2.2)
    a.label((-2.5, 1), "1", pos="above right", size="footnotesize")
    a.segment((0, 0), (1, 1), color="ink", width=0.7, dash="dashed")
    a.function(lambda x: math.sqrt(abs(x)), -2.5, 2.5, n=401)
    a.caption = r"$\sqrt{\lvert x \rvert}$, with $\{ f \le 1 \} = [-1, 1]$"
    x0, x1, y0, y1 = BOX
    b.view(x0, x1 + 0.4, y0 - 0.3, y1 + 0.3)
    b.region([(x0, y0), (-1, -1), (y1, y1), (x0, y1)], color="accent", k=0.88)
    b.segment((x0, 0), (x1, 0), color="muted", width=0.4)
    b.segment((0, y0), (0, y1), color="muted", width=0.4)
    b.segment((x0, y0), (x1, y0), color="muted", width=0.4, dash="dashed")
    for c in CS:
        # the half-line (-1 + c t, -1 + t), t >= 0, up to the edge of the window: f is not defined below y = -1
        t = y1 + 0.3 + 1
        if c > 0:
            t = min(t, (x1 + 0.4 + 1) / c)
        elif c < 0:
            t = min(t, (x0 + 1) / c)
        b.segment((-1, -1), (-1 + c * t, -1 + t), color="accent" if c == 1 else "ink", width=1.0 if c == 1 else 0.5)
    b.point((-1, -1), color="ink", hollow=True)
    b.label((2.6, 2.6), "f = 1", pos="below right", size="footnotesize", color="accent")
    b.caption = r"$f(x, y) = (x + 1) / (y + 1)$"
