"""G8, Chapter 11, fig:rsym-ellipses.

Two positive definite matrices A and B as the ellipses of the points A^{1/2} u with |u| = 1. Both have the half axes 2 and 1/2,
and their long axes make the angle 60 degrees. Top: the geodesic A^{1/2} (A^{-1/2} B A^{-1/2})^t A^{1/2} at t = 0, 1/4, 1/2, 3/4,
1. Bottom: (1 - t) A + t B at the same t.

The program checks that the determinants of the top row are 1, that the middle one has the same distance from A and
from B, and that the middle ellipse of the bottom row has the area 1.907 pi.
"""

import math

import numpy as np

from g8rsymkit import ellipse, fun, spd
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

A, B = spd(2.0, 0.5, 120), spd(2.0, 0.5, 60)
TS = [(0.0, "0"), (0.25, r"\frac{1}{4}"), (0.5, r"\frac{1}{2}"), (0.75, r"\frac{3}{4}"), (1.0, "1")]
RA, RI = fun(A, np.sqrt), fun(A, lambda w: w ** -0.5)


def geodesic(t):
    return RA @ fun(RI @ B @ RI, lambda w: w ** t) @ RA


def d(P, Q):
    r = fun(P, lambda w: w ** -0.5)
    return math.sqrt((np.log(np.linalg.eigvalsh(r @ Q @ r)) ** 2).sum())


assert all(abs(np.linalg.det(geodesic(t)) - 1) < 1e-9 for t, _ in TS)
M = geodesic(0.5)
assert abs(d(A, M) - d(M, B)) < 1e-9 and abs(d(A, B) - 2 * d(A, M)) < 1e-9
AREA = math.sqrt(np.linalg.det((A + B) / 2))
assert abs(AREA - 1.907) < 5e-4
print("area of the middle ellipse of the segment / pi:", AREA, "distance", d(A, B))
print("half axes of the middle of the geodesic", np.sqrt(np.linalg.eigvalsh(M)))
ALT = ("Two rows of five ellipses. In both rows the first ellipse leans to the left and the last one to the right. In the top row "
       "the ellipses between them are shorter and wider with the same area. In the bottom row they are larger.")


@figure("g8-rsym-ellipses", size=(FULL, 3.1), alt=ALT)
def picture(ax):
    gap, row = 3.25, 4.1
    for i, (t, name) in enumerate(TS):
        for y, P, col in ((row, geodesic(t), "series1"), (0.0, (1 - t) * A + t * B, "series2")):
            ax.path(ellipse(P, (gap * i, y)), color=col, width=1.1, closed=True, fill=tint(col, 0.85))
        ax.label((gap * i, -1.85), "t = " + name, pos="below", size="footnotesize", gap=3)
    for y in (row, 0.0):
        ax.label((0, y), "A", pos="center")
        ax.label((4 * gap, y), "B", pos="center")
