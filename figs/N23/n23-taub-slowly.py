"""N23, Chapter 4, fig:taub-slowly. The slowly decreasing function h(x) = 1 - (x - floor x).

It falls with the slope -1 and jumps upward by 1 at each integer. The box begins at the point (x0, h(x0)) with
x0 = 1.3, has the width delta = 0.4 and goes down by eps = 0.4. The program checks h(y) >= h(x) - eps for all x on a grid
and all y in [x, x + delta], and that the graph leaves the box at its right side at the lowest point.
"""

import math

from mhb.figlib import FULL, figure

DELTA = EPS = 0.4
X0 = 1.3


def h(x):
    return 1 - (x - math.floor(x + 1e-12))


for _i in range(401):
    for _j in range(41):
        assert h(_i / 100 + DELTA * _j / 40) >= h(_i / 100) - EPS - 1e-9
assert abs(h(X0 + DELTA) - (h(X0) - EPS)) < 1e-12

ALT = ("A graph like the teeth of a saw. On each interval between two integers it falls from 1 to 0 on a straight line, "
       "and at each integer it jumps back to 1. A shaded box of width 0.4 begins at the point 1.3 on the graph and "
       "goes down by 0.4. The graph crosses the box from the upper left corner to the lower right corner.")


@figure("n23-taub-slowly", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def slowly(c):
    c.axes(0, 4.1, 0, 1.15, xlabel="x", ylabel="h", xticks=[1, 2, 3, 4], yticks=[1], over=0.12, zero="",
           origin=(0, 0))
    y0 = h(X0)
    c.region([(X0, y0 - EPS), (X0 + DELTA, y0 - EPS), (X0 + DELTA, y0), (X0, y0)], color="series2", k=0.8,
             edge="series2", width=0.6)
    for n in range(4):
        c.segment((n, 1), (n + 1, 0), color="series1", width=1.2)
        if n:
            c.segment((n, 0), (n, 1), color="muted", width=0.5, dash="dotted")
    for n in range(4):
        c.point((n, 1), color="series1", r=1.7)
        c.point((n + 1, 0), color="series1", hollow=True, r=1.7)
    c.point((X0, y0), color="series2", r=1.7)
    c.label((X0 + DELTA / 2, y0), r"\delta", pos="above", size="scriptsize", color="series2", gap=3)
    c.label((X0, y0 - EPS / 2), r"\varepsilon", pos="left", size="scriptsize", color="series2", gap=3)
