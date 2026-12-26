"""A2, Chapter 4, fig:inv-opening. The plane z = 0, invariant under A, and two vectors off it.

A = [[1, -1, 1], [1, 1, 0], [0, 0, 2]]. The plane z = 0 goes into itself: u = (1, 0.3, 0) and Au = (0.7, 1.3, 0)
lie in it. The vector e3 = (0, 0, 1) goes to Ae3 = (1, 0, 2), which is off the line of e3. The vector
f = (1, 1, 2) is an eigenvector with eigenvalue 2, so its line goes into itself. The method: the program computes
the images with numpy and checks each claim.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

A = np.array([[1.0, -1.0, 1.0], [1.0, 1.0, 0.0], [0.0, 0.0, 2.0]])
U = np.array([1.0, 0.3, 0.0])
E3 = np.array([0.0, 0.0, 1.0])
F = np.array([1.0, 1.0, 2.0])
AU, AE3 = A @ U, A @ E3
assert abs(AU[2]) < 1e-12                                   # Au stays in the plane z = 0
assert np.linalg.norm(np.cross(AE3, E3)) > 0.5              # Ae3 leaves the line of e3
assert np.allclose(A @ F, 2 * F)                            # f is an eigenvector
assert np.allclose(np.poly(A), [1, -4, 6, -4])              # (x^2 - 2x + 2)(x - 2)
O = np.zeros(3)
VIEW = (-55, 22)

ALT = ("A light horizontal plane through the origin. An arrow u in the plane and its image Au, also in the plane. A "
       "vertical arrow e3 and its image Ae3, which leans away from the vertical line. An arrow for the eigenvector f "
       "= (1, 1, 2), and a dashed line that goes on from its tip, labelled the line of f.")


@figure("a2-inv-opening", size=(WIDE, 2.6), view=VIEW, alt=ALT)
def opening(c):
    s = 1.6
    c.polygon3([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], k=0.88, edge="muted")
    c.segment3(O, 1.15 * F, color="muted", width=style.CONSTR, dash="dashed")
    c.segment3(E3, AE3, color="muted", width=style.CONSTR, dash="dotted")
    c.arrow3(O, U, label="u", pos="below")
    c.arrow3(O, AU, color="accent", label="Au", pos="above left")
    c.arrow3(O, E3, label="e_3", pos="left")
    c.arrow3(O, AE3, color="accent", label="Ae_3", pos="left")
    c.arrow3(O, 0.5 * F, label="f", pos="right")
    c.label(1.15 * F, "\\text{the line of } f", pos="right", color="muted")
    c.label((s, -s, 0), "z = 0", pos="below right", color="muted")
