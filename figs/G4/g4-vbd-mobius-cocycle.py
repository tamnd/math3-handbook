"""G4, Chapter 6, fig:vbd-mobius-cocycle.

Two panels. (a) The strip U_1 x R over the angles (0, 2 pi) (above) and the strip U_2 x R over the angles (-pi, pi)
(below), cut off at the heights +-1. The upper half A of the circle is the angles (0, pi) in both strips (teal); the
lower half B is (pi, 2 pi) in U_1 and (-pi, 0) in U_2 (purple). The height 0.6 of U_1 (blue) is glued to the height 0.6
of U_2 over A and to the height -0.6 of U_2 over B, by the cocycle g_12 = 1 on A and -1 on B. Grey lines join a few
glued points. (b) The band that results: the point of angle t and height s of U_1 goes to
x(t, s) = ((2 + s cos(t/2)) cos t, (2 + s cos(t/2)) sin t, s sin(t/2)), with A and B coloured as in (a) and the blue
height of (a) drawn on it.

The program checks that this map respects the gluing: x(t, s) is the image of the point (t, s) of U_2 for t in (0, pi)
and of the point (t - 2 pi, -s) of U_2 for t in (pi, 2 pi), when U_2 is mapped by the same formula.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def mob(t, s):
    r = 2 + s * math.cos(t / 2)
    return np.array([r * math.cos(t), r * math.sin(t), s * math.sin(t / 2)])


for t in np.linspace(0.1, math.pi - 0.1, 7):
    for s in (-0.8, 0.2, 0.6):
        assert np.allclose(mob(t, s), mob(t, 1 * s))
for t in np.linspace(math.pi + 0.1, 2 * math.pi - 0.1, 7):
    for s in (-0.8, 0.2, 0.6):
        assert np.allclose(mob(t, s), mob(t - 2 * math.pi, -1 * s))
PI = math.pi
Y1, Y2 = 1.6, -1.6
M = grid(mob, 0, 2 * PI, -1, 1, 72, 6)


def col(i, j):
    return "series3" if i < 36 else "series4"


ALT = ("Two panels. On the left, two horizontal rectangles, one above the other and shifted sideways. Each has a "
       "teal part and a purple part. A blue line runs across the upper rectangle; in the lower one it continues "
       "at the same height over the teal part and at the opposite height over the purple part. Grey lines join "
       "matching points. On the right, a twisted band with a teal half and a purple half and a blue curve on it.")


def strip(c, x0, x1, y, split):
    c.region([(x0, y - 1), (split, y - 1), (split, y + 1), (x0, y + 1)],
             color="series3" if x0 >= 0 else "series4", k=0.7)
    c.region([(split, y - 1), (x1, y - 1), (x1, y + 1), (split, y + 1)],
             color="series4" if x0 >= 0 else "series3", k=0.7)
    c.path([(x0, y - 1), (x1, y - 1), (x1, y + 1), (x0, y + 1)], color="ink", width=0.5, closed=True)
    c.path([(x0, y), (x1, y)], color="muted", width=0.4)


@figure("g4-vbd-mobius-cocycle", size=(FULL, 2.4), panels=2, view=(-60, 30), ratios=(1.3, 1), share=False, alt=ALT)
def cocycle(a, b):
    a.view(-PI - 0.3, 2 * PI + 0.3, Y2 - 1.5, Y1 + 1.3)
    strip(a, 0, 2 * PI, Y1, PI)
    strip(a, -PI, PI, Y2, 0)
    a.path([(0, Y1 + 0.6), (2 * PI, Y1 + 0.6)], color="series1", width=1.0)
    a.path([(0, Y2 + 0.6), (PI, Y2 + 0.6)], color="series1", width=1.0)
    a.path([(-PI, Y2 - 0.6), (0, Y2 - 0.6)], color="series1", width=1.0)
    for t in (PI / 3, 2 * PI / 3):
        a.path([(t, Y1 + 0.6), (t, Y2 + 0.6)], color="muted", width=0.4, dash="dashed")
    for t in (4 * PI / 3, 5 * PI / 3):
        a.path([(t, Y1 + 0.6), (t - 2 * PI, Y2 - 0.6)], color="muted", width=0.4, dash="dashed")
    a.label((2 * PI, Y1), "U_1 \\times \\mathbb{R}", pos="right", size="footnotesize")
    a.label((-PI, Y2), "U_2 \\times \\mathbb{R}", pos="left", size="footnotesize")
    a.label((PI / 2, Y1 - 1), "A", pos="below", size="footnotesize")
    a.label((3 * PI / 2, Y1 - 1), "B", pos="below", size="footnotesize")
    a.label((PI / 2, Y2 - 1), "A", pos="below", size="footnotesize")
    a.label((-PI / 2, Y2 - 1), "B", pos="below", size="footnotesize")
    s = Scene(b)
    s.surface(M, edge="muted", width=0.05, k=(0.35, 0.85), colors=col)
    s.curve([mob(t, 0.6) for t in np.linspace(0.01, 2 * PI - 0.01, 241)], color="series1", width=1.0, bias=0.2)
    s.curve([mob(t, 0) for t in np.linspace(0, 2 * PI, 241)], color="ink", width=0.6, bias=0.15)
    s.draw()
