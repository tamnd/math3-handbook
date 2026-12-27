"""N15, Chapter 2, fig:hart-riemann. A zero set near the point a and the circle of integration.

The zero set is w^2 = z'^2 (1 + z') with real coordinates. The program checks that it goes through a = 0 and does not
meet the lines |w| = c over |z'| < delta.
"""

import numpy as np

from mhb.figlib import WIDE, figure

DELTA, C, Z0 = 0.6, 0.95, 0.38
s = np.linspace(-1.42, 1.42, 241)
ZERO = np.column_stack([s ** 2 - 1, s * (s ** 2 - 1)])
assert np.allclose(ZERO[:, 1] ** 2, ZERO[:, 0] ** 2 * (1 + ZERO[:, 0]))
near = ZERO[np.abs(ZERO[:, 0]) <= DELTA]
assert np.abs(near[:, 1]).max() < C - 0.1
assert np.min(np.hypot(ZERO[:, 0], ZERO[:, 1])) < 0.02

ALT = ("Axes z' and w. A curve with a loop on the left crosses itself at the point a in the origin. A shaded box around a "
       "has the half width delta and the half height c. The curve leaves the box through its left and right sides and does "
       "not touch the upper and the lower side. A dashed vertical line over one z' ends in two dots on these two sides.")


@figure("n15-hart-riemann", size=(WIDE, 2.6), alt=ALT)
def riemann(c):
    c.view(-1.75, 1.75, -1.5, 1.6)
    c.region([(-DELTA, -C), (DELTA, -C), (DELTA, C), (-DELTA, C)], k=0.86, edge="muted", width=0.6)
    for y in (-C, C):
        c.segment((-DELTA, y), (DELTA, y), color="ink", width=1.4)
    c.axes(-1.4, 1.4, -1.3, 1.3, xlabel="z'", ylabel="w", xticks=(), yticks=(), zero="", over=0.1)
    c.path(ZERO, color="accent", width=1.5)
    c.segment((Z0, -C), (Z0, C), color="muted", width=0.8, dash="dashed")
    c.point((Z0, C), r=2.4)
    c.point((Z0, -C), r=2.4)
    c.point((0, 0), r=2.2)
    c.label((0.11, -0.36), "a", pos="center", size="footnotesize")
    c.label((-DELTA, C), "w = c", pos="left", size="footnotesize")
    c.label((-DELTA, -C), "w = -c", pos="left", size="footnotesize")
    c.label((-DELTA, 0), r"-\delta", pos="below left", size="footnotesize")
    c.label((DELTA, 0), r"\delta", pos="below right", size="footnotesize")
    c.label((0.97, 1.37), "Z", pos="right", color="accent")
