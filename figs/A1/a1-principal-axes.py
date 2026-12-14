"""A1, Chapter 12, fig:principal-axes. The ellipse 5x^2 + 4xy + 2y^2 = 6 and its principal axes.

S = [[5, 2], [2, 2]] has the eigenvalues 6 and 1 with q1 = (2, 1)/sqrt 5 and q2 = (-1, 2)/sqrt 5. In the coordinates
u = q1 . x, v = q2 . x the equation is 6u^2 + v^2 = 6: semi-axes 1 along q1 and sqrt 6 along q2. (a) The ellipse in
the x, y plane with the u and v axes. (b) The same ellipse in the u, v plane. The method: the program computes the
eigen pairs (eig_sym), the ellipse as level_curve(S, 6), and checks 6u^2 + v^2 = 6 at its points.
"""

import math

import numpy as np
from c12kit import axes2, eig_sym, level_curve

from mhb.figlib import FULL, figure

S = np.array([[5, 2], [2, 2]])
LAM, Q = eig_sym(S)
assert np.allclose(LAM, (6, 1))
assert np.allclose(Q[:, 0], np.array([2, 1]) / math.sqrt(5)) and np.allclose(Q[:, 1], np.array([-1, 2]) / math.sqrt(5))
(PTS,) = level_curve(S, 6)
UV = PTS @ Q
assert np.allclose(6 * UV[:, 0] ** 2 + UV[:, 1] ** 2, 6)
R = 3.0
ALT = ("Left, a tilted ellipse in the x, y plane with its two axes drawn as the u and v axes. Right, the same ellipse "
       "in the u, v plane, where its axes lie along the coordinate axes.")


@figure("a1-principal-axes", size=(FULL, 2.6), panels=2, alt=ALT)
def principal_axes(a, b):
    q1, q2 = Q[:, 0], Q[:, 1]
    a.view(-R, R, -R, R)
    axes2(a, R)
    a.label((R, 0), "x", pos="below left")
    a.label((0, R), "y", pos="below left")
    a.line(-3.2 * q1, 3.2 * q1, color="ink", dash="dashed")
    a.line(-3.2 * q2, 3.2 * q2, color="ink", dash="dashed")
    a.label(2.8 * q1, "u", pos="below right")
    a.label(2.9 * q2, "v", pos="right")
    a.curve(PTS)
    a.arrow((0, 0), q1, color="accent", label=r"\mathbf{q}_1", pos="below right")
    a.arrow((0, 0), q2, color="accent", label=r"\mathbf{q}_2", pos="left")
    b.view(-R, R, -R, R)
    axes2(b, R, color="ink")
    b.label((R, 0), "u", pos="below left")
    b.label((0, R), "v", pos="below left")
    b.curve(UV)
    b.point((1, 0), "1", pos="below right")
    b.point((0, math.sqrt(6)), r"\sqrt 6", pos="above right")
    a.caption = "$5x^2 + 4xy + 2y^2 = 6$"
    b.caption = "$6u^2 + v^2 = 6$"
