"""N15, Chapter 4, fig:plsh-levi. Discs at a boundary point for the two signs of the Levi form.

The program checks where the discs lie for c = 1 and c = -1.
"""

import numpy as np

from mhb.figlib import WIDE, figure

X = np.linspace(0, 1, 61)
R = 0.75
r = np.linspace(0, R, 76)
assert np.all(r[1:] ** 2 > 0)                        # c = 1: Re w + |z|^2 > 0 on the disc w = 0 except at 0
HEIGHTS = (-0.36, -0.24, -0.12)
assert all(np.all(h - r ** 2 < 0) for h in HEIGHTS) and np.all(0 - r[1:] ** 2 < 0)

ALT = ("Two charts with the axes |z| and Re w. Left: the region below a curve that starts at 0 and falls is shaded. "
       "A horizontal segment from the point 0 to a dot at 0.75 lies above it. Right: the region below a curve that "
       "starts at 0 and rises is shaded. Four horizontal segments, one above the other, go from the vertical axis to "
       "dots at 0.75. The highest one starts at the point 0, and all dots lie in the shaded region.")


@figure("n15-plsh-levi", size=(WIDE, 2.3), panels=2, alt=ALT)
def levi(a, b):
    for c, s in ((a, -1), (b, 1)):
        c.view(-0.12, 1.32, -0.95, 0.98)
        curve = np.column_stack([X, s * X ** 2])
        curve = curve[np.abs(curve[:, 1]) <= 0.81]
        x1 = curve[-1, 0]
        c.region([(0, -0.8), (x1, -0.8), *map(tuple, curve[::-1])], k=0.84)
        c.path(curve, color="accent", width=1.3)
        c.path([(0, 0), (1.06, 0)], color="muted", width=0.5, arrow="->")
        c.path([(0, -0.88), (0, 0.84)], color="muted", width=0.5, arrow="->")
        c.label((1.06, 0), r"\lvert z \rvert", pos="right", size="footnotesize")
        c.label((0, 0.84), r"\operatorname{Re} w", pos="right", size="footnotesize")
        c.path([(0, 0), (R, 0)], color="ink", width=1.2)
        c.point((R, 0), r=1.8)
        c.point((0, 0), r=2.2)
    for h in HEIGHTS:
        b.path([(0, h), (R, h)], color="ink", width=0.8)
        b.point((R, h), r=1.5)
    b.arrow((0.35, -0.68), (0.35, -0.42), color="muted", width=0.7)
    a.caption, b.caption = "$c = 1$", "$c = -1$"
