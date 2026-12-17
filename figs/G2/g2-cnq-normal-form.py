"""G2, Chapter 6, fig:cnq-normal-form. The conic 5x^2 - 4xy + 8y^2 - 6x - 12y - 27 = 0 and its normal form.

The quadratic part has the matrix [[5, -2], [-2, 8]], with eigenvalue 4 on (2, 1) and eigenvalue 9 on (-1, 2). The
centre solves A x = (3, 6), so it is (1, 1), and the polynomial is -36 there. In the coordinates u, v along the unit
eigenvectors from the centre the equation is 4u^2 + 9v^2 = 36, or u^2/9 + v^2/4 = 1. The program checks the
eigenvectors, the centre and the value, and that the rotated and moved normal form traces the same points.
"""

import numpy as np
from cnqkit import trace, value

from mhb.figlib import FULL, figure, style

Q = (5, -2, 8, -3, -6, -27)
A = np.array([[5, -2], [-2, 8]])
O = np.array([1.0, 1.0])
U1, U2 = np.array([2, 1]) / np.sqrt(5), np.array([-1, 2]) / np.sqrt(5)
assert np.isclose(np.linalg.det(np.column_stack([U1, U2])), 1)  # a rotation
assert np.allclose(A @ U1, 4 * U1) and np.allclose(A @ U2, 9 * U2)
assert np.allclose(A @ O, [3, 6]) and value(Q, *O) == -36
for t in np.linspace(0, 2 * np.pi, 25):
    p = O + 3 * np.cos(t) * U1 + 2 * np.sin(t) * U2
    assert abs(value(Q, *p)) < 1e-9

BOX1 = (-2.4, 4.4, -1.8, 3.8)
BOX2 = (-3.4, 3.4, -2.8, 2.8)

ALT = ("Left: x and y axes and a tilted ellipse with centre (1, 1), with its two axes of symmetry drawn dashed "
       "along the directions (2, 1) and (-1, 2). Right: u and v axes and the same ellipse in normal position, "
       "with half axes 3 along u and 2 along v.")


@figure("g2-cnq-normal-form", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def normal_form(a, b):
    a.axes(-2.2, 4.2, -1.6, 3.6, xlabel="x", ylabel="y")
    for piece in trace(Q, BOX1):
        a.curve(piece)
    a.segment(O - 3.6 * U1, O + 3.6 * U1, color="muted", dash="dashed", width=style.CONSTR)
    a.segment(O - 2.6 * U2, O + 2.3 * U2, color="muted", dash="dashed", width=style.CONSTR)
    a.label(O + 3.6 * U1, "u", pos="right")
    a.label(O + 2.3 * U2, "v", pos="left")
    a.point(O, "(1,1)", pos="below right")
    a.caption = r"$5x^2-4xy+8y^2-6x-12y=27$"
    b.axes(-3.4, 3.4, -2.6, 2.6, xlabel="u", ylabel="v")
    for piece in trace((1 / 9, 0, 1 / 4, 0, 0, -1), BOX2):
        b.curve(piece)
    b.caption = r"$u^2/9+v^2/4=1$"
