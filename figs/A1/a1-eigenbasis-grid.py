"""A1, Chapter 8, fig:eigenbasis-grid. The grid of eigenvector coordinates of A = [[4, 1], [2, 3]] and its image.

(a) The lattice of the points i v1/2 + j v2/2 for v1 = (1, 1), v2 = (1, -2), with one cell tinted. (b) Its image under
A: the lattice of i (5 v1/2) + j (2 v2/2), the same lines through the origin, the cell stretched by 5 along v1 and by
2 along v2. The method: the program computes the image lattice as A times the generators and asserts that they are
5 and 2 times the old ones.
"""

import numpy as np
from c8kit import A, V1, V2

from mhb.figlib import FULL, figure, style
from mhb.figlib.linalg import lattice

H1, H2 = V1 / 2, V2 / 2
G1, G2 = A @ H1, A @ H2
assert np.allclose(G1, 5 * H1) and np.allclose(G2, 2 * H2)
WINDOW = (-2.4, 4.0, -3.0, 3.6)
ALT = ("Two panels. Left: a slanted grid built on two short arrows along two lines through the origin, one cell "
       "tinted. Right: the image grid, with the cells stretched along the same two lines.")


def cell(c, a, b):
    c.region([(0, 0), tuple(a), tuple(a + b), tuple(b)], color="accent", k=0.8, edge="accent", width=style.CTRL)


@figure("a1-eigenbasis-grid", size=(FULL, 2.6), panels=2, alt=ALT)
def eigenbasis(a, b):
    for c, (p, q) in ((a, (H1, H2)), (b, (G1, G2))):
        c.view(*WINDOW)
        lattice(c, p, q, -12, 12, -12, 12)
        c.segment((WINDOW[0], 0), (WINDOW[1], 0), color="muted", width=style.AXIS)
        c.segment((0, WINDOW[2]), (0, WINDOW[3]), color="muted", width=style.AXIS)
        c.line((0, 0), V1, color="accent", width=style.CTRL)
        c.line((0, 0), V2, color="accent", width=style.CTRL)
        cell(c, p, q)
    a.arrow((0, 0), H1, color="accent", width=style.CURVE, label=r"\tfrac12\mathbf{v}_1", pos="above left")
    a.arrow((0, 0), H2, color="accent", width=style.CURVE, label=r"\tfrac12\mathbf{v}_2", pos="below left")
    for it in a.items:  # the small labels in (a) sit on the y axis and the grid
        if it["kind"] == "label":
            it["halo"] = True
    b.arrow((0, 0), G1, color="accent", width=style.CURVE, label=r"\tfrac52\mathbf{v}_1", pos="above left")
    b.arrow((0, 0), G2, color="accent", width=style.CURVE, label=r"\mathbf{v}_2", pos="left")
    a.caption = "eigenvector coordinates"
    b.caption = r"after $A$"
