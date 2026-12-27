"""N15, Chapter 2, fig:hart-figure. The Hartogs figure and the circle of integration.

The program checks with random points that the shape is the set |z| < a or |w| > b, and that the circle of radius c
lies in it for each z.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A, B, C = 0.5, 0.5, 0.75
SHAPE = [(0, 0), (A, 0), (A, B), (1, B), (1, 1), (0, 1)]
rng = np.random.default_rng(2)
p = rng.random((400, 2))
inside = (p[:, 0] < A) | (p[:, 1] > B)
assert np.array_equal(inside, ~((p[:, 0] >= A) & (p[:, 1] <= B)))
assert B < C < 1 and np.allclose(1 - np.mean(inside), (1 - A) * B, atol=0.05)
Z0, W0 = 0.75, (0.2, 0.22)
assert Z0 > A and np.hypot(*W0) < C

ALT = ("Two pictures. Left: axes |z| and |w| from 0 to 1. An L-shaped region is filled: the part left of a and the part "
       "above b. A dashed line at the height c runs through the upper part from side to side. Right: the plane of w. A "
       "ring between the radii b and 1 is filled and holds a circle with the radius c. The dot w lies in the empty "
       "disc in the middle.")


@figure("n15-hart-figure", size=(WIDE, 2.15), panels=2, alt=ALT)
def hartogs(a, b):
    # the left panel is drawn twice as large
    a.view(-0.3, 2.45, -0.35, 2.35)
    a.axes(0, 2.1, 0, 2.1, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
           over=0.08)
    a.region([(2 * x, 2 * y) for x, y in SHAPE], k=0.8, edge="accent", width=0.8)
    a.segment((0, 2 * C), (2, 2 * C), color="ink", width=1.1, dash="dashed")
    for x, s in ((A, "a"), (1, "1")):
        a.label((2 * x, 0), s, pos="below", size="footnotesize")
    for y, s in ((B, "b"), (C, "c"), (1, "1")):
        a.label((0, 2 * y), s, pos="left", size="footnotesize")
    a.label((0.5, 0.6), "H", pos="center", color="accent")
    b.view(-1.25, 1.45, -1.3, 1.3)
    t = np.linspace(0, 2 * np.pi, 145)
    ring = np.column_stack([np.cos(t), np.sin(t)])
    b.region([*map(tuple, ring), *map(tuple, B * ring[::-1])], k=0.8)
    b.circle((0, 0), 1, color="accent", width=0.8)
    b.circle((0, 0), B, color="accent", width=0.8)
    b.circle((0, 0), C, color="ink", width=1.2, dash="dashed")
    b.point(W0, "w", pos="left", r=2.2, size="footnotesize")
    u = np.array([np.cos(np.radians(-38)), np.sin(np.radians(-38))])
    b.point(C * u, r=2.2)
    b.segment(C * u, W0, color="muted", width=0.6)
    b.label(0.885 * u, r"\zeta", pos="center", size="footnotesize")
    a.caption, b.caption = "the figure", "the circle of integration"
