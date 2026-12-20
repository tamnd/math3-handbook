"""P2, Chapter 10, fig:ols-geometry (03-ols-estimator.md). Least squares as the projection onto the column space.

The design has the columns 1 = (1, 1, 1) and x = (1, 2, 3), and the response is y = (1, 3, 2). The least squares
coefficients are (1, 0.5), so y-hat = Hy = (1.5, 2, 2.5) and e = y - y-hat = (-0.5, 1, -0.5). The program checks that
e is orthogonal to both columns and that |y|^2 = |y-hat|^2 + |e|^2. The plane spanned by the columns is laid flat by
an orthogonal map (F below), so the picture keeps lengths and right angles.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

ONE, XC = np.array([1.0, 1, 1]), np.array([1.0, 2, 3])
Y = np.array([1.0, 3, 2])
A = np.column_stack([ONE, XC])
B = np.linalg.solve(A.T @ A, A.T @ Y)
YH = A @ B
E = Y - YH
assert np.allclose(B, [1, 0.5]) and np.allclose(YH, [1.5, 2, 2.5]) and np.allclose(E, [-0.5, 1, -0.5])
assert abs(E @ ONE) < 1e-12 and abs(E @ XC) < 1e-12
assert abs(Y @ Y - YH @ YH - E @ E) < 1e-12


def unit(v):
    return v / np.linalg.norm(v)


F1 = unit(ONE)
F2 = unit(XC - (XC @ F1) * F1)
F3 = -np.cross(F1, F2)  # so that e points up in the picture

M = np.array([F1, F2, F3])


def F(v):
    return M @ np.asarray(v, float)


C = YH * 0.55
H1, H2 = 2.7, 1.5
PATCH = [C - H1 * F1 - H2 * F2, C + H1 * F1 - H2 * F2, C + H1 * F1 + H2 * F2, C - H1 * F1 + H2 * F2]
ALT = ("A tilted plane through the origin, labelled the column space of X, with two arrows in it for the columns. An "
       "arrow y leaves the plane. Its foot in the plane is the arrow y-hat, and the segment e from y-hat up to y meets "
       "the plane at a right angle.")


@figure("p2-ols-geometry", size=(FULL, 2.5), view=(-62, 30), alt=ALT)
def geometry(c):
    c.polygon3([F(q) for q in PATCH], k=0.88, edge="muted")
    c.label(F(PATCH[2]), r"\operatorname{col} X", pos="left", color="muted", size="footnotesize", gap=10)
    O = np.zeros(3)
    c.arrow3(F(O), F(ONE), color="muted", label=r"\mathbf{1}", pos="below")
    c.arrow3(F(O), F(XC), color="muted", label=r"\mathbf{x}", pos="below right")
    c.arrow3(F(O), F(YH), color="accent", label=r"\hat{\mathbf{y}} = H\mathbf{y}", pos="below")
    c.arrow3(F(O), F(Y), color="ink", label=r"\mathbf{y}", pos="above left")
    c.segment3(F(YH), F(Y), color="ink", width=style.VECTOR, dash="dashed")
    c.label(F(YH + 0.75 * (Y - YH)), r"\mathbf{e} = \mathbf{y} - \hat{\mathbf{y}}", pos="right", size="footnotesize")
    s = 0.22
    d1, d2 = unit(E), unit(-YH)
    c.segment3(F(YH + s * d1), F(YH + s * (d1 + d2)), color="ink", width=style.CTRL)
    c.segment3(F(YH + s * (d1 + d2)), F(YH + s * d2), color="ink", width=style.CTRL)


assert F(E)[2] > 0
