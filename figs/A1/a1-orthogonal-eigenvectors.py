"""A1, Chapter 12, fig:orthogonal-eigenvectors. The eigenvectors of a symmetric matrix meet at a right angle; those
of a matrix that is not symmetric need not.

(a) S = [[2, 1], [1, 2]]: the eigenvalues 3 and 1, the eigenvector lines along (1, 1) and (-1, 1), at 90 degrees.
(b) A = [[2, 1], [0, 1]]: the eigenvalues 2 and 1, the eigenvector lines along (1, 0) and (-1, 1), at 135 degrees
(45 degrees between the lines). The method: the program finds the eigenvectors with numpy, checks A v = l v, and
measures the angle between them.
"""

import math

import numpy as np
from c12kit import axes2, eig_sym

from mhb.figlib import FULL, figure

S = np.array([[2, 1], [1, 2]])
LS, QS = eig_sym(S)
assert np.allclose(LS, (3, 1)) and abs(QS[:, 0] @ QS[:, 1]) < 1e-12

A = np.array([[2, 1], [0, 1]])
VA = {2: np.array([1.0, 0.0]), 1: np.array([-1.0, 1.0]) / math.sqrt(2)}
for lam, v in VA.items():
    assert np.allclose(A @ v, lam * v)
COS = VA[2] @ VA[1]
assert abs(math.degrees(math.acos(COS)) - 135) < 1e-9
R = 1.7
ALT = ("Left, the two eigenvector lines of a symmetric matrix cross at a right angle. Right, the eigenvector lines "
       "of a matrix that is not symmetric cross at 45 degrees.")


@figure("a1-orthogonal-eigenvectors", size=(FULL, 2.3), panels=2, alt=ALT)
def orthogonal(a, b):
    for c in (a, b):
        c.view(-R, R, -R, R)
        axes2(c, R)
    q1, q2 = QS[:, 0], QS[:, 1]
    for q in (q1, q2):
        a.line(-2 * q, 2 * q, color="accent", dash="dashed")
    a.arrow((0, 0), q1, color="accent", label=r"\lambda = 3", pos="above left")
    a.arrow((0, 0), q2, color="accent", label=r"\lambda = 1", pos="below left")
    a.right_angle((0, 0), q1, q2)
    v1, v2 = VA[2], VA[1]
    for v in (v1, v2):
        b.line(-2 * v, 2 * v, color="accent", dash="dashed")
    b.arrow((0, 0), v1, color="accent", label=r"\lambda = 2", pos="below")
    b.arrow((0, 0), v2, color="accent", label=r"\lambda = 1", pos="below left")
    b.angle((0, 0), -v2, v1, label=r"45^\circ", r=16)
    a.caption = r"$S = \left[\begin{smallmatrix} 2 & 1 \\ 1 & 2 \end{smallmatrix}\right]$, symmetric"
    b.caption = r"$A = \left[\begin{smallmatrix} 2 & 1 \\ 0 & 1 \end{smallmatrix}\right]$, not symmetric"
