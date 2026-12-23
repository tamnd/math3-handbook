"""P8, Chapter 9, fig:vcu-contraction. A set of nine points of the plane and its image under |u| in each coordinate.

For each of the four choices of signs the program finds the largest value of e1 t1 + e2 t2 over the set. It checks that
the mean for the image is at most the mean for the set, and the two means that the caption states.
"""

import math

from mhb.figlib import FULL, figure

T = [(-1.4, 0.3), (-1.0, -0.8), (-0.5, 1.0), (-0.3, -0.2), (0.2, 0.6), (0.4, -1.2), (0.9, 0.9), (1.2, -0.4), (1.5, 0.2)]
IMAGE = [(abs(x), abs(y)) for x, y in T]
SIGNS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def tops(pts):
    return [max(e * x + f * y for x, y in pts) for e, f in SIGNS]


MEAN, SMALL = sum(tops(T)) / 4, sum(tops(IMAGE)) / 4
assert SMALL <= MEAN
assert math.isclose(MEAN, 1.725, abs_tol=1e-9) and math.isclose(SMALL, 0.85, abs_tol=1e-9)

ALT = ("(a) Nine points around the origin with a dashed rectangle, turned by 45 degrees, that touches them. (b) Their "
       "nine images in the first quadrant, with a smaller dashed rectangle.")


def box(pts):
    a, b, c, d = tops(pts)  # x + y <= a, x - y <= b, -x + y <= c, -x - y <= d
    return [((a + b) / 2, (a - b) / 2), ((b - d) / 2, (-b - d) / 2), ((-c - d) / 2, (c - d) / 2), ((a - c) / 2, (a + c) / 2)]


@figure("p8-vcu-contraction", size=(0.9 * FULL, 2.0), panels=2, alt=ALT)
def contraction(a, b):
    for c, pts, words in ((a, T, "$T$"), (b, IMAGE, r"$\varphi(T)$")):
        c.axes(-1.9, 1.9, -1.6, 1.6, xlabel="t_1", ylabel="t_2", xticks=[], yticks=[], over=0.15, zero="")
        c.path(box(pts), color="ink", width=0.8, dash="dashed", closed=True)
        for p in pts:
            c.point(p, color="accent", r=2.0)
        c.caption = words
