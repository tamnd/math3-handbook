"""A1, Chapter 8, fig:eigen-gallery. The eigenvectors of four maps of the plane.

(a) The projection P = [[4, 2], [2, 1]] / 5 onto the line L through u = (2, 1): P u = u and P (-1, 2) = 0. (b) The
reflection R = [[3, 4], [4, -3]] / 5 across L: R u = u and R (-1, 2) = -(-1, 2). (c) The shear S = [[1, 1], [0, 1]]:
the x-axis is its only line of eigenvectors. (d) The rotation Q = [[0, -1], [1, 0]]: no real eigenvector. The grey
arrows are a vector x and its image. The method: the program asserts the eigen equations and computes each image.
"""

import numpy as np
from c8kit import unit

from mhb.figlib import FULL, figure, style

P = np.array([[4, 2], [2, 1]]) / 5
R = np.array([[3, 4], [4, -3]]) / 5
S = np.array([[1.0, 1.0], [0.0, 1.0]])
Q = np.array([[0.0, -1.0], [1.0, 0.0]])
U, N = np.array([2.0, 1.0]), np.array([-1.0, 2.0])
assert np.allclose(P @ U, U) and np.allclose(P @ N, 0) and np.allclose(R @ U, U) and np.allclose(R @ N, -N)
assert np.allclose(S @ (1, 0), (1, 0)) and np.linalg.matrix_rank(S - np.eye(2)) == 1
assert np.all(np.isreal(np.linalg.eigvals(S))) and not np.any(np.isreal(np.linalg.eigvals(Q)))
X = {"P": np.array([0.3, 1.2]), "R": np.array([0.3, 1.2]), "S": np.array([0.2, 1.0]), "Q": np.array([1.1, 0.4])}
ALT = ("Four small panels: a projection onto a line, a reflection across it, a shear and a quarter turn. The arrows "
       "that keep their line are coloured; the rotation has none.")


def frame(c):
    c.view(-1.6, 1.6, -1.6, 1.6)
    c.segment((-1.6, 0), (1.6, 0), color="muted", width=style.AXIS)
    c.segment((0, -1.6), (0, 1.6), color="muted", width=style.AXIS)


def pair(c, M, x, name, pos=("left", "right"), join=True):
    c.arrow((0, 0), x, color="muted", label=r"\mathbf{x}", pos=pos[0])
    c.arrow((0, 0), M @ x, color="muted", label=name + r"\mathbf{x}", pos=pos[1])
    if join:
        c.helper(x, M @ x)


@figure("a1-eigen-gallery", size=(FULL, 1.75), panels=4, alt=ALT)
def gallery(a, b, d, e):
    for c in (a, b, d, e):
        frame(c)
    for c, M, name, mx in ((a, P, "P", "right"), (b, R, "R", "below right")):
        c.line((0, 0), U, color="accent", width=style.CTRL)
        c.label(-1.45 * unit(U), "L", pos="above left", color="accent")
        c.arrow((0, 0), 1.1 * unit(U), color="accent", width=style.CURVE)
        c.arrow((0, 0), 0.9 * unit(N), color="accent", width=style.CURVE)
        pair(c, M, X[name], name, pos=("above", mx))
        c.items[-2]["halo"] = name == "P"  # Px sits on L: clear the line behind it
    d.line((0, 0), (1, 0), color="accent", width=style.CTRL)
    d.arrow((0, 0), (1.1, 0), color="accent", width=style.CURVE)
    pair(d, S, X["S"], "S", pos=("above", "right"))
    e.circle((0, 0), 1.0, color="light", width=style.GRID)
    pair(e, Q, X["Q"], "Q", pos=("below right", "left"), join=False)
    a.caption = r"projection, $1$ and $0$"
    b.caption = r"reflection, $1$ and $-1$"
    d.caption = r"shear, $1$ only"
    e.caption = "rotation, none"
