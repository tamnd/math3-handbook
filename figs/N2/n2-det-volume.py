"""N2, Chapter 11, fig:cov-det-volume.

The matrix A = [[2, 1], [0.5, 1.5]] with det A = 2.5. (a) The unit square with a grid of squares of side 1/4, one
small square marked. (b) The images: the parallelogram on the columns (2, 0.5) and (1, 1.5), cut into 16 small
parallelograms, each with area 2.5/16.

The method: the program maps the corners with A, computes the areas of the big and of each small parallelogram by
the shoelace formula, and checks them against |det A| times the areas of the squares.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[2.0, 1.0], [0.5, 1.5]])
DET = np.linalg.det(A)
G = np.linspace(0, 1, 5)
MARK = (0.5, 0.25)


def shoelace(pts):
    p = np.asarray(pts, float)
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))


def square(x, y, s):
    return [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]


def img(pts):
    return [tuple(A @ np.array(p)) for p in pts]


assert abs(DET - 2.5) < 1e-12
assert abs(shoelace(img(square(0, 0, 1))) - 2.5) < 1e-12
for x in G[:-1]:
    for y in G[:-1]:
        assert abs(shoelace(img(square(x, y, 0.25))) - 2.5 / 16) < 1e-12
ALT = ("Two panels at the same scale. Left: the unit square, shaded, divided by a grid into 16 small squares of side "
       "one quarter, one of them darker. Right: its image under the matrix, a parallelogram with corners at the "
       "origin, (2, 0.5), (3, 2) and (1, 1.5), divided into 16 equal small parallelograms, with the image of the "
       "dark square darker. The columns of the matrix are drawn as arrows along two sides.")


@figure("n2-det-volume", size=(FULL, 2.3), panels=2, alt=ALT)
def det_volume(a, b):
    a.axes(0, 3.2, 0, 2.1, xticks=(1, 2, 3), yticks=(1, 2))
    a.region(square(0, 0, 1), k=0.8)
    a.region(square(*MARK, 0.25), k=0.4)
    for t in G:
        a.segment((t, 0), (t, 1), color="accent", width=0.5)
        a.segment((0, t), (1, t), color="accent", width=0.5)
    a.arrow((0, 0), (1, 0), color="ink", width=0.9)
    a.arrow((0, 0), (0, 1), color="ink", width=0.9)
    a.label((1.0, 0.12), r"\mathbf{e}_1", pos="right")
    a.label((0.12, 1.0), r"\mathbf{e}_2", pos="above right")
    a.caption = "the unit square"
    b.axes(0, 3.2, 0, 2.1, xticks=(1, 2, 3), yticks=(1, 2))
    b.region(img(square(0, 0, 1)), k=0.8)
    b.region(img(square(*MARK, 0.25)), k=0.4)
    for t in G:
        b.segment(tuple(A @ (t, 0)), tuple(A @ (t, 1)), color="accent", width=0.5)
        b.segment(tuple(A @ (0, t)), tuple(A @ (1, t)), color="accent", width=0.5)
    b.arrow((0, 0), tuple(A[:, 0]), color="ink", width=0.9, label=r"A\mathbf{e}_1", pos="below right")
    b.arrow((0, 0), tuple(A[:, 1]), color="ink", width=0.9, label=r"A\mathbf{e}_2", pos="left")
    b.label((2.5, 0.85), r"\text{area } 2.5", pos="right", size="small")
    b.caption = "its image under $A$"
