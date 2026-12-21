"""G2, Chapter 6, fig:cnq-normal-form. The conic 5x^2 + 4xy + 8y^2 - 18x - 36y + 9 = 0 and its normal form.

The quadratic part has the matrix [[5, 2], [2, 8]], with eigenvalue 4 on (2, -1) and eigenvalue 9 on (1, 2). The
centre solves A x = (9, 18), so it is (1, 2), and the polynomial is -36 there. In the coordinates s1, s2 along the
unit eigenvectors u1, u2 from the centre the equation is 4 s1^2 + 9 s2^2 = 36, or s1^2/9 + s2^2/4 = 1. The program
checks the eigenvectors, the centre and the value, and that the rotated and moved normal form traces the same points.
"""

import numpy as np
from cnqkit import trace, value

from mhb.figlib import FULL, figure, style

Q = (5, 2, 8, -9, -18, 9)
A = np.array([[5, 2], [2, 8]])
O = np.array([1.0, 2.0])
U1, U2 = np.array([2, -1]) / np.sqrt(5), np.array([1, 2]) / np.sqrt(5)
assert np.isclose(np.linalg.det(np.column_stack([U1, U2])), 1)  # a rotation
assert np.allclose(A @ U1, 4 * U1) and np.allclose(A @ U2, 9 * U2)
assert np.allclose(A @ O, [9, 18]) and value(Q, *O) == -36
for t in np.linspace(0, 2 * np.pi, 25):
    p = O + 3 * np.cos(t) * U1 + 2 * np.sin(t) * U2
    assert abs(value(Q, *p)) < 1e-9

BOX1 = (-2.6, 4.6, -1.0, 5.0)
BOX2 = (-3.4, 3.4, -2.8, 2.8)

ALT = ("Left: x and y axes and a tilted ellipse with centre (1, 2), with its two axes of symmetry drawn dashed "
       "along the eigenvectors u1 = (2, -1)/sqrt 5 and u2 = (1, 2)/sqrt 5. Right: the same ellipse in normal "
       "position, with half axes 3 along the x-axis and 2 along the y-axis.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("g2-cnq-normal-form", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def normal_form(a, b):
    halo_axes(a, -2.4, 4.4, -0.8, 4.8, xlabel="x", ylabel="y")
    for piece in trace(Q, BOX1):
        a.curve(piece)
    a.segment(O - 3.6 * U1, O + 3.6 * U1, color="muted", dash="dashed", width=style.CONSTR)
    a.segment(O - 2.3 * U2, O + 2.6 * U2, color="muted", dash="dashed", width=style.CONSTR)
    a.label(O + 3.6 * U1, "u_1", pos="right")
    a.label(O + 2.6 * U2, "u_2", pos="left")
    a.point(O, "(1,2)", pos=115, halo=True)
    a.caption = r"$5x^2+4xy+8y^2-18x-36y+9=0$"
    halo_axes(b, -3.4, 3.4, -2.6, 2.6, xlabel="x", ylabel="y")
    for piece in trace((1 / 9, 0, 1 / 4, 0, 0, -1), BOX2):
        b.curve(piece)
    b.caption = r"$x^2/9+y^2/4=1$"
