"""C4, Chapter 12, fig:ncvx-stable-manifold. Gradient descent near the saddle of x^2/2 - y^2/2 + y^4/4.

With the step 1/8 one step maps (x, y) to (7x/8, y(9/8 - y^2/8)). Near the saddle x shrinks by 7/8 and y grows by
9/8 at each step. Paths start at x_0 = +-1.2 with y_0 in {0, +-0.002, +-0.02, +-0.1, +-0.35}. Those with y_0 = 0 stay
on the line y = 0 and converge to the saddle, the stable manifold of prop:ncvx-saddle-example; the others come close
to the saddle and leave it along the y-axis, the later the smaller |y_0| is. The program checks the two limits."""

import math

from _c4ncvx import run
from mhb.figlib import WIDE, figure

YS = (0.0, 0.002, -0.002, 0.02, -0.02, 0.1, -0.1, 0.35, -0.35)
PATHS = []
for x0 in (-1.2, 1.2):
    for y0 in YS:
        path, _ = run(x0, y0)
        end = path[-1]
        if y0 == 0:
            assert math.hypot(*end) < 1e-9
        else:
            assert math.hypot(end[0], end[1] - math.copysign(1, y0)) < 1e-9
        PATHS.append((y0, [p for p in path if abs(p[1]) <= 1.05][:200]))

ALT = ("Paths of gradient descent near the saddle at the origin, for x from -1.2 to 1.2 and y from -1 to 1. Paths "
       "start on the left and right edges at several heights. The two that start on the x-axis run along it into the "
       "saddle; the x-axis, the stable line, is drawn thick. The others first move toward the origin and then turn "
       "up or down along the y-axis toward the minima (0, 1) and (0, -1); the closer a start is to the x-axis, the "
       "closer its path comes to the saddle before it turns.")


@figure("c4-ncvx-stable-manifold", size=(WIDE, 2.4), alt=ALT)
def stable(c):
    c.view(-1.45, 1.55, -1.25, 1.25)
    c.segment((-1.3, 0), (1.3, 0), color="series3", width=1.6)
    c.segment((0, -1.05), (0, 1.05), color="muted", width=0.5, dash="dashed")
    for y0, path in PATHS:
        if y0 == 0:
            continue
        col = "series1" if y0 > 0 else "series2"
        c.path(path, color=col, width=0.8)
        c.point(path[0], color=col, r=1.0)
    c.point((0, 0), color="ink", hollow=True, r=1.8)
    c.point((0, 1), color="ink", r=1.8)
    c.point((0, -1), color="ink", r=1.8)
    c.label((1.3, 0), "y = 0", pos="right", size="footnotesize", color="series3")
    c.label((0, 1), "(0, 1)", pos="above", size="footnotesize")
    c.label((0, -1), "(0, -1)", pos="below", size="footnotesize")
