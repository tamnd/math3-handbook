"""A1, Chapter 7, fig:volume-scaling. A matrix multiplies all areas by |det A|: grid cells and a disk.

A = [[2, 1], [0.5, 1.5]], det A = 2.5. (a) The unit disk on the grid of unit squares. (b) Its image, an ellipse, on
the image grid of parallelograms of area 2.5. The method: the program computes det A, the area of the image of the
unit square, and the area of the image of the circle as a polygon with 720 sides, and checks that it is 2.5 times the
area of the polygon before, and close to 2.5 pi.
"""

import math

import numpy as np
from c3kit import plane

from mhb.figlib import FULL, figure, style

A = np.array([[2, 1], [0.5, 1.5]])
assert np.isclose(np.linalg.det(A), 2.5)
CIRCLE = np.array([(math.cos(2 * math.pi * k / 720), math.sin(2 * math.pi * k / 720)) for k in range(720)])
ELLIPSE = CIRCLE @ A.T


def area(P):
    return 0.5 * abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))))


assert math.isclose(area(ELLIPSE), 2.5 * area(CIRCLE)) and abs(area(ELLIPSE) - 2.5 * math.pi) < 1e-3
WINDOW = (-3.4, 3.4, -2.4, 2.4)


ALT = ("(a) A square grid, the shaded unit disk at the origin, and a grey unit square marked 1 in its upper right "
       "quarter. (b) A slanted grid, a shaded tilted ellipse at the origin, and a grey parallelogram marked 2.5.")


@figure("a1-volume-scaling", size=(FULL, 2.3), panels=2, alt=ALT)
def scaling(a, b):
    plane(a, window=WINDOW, r=4)
    plane(b, A, window=WINDOW, r=4)
    a.region([tuple(p) for p in CIRCLE], color="accent", k=0.82, edge="accent", width=style.CURVE)
    b.region([tuple(p) for p in ELLIPSE], color="accent", k=0.82, edge="accent", width=style.CURVE)
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", k=0.75, edge="ink", width=style.CTRL)
    b.region([(0, 0), tuple(A[:, 0]), tuple(A[:, 0] + A[:, 1]), tuple(A[:, 1])], color="ink", k=0.75, edge="ink",
             width=style.CTRL)
    a.label((0.5, 0.5), "1", pos="center", size="small")
    b.label(tuple((A[:, 0] + A[:, 1]) / 2), "2.5", pos="center", size="small")
    a.caption = r"area $\pi$"
    b.caption = r"area $2.5\pi$"
