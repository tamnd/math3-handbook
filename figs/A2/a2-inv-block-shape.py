"""A2, Chapter 4, fig:inv-block-shape. The block upper triangular shape and its picture in the plane.

Panel (a) draws the matrix [[A, B], [0, D]] of T in a basis that starts with a basis of U: the first m columns hold
the images of u_1, ..., u_m, which lie in U, so their entries below the block A are 0. Panel (b) takes
T = [[2, 0.8], [0, 1.3]] on the plane, with U the line of u = (1, 0): Tu = 2u stays on U, and Tw = 0.8u + 1.3w for
w = (0, 1) leaves the line of w. The method: the program checks Tu on U, Tw off the line of w, and the parts b, d.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def cross2(p, q):
    return p[0] * q[1] - p[1] * q[0]


T = np.array([[2.0, 0.8], [0.0, 1.3]])
U, W = np.array([1.0, 0.0]), np.array([0.0, 1.0])
TU, TW = T @ U, T @ W
assert abs(TU[1]) < 1e-12                                   # Tu stays on U
assert abs(cross2(TW, W)) > 0.5                           # Tw leaves the line of w
b, d = np.linalg.solve(np.column_stack([U, W]), TW)
assert np.allclose([b, d], [0.8, 1.3])

ALT = ("Two panels. Left: a square matrix cut into four blocks, A at the top left, B at the top right, a 0 at the "
       "bottom left and D at the bottom right, with the first m columns marked. Right: a horizontal line U with "
       "u and Tu on it, a vertical vector w, and Tw, which is the sum of b u along U and d w along w.")


@figure("a2-inv-block-shape", size=(FULL, 2.1), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def block_shape(a, c):
    m, n = 1.2, 2.0
    a.polygon([(0, 0), (n, 0), (n, n), (0, n)], color="ink", width=style.CTRL)
    a.region([(0, n - m), (m, n - m), (m, n), (0, n)], color="accent", k=0.85)
    a.region([(0, 0), (m, 0), (m, n - m), (0, n - m)], color="muted", k=0.9)
    a.segment((m, 0), (m, n), color="ink", width=style.CTRL)
    a.segment((0, n - m), (n, n - m), color="ink", width=style.CTRL)
    a.label((m / 2, n - m / 2), "A", pos="center")
    a.label(((m + n) / 2, n - m / 2), "B", pos="center")
    a.label((m / 2, (n - m) / 2), "0", pos="center")
    a.label(((m + n) / 2, (n - m) / 2), "D", pos="center")
    a.brace((0, n + 0.08), (m, n + 0.08), label="m")
    a.brace((-0.08, n - m), (-0.08, n), label="m")
    a.caption = "the matrix $[T]_{\\mathcal{B}}$"
    c.view(-0.4, 2.6, -0.35, 1.6)
    c.segment((-0.4, 0), (2.6, 0), color="muted", width=style.CTRL)
    c.label((2.6, 0), "U", pos="above left", color="muted")
    c.segment((0, -0.3), (0, 1.55), color="muted", width=style.CONSTR, dash="dashed")
    c.segment(b * U, TW, color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((0, 0), TU, color="accent", width=style.CURVE, label="Tu", pos="below")
    c.arrow((0, 0), U, label="u", pos="below")
    c.arrow((0, 0), W, label="w", pos="left")
    c.arrow((0, 0), TW, color="accent", label="Tw = bu + dw", pos="right")
    c.caption = "$U$ invariant in the plane"
