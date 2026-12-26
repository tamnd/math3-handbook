"""C4, Chapter 12, fig:ncvx-opening. Gradient descent on f(x, y) = x^2/2 - y^2/2 + y^4/4 from random starts.

The function has a strict saddle at 0 and two minima at (0, 1) and (0, -1), with the value -1/4. The program draws
level curves of f, and the paths of gradient descent with the step 1/8 from the first twelve of the random starts of
TestRandomStarts in examples/C4/nonconvex (SplitMix64 from the seed 12, uniform in [-1, 1]^2). It checks that each path
ends at the minimum on the side of the sign of its y_0, as the Go test does for all 1000 starts, and that the level
curves lie on their levels."""

import math

from _c4ncvx import run, saddle, saddle_level
from _c4prox import Rand
from mhb.figlib import WIDE, figure

LEVELS = (-0.2, -0.1, 0.0, 0.25, 0.6)
for c in LEVELS:
    for curve in saddle_level(c):
        assert all(abs(saddle(x, y) - c) < 1e-9 for x, y in curve)

R = Rand(12)
STARTS = [(R.uniform(), R.uniform()) for _ in range(12)]
PATHS = []
for x0, y0 in STARTS:
    path, _ = run(x0, y0)
    end = path[-1]
    assert math.hypot(end[0], end[1] - math.copysign(1, y0)) < 1e-9
    PATHS.append(path[:60])

ALT = ("Level curves of f(x, y) = x^2/2 - y^2/2 + y^4/4 in the square from -2 to 2: two small ovals around each of "
       "the minima (0, 1) and (0, -1), a figure eight through the saddle at the origin, and larger closed curves "
       "around both. Twelve paths of gradient descent start at random points of [-1, 1]^2; each moves toward the "
       "y-axis and ends at the minimum on its own side of the x-axis. A hollow dot marks the saddle and filled dots "
       "the minima.")


@figure("c4-ncvx-opening", size=(WIDE, 2.9), alt=ALT)
def opening(c):
    c.view(-2.3, 2.3, -1.55, 1.55)
    for lev in LEVELS:
        for curve in saddle_level(lev):
            c.path(curve, color="muted", width=0.5, closed=True)
    c.segment((-2.2, 0), (2.2, 0), color="light", width=0.4)
    c.segment((0, -1.5), (0, 1.5), color="light", width=0.4)
    for (x0, y0), path in zip(STARTS, PATHS):
        col = "series1" if y0 > 0 else "series2"
        c.path(path, color=col, width=0.8)
        c.point((x0, y0), color=col, r=1.1)
    c.point((0, 0), color="ink", hollow=True, r=1.8)
    c.point((0, 1), color="ink", r=1.8)
    c.point((0, -1), color="ink", r=1.8)
    c.label((0, 0), "0", pos="below right", size="footnotesize", halo=True)
    c.label((0, 1), "(0, 1)", pos="above right", size="footnotesize", halo=True)
    c.label((0, -1), "(0, -1)", pos="below right", size="footnotesize", halo=True)
    c.label((2.2, 0), "x", pos="below", size="footnotesize")
    c.label((0, 1.5), "y", pos="right", size="footnotesize", halo=True)
