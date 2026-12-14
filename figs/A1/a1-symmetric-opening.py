"""A1, Chapter 12, fig:symmetric-opening. A symmetric matrix maps the unit circle to an ellipse whose axes are its
eigenvectors.

S = [[3, 1], [1, 3]] has the eigenvalues 4 and 2 with the unit eigenvectors q1 = (1, 1)/sqrt 2 and q2 = (-1, 1)/sqrt 2.
(a) The unit circle with q1, q2 and x = e1. (b) Its image: the ellipse with semi-axes 4 q1 and 2 q2, and S x = (3, 1),
which is not along x. The method: the program finds the eigen pairs with eig_sym (which checks S Q = Q diag(l)) and
maps 200 points of the circle by S. Panel (a) is drawn at a larger scale than (b); (b) shows the unit
circle in grey at its true size.
"""

import numpy as np
from c12kit import axes2, circle_pts, eig_sym, image

from mhb.figlib import FULL, figure, style

S = np.array([[3, 1], [1, 3]])
LAM, Q = eig_sym(S)
assert np.allclose(LAM, (4, 2)) and np.allclose(Q[:, 0], np.array([1, 1]) / np.sqrt(2))
q1, q2 = Q[:, 0], Q[:, 1]
X = np.array([1.0, 0.0])
assert np.allclose(S @ X, (3, 1))
R = 4.6


ALT = "The unit circle and its image under S, an ellipse with its long axis along (1, 1) and its short axis along (-1, 1)."


@figure("a1-symmetric-opening", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def opening(a, b):
    a.view(-1.6, 1.6, -1.6, 1.6)
    axes2(a, 1.6)
    b.view(-R, R, -R, R)
    axes2(b, R)
    a.curve(circle_pts())
    a.arrow((0, 0), q1, color="accent", label=r"\mathbf{q}_1", pos="above right")
    a.arrow((0, 0), q2, color="accent", label=r"\mathbf{q}_2", pos="above left")
    a.arrow((0, 0), X, color="ink", label=r"\mathbf{x}", pos="below right")
    b.curve(circle_pts(), color="muted", width=style.CTRL)
    b.curve(image(S, circle_pts()))
    b.helper((0, 0), -4 * q1)
    b.helper((0, 0), -2 * q2)
    b.arrow((0, 0), 4 * q1, color="accent", label=r"S\mathbf{q}_1 = 4\mathbf{q}_1", pos="right")
    b.arrow((0, 0), 2 * q2, color="accent", label=r"S\mathbf{q}_2 = 2\mathbf{q}_2", pos="above left")
    b.arrow((0, 0), S @ X, color="ink", label=r"S\mathbf{x}", pos="below right")
    b.arrow((0, 0), X, color="muted", width=style.CTRL)
    a.caption = "the unit circle, enlarged"
    b.caption = "its image under $S$"
