"""A2, Chapter 2, fig:quo-first-isomorphism. The fibres of a linear map are the cosets of its kernel.

T(x, y) = x + y maps R^2 onto R. Its kernel is the line x + y = 0, and the fibre over c, the set of the points that
T sends to c, is the line x + y = c, a coset of the kernel. Panel (a) draws five fibres; panel (b) draws the five
values c on the line R in the same colours. The program checks that each fibre is (c, 0) + ker T: T is c at (c, 0)
and 0 on the direction (1, -1).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

CS = [-2, -1, 0, 1, 2]
COL = ["series2", "series3", "ink", "series4", "series1"]
K = np.array([1.0, -1.0])


def T(p):
    return p[0] + p[1]


assert T(K) == 0
for c in CS:
    for t in (-2.0, 0.5, 3.0):
        assert abs(T(np.array([c, 0.0]) + t * K) - c) < 1e-12
R = 2.4


def fibre(c):
    ts = np.linspace(-8, 8, 4001)
    pts = np.array([c, 0.0]) + ts[:, None] * K
    keep = (np.abs(pts[:, 0]) <= R) & (np.abs(pts[:, 1]) <= R)
    return pts[keep]


ALT = ("Left: five parallel lines of slope minus 1 in the plane, in five colours; the middle one, through the "
       "origin, is the kernel of T. Right: a number line with the points minus 2 to 2 in the same five colours. Each "
       "line on the left is sent by T to the point of its colour on the right.")


@figure("a2-quo-first-isomorphism", size=(FULL, 2.3), panels=2, ratios=(1.2, 1.0), alt=ALT)
def first_iso(a, b):
    a.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=(), yticks=())
    for c, col in zip(CS, COL):
        pts = fibre(c)
        a.path(pts, color=col, width=style.CURVE if c == 0 else style.VECTOR)
    a.label(fibre(0)[0], r"\ker T", pos="above right", color="ink", size="footnotesize")
    a.label((1.6, 0.4), "T = 2", pos="right", color="series1", size="footnotesize")
    a.caption = "the fibres of $T$ in $\\mathbb{R}^2$"
    b.number_line(-2, 2, 1, y=0.0)
    for c, col in zip(CS, COL):
        b.point((c, 0), color=col, r=2.6)
    b.label((2.6, 0), r"\mathbb{R}", pos="right")
    b.label((0, 1.2), "", pos="center")
    b.label((0, -1.2), "", pos="center")
    b.caption = "the image of $T$"
