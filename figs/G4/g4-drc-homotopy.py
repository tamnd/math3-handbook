"""G4, Chapter 10, fig:drc-homotopy.

Two panels. (a) The homotopy H(s, t) = ((1 - t) + t r(s)) (cos s, sin s) in the punctured plane, with
r(s) = 1.8 + 0.5 cos 3s, from the unit circle (t = 0) to a loop that goes once around the origin (t = 1), at
t = 0, 1/4, 1/2, 3/4, 1. (b) The cylinder S^1 x [0, 1], on which H is defined, with its two boundary circles.

The program checks that |H| >= 1 on a grid of (s, t), so that H misses the origin, and that the winding number of
each drawn loop, the sum of the increments of the angle over 2000 steps divided by 2 pi, is 1.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure

TWO_PI = 2 * math.pi
SS = np.linspace(0, TWO_PI, 2001)
TT = (0, 0.25, 0.5, 0.75, 1)


def r(s):
    return 1.8 + 0.5 * math.cos(3 * s)


def H(s, t):
    rho = (1 - t) + t * r(s)
    return (rho * math.cos(s), rho * math.sin(s))


assert min(math.hypot(*H(s, t)) for s in SS[::10] for t in np.linspace(0, 1, 21)) >= 1 - 1e-12
for t in TT:
    pts = [H(s, t) for s in SS]
    ang = [math.atan2(y, x) for x, y in pts]
    inc = sum((b - a + math.pi) % TWO_PI - math.pi for a, b in zip(ang[:-1], ang[1:]))
    assert abs(inc / TWO_PI - 1) < 1e-9


def cyl(u, v):
    return np.array([math.cos(u), math.sin(u), 1.6 * v])


CYL = grid(cyl, 0, TWO_PI, 0, 1, 36, 4)
ALT = ("Two panels. On the left, five closed curves around a hollow dot at the origin: the unit circle, a "
       "three-lobed loop, and three curves between them. On the right, an upright cylinder with its bottom "
       "circle and top circle drawn in two colours.")
COLS = ("series1", "muted", "muted", "muted", "series2")


@figure("g4-drc-homotopy", size=(FULL, 2.3), panels=2, ratios=(1.3, 1), view=(-60, 22), share=False, alt=ALT)
def homotopy(a, b):
    a.view(-2.5, 2.5, -2.4, 2.4)
    for t, col in zip(TT, COLS):
        a.path([H(s, t) for s in SS[::8]], color=col, width=1.0 if col != "muted" else 0.5, closed=True)
    a.point((0, 0), hollow=True)
    a.label(H(0.4, 0), r"t = 0", pos="below left", color="series1", size="footnotesize")
    a.label(H(0.0, 1), r"t = 1", pos="right", color="series2", size="footnotesize")
    s = Scene(b)
    s.surface(CYL, color="muted", edge="muted", width=0.05, k=(0.6, 0.9), opacity=0.7)
    s.curve([cyl(u, 0) for u in SS[::25]], color="series1", width=1.1, bias=0.2)
    s.curve([cyl(u, 1) for u in SS[::25]], color="series2", width=1.1, bias=0.2)
    s.draw()
    b.label(cyl(-0.9, 0), r"S^1 \times \{0\}", pos="below", color="series1", size="footnotesize")
    b.label(cyl(2.1, 1), r"S^1 \times \{1\}", pos="above", color="series2", size="footnotesize")
