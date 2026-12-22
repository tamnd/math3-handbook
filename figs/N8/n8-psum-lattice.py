"""N8, Chapter 7, fig:psum-lattice. The hexagonal lattice L and its dual lattice, at the same scale.

L is spanned by a = (1, 0) and b = (1/2, sqrt(3)/2). The dual basis is a* = (1, -1/sqrt(3)), b* = (0, 2/sqrt(3)). The
program computes it as the inverse transpose, and checks the areas 0.8660 and 1.1547 of the cells, the length 1.1547
of the shortest vectors of the dual, and that b* is perpendicular to the rows of L, whose distance is 0.8660.
"""

import math

from mhb.figlib import FULL, figure

S3 = math.sqrt(3)
A, B = (1.0, 0.0), (0.5, S3 / 2)
det = A[0] * B[1] - A[1] * B[0]
DA, DB = (B[1] / det, -B[0] / det), (-A[1] / det, A[0] / det)


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


assert abs(dot(A, DA) - 1) + abs(dot(B, DB) - 1) + abs(dot(A, DB)) + abs(dot(B, DA)) < 1e-14
assert abs(DA[1] + 1 / S3) < 1e-14 and abs(DB[1] - 2 / S3) < 1e-14
assert round(det, 4) == 0.8660 and round(DA[0] * DB[1] - DA[1] * DB[0], 4) == 1.1547
assert round(math.hypot(*DA), 4) == round(math.hypot(*DB), 4) == round(1 / B[1], 4) == 1.1547

R = 2.35
ALT = ("Two panels with dots of a lattice in the plane, at the same scale. Left: the hexagonal lattice L with rows of "
       "dots along the horizontal direction, the two basis vectors a and b, and the cell they span, shaded. Right: "
       "the dual lattice, again hexagonal but larger and turned by 30 degrees, with its basis vectors a* pointing "
       "down to the right and b* pointing straight up, and their cell, shaded.")


def draw(c, u, v, names, col, cap):
    for m in range(-6, 7):
        for n in range(-6, 7):
            p = (m * u[0] + n * v[0], m * u[1] + n * v[1])
            if abs(p[0]) < R and abs(p[1]) < R * 0.8:
                c.point(p, r=1.3)
    s = (u[0] + v[0], u[1] + v[1])
    c.region([(0, 0), u, s, v], color=col)
    c.polyline([u, s, v], color=col, width=0.5)
    c.arrow((0, 0), u, color=col, width=1.0)
    c.arrow((0, 0), v, color=col, width=1.0)
    c.label(u, names[0], pos="below right", size="scriptsize", color=col, gap=3)
    c.label(v, names[1], pos="above left", size="scriptsize", color=col, gap=3)
    c.caption = cap


@figure("n8-psum-lattice", size=(FULL * 0.9, 2.2), panels=2, aspect="equal", alt=ALT)
def lattice(left, right):
    draw(left, A, B, ("a", "b"), "series1", "$L$")
    draw(right, DA, DB, ("a^*", "b^*"), "series2", "$L^*$")
