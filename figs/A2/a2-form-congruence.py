"""A2, Chapter 10, fig:form-congruence. One quadratic form in two bases.

Q(x) = 2 x_1^2 + 2 x_1 x_2 + x_2^2 has the matrix A = [[2, 1], [1, 1]] in the standard basis. In the basis
w_1 = (1, 0), w_2 = (-1/2, 1) its matrix is P^T A P = diag(2, 1/2). Panel (a): the ellipse Q = 1 and e_1, e_2.
Panel (b): the same ellipse with w_1 and w_2, the two diameters along them, and the tangent lines at their ends, which
form a parallelogram around the ellipse. The method: the program checks P^T A P = diag(2, 1/2), that the ellipse
points cos(t) w_1/sqrt 2 + sin(t) sqrt 2 w_2 have Q = 1, and that the tangent at each end of one diameter is parallel
to the other diameter.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

A = np.array([[2.0, 1.0], [1.0, 1.0]])
w1, w2 = np.array([1.0, 0.0]), np.array([-0.5, 1.0])
P = np.column_stack([w1, w2])
assert np.allclose(P.T @ A @ P, np.diag([2.0, 0.5]))
t = np.linspace(0, 2 * np.pi, 241)
ell = np.outer(w1 / np.sqrt(2), np.cos(t)) + np.outer(np.sqrt(2) * w2, np.sin(t))
assert np.allclose(np.einsum("in,ij,jn->n", ell, A, ell), 1)
p1, p2 = w1 / np.sqrt(2), np.sqrt(2) * w2      # the ends of the two conjugate diameters
assert abs(p1 @ A @ w2) < 1e-12 and abs(p2 @ A @ w1) < 1e-12   # the gradient at p1 is normal to w2, and so on
corners = [p1 + p2, -p1 + p2, -p1 - p2, p1 - p2]
W = 1.75

ALT = ("Two panels with the same coloured tilted ellipse. Left: the arrows e1 and e2 along the axes. Right: the "
       "arrows w1 along the x-axis and w2 up and to the left, two grey diameters along them, and a dashed "
       "parallelogram that touches the ellipse at the four ends of the diameters.")


@figure("a2-form-congruence", size=(FULL, 2.3), panels=2, alt=ALT)
def congruence(a, b):
    for cv in (a, b):
        cv.view(-W, W, -W, W)
        cv.line((0, 0), (1, 0), color="light")
        cv.line((0, 0), (0, 1), color="light")
        cv.path(list(zip(*ell)), color="accent", width=style.CURVE, closed=True, fill=tint("accent", 0.88))
    a.arrow((0, 0), (1, 0), label="e_1", pos="below")
    a.arrow((0, 0), (0, 1), label="e_2", pos="left")
    a.caption = r"matrix $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$"
    b.segment(tuple(-p1), tuple(p1), color="muted", width=style.CTRL)
    b.segment(tuple(-p2), tuple(p2), color="muted", width=style.CTRL)
    b.polygon([tuple(c) for c in corners], color="ink", width=style.CTRL, dash="dashed")
    b.arrow((0, 0), tuple(w1), label="w_1", pos="below")
    b.arrow((0, 0), tuple(w2), label="w_2", pos="left")
    b.caption = r"matrix $\operatorname{diag}(2, \frac12)$"
