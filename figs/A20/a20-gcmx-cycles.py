"""A20, Chapter 1, fig:gcmx-cycles. Two triangles with the entries a_ij written next to the vertex i on each edge. The
program computes the two products around each cycle and, for the second triangle, the numbers d_i of the cycle test.
Checked: the first triangle has the products -2 and -1, so it is not symmetrizable; the second has -4 and -4, and
d = (4, 2, 1) satisfies a_ij d_j = a_ji d_i."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from math import cos, radians, sin  # noqa: E402

A1 = [[2, -2, -1], [-1, 2, -1], [-1, -1, 2]]
A2 = [[2, -2, -4], [-1, 2, -2], [-1, -1, 2]]


def products(a):
    return a[0][1] * a[1][2] * a[2][0], a[1][0] * a[2][1] * a[0][2]


def symmetrize(a):
    """d along the path 1, 2, 3 with d_1 = 1, or None if the third edge fails."""
    d = [1.0, 0.0, 0.0]
    d[1] = d[0] * a[1][0] / a[0][1]
    d[2] = d[1] * a[2][1] / a[1][2]
    return d if abs(a[2][0] * d[0] - a[0][2] * d[2]) < 1e-12 else None


assert products(A1) == (-2, -1) and symmetrize(A1) is None
assert products(A2) == (-4, -4)
D2 = symmetrize(A2)
assert D2 is not None and [4 * x for x in D2] == [4, 2, 1]
D2 = [4, 2, 1]
for i in range(3):
    for j in range(3):
        assert A2[i][j] * D2[j] == A2[j][i] * D2[i]

ALT = ("Two triangles with the vertices 1, 2 and 3. On each edge two numbers are written, one near each end. In the "
       "first triangle the entries are -2 and -1 on the edge 1 2, and -1 on all other ends; below it the products -2 "
       "and -1 are written. In the second triangle the entries next to the vertex 1 are -2 and -4, the entry next to 2 "
       "on the edge 2 3 is -2, and the other ends carry -1. The products are -4 and -4, and the vertices carry the "
       "numbers d = 4, 2 and 1.")

R = 1.0
POS = [(R * cos(radians(90 + 120 * k)), R * sin(radians(90 + 120 * k))) for k in range(3)]


def entry_place(i, j, t=0.3, off=0.17):
    """A point on the edge from i to j, at the fraction t from i, moved off the edge to the outside."""
    (x0, y0), (x1, y1) = POS[i], POS[j]
    mx, my = x0 + t * (x1 - x0), y0 + t * (y1 - y0)
    nx, ny = (y1 - y0), -(x1 - x0)
    n = (nx * nx + ny * ny) ** 0.5
    sx, sy = (x0 + x1) / 2, (y0 + y1) / 2
    if nx * sx + ny * sy < 0:
        nx, ny = -nx, -ny
    return (mx + off * nx / n, my + off * ny / n)


@figure("a20-gcmx-cycles", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def draw(*cs):
    for c, a, d, name in zip(cs, (A1, A2), (None, D2), "ab"):
        c.view(-1.7, 1.7, -1.75, 1.35)
        for i in range(3):
            for j in range(i + 1, 3):
                c.segment(POS[i], POS[j], color="ink", width=0.9)
        for i in range(3):
            for j in range(3):
                if i != j:
                    c.label(entry_place(i, j), str(a[i][j]), pos="center", size="footnotesize")
        for k in range(3):
            c.point(POS[k], r=2.6, color="ink")
            lab = str(k + 1) if d is None else rf"{k + 1}\ (d = {d[k]})"
            c.label(POS[k], lab, pos="above" if k == 0 else ("left" if k == 1 else "right"), size="footnotesize")
        p, q = products(a)
        c.label((0, -1.05), rf"a_{{12}}a_{{23}}a_{{31}} = {p}, \quad a_{{21}}a_{{32}}a_{{13}} = {q}",
                pos="below", size="footnotesize")
