"""A1, Chapter 13, fig:svd-subspaces. The singular vectors are orthonormal bases of the four fundamental subspaces.

On the left, R^n: v1, ..., vr span the row space C(A^T), and v_{r+1}, ..., vn span the null space N(A). On the
right, R^m: u1, ..., ur span the column space C(A), and u_{r+1}, ..., um span the left null space N(A^T). A takes v_i
to sigma_i u_i for i <= r and the other v_i to 0. The drawing copies the layout of fig:four-subspaces of Chapter 5.
The method: the program builds each rectangle from two perpendicular sides and checks the right angles, and checks
the claims on the 3 x 4 matrix of Chapter 5: its SVD has r = 2 nonzero singular values, A v_i = sigma_i u_i, and
A v_3 = A v_4 = 0.
"""

import numpy as np
from c13kit import svd_checked

from mhb.figlib import FULL, figure, style


def e(deg):
    t = np.radians(deg)
    return np.array([np.cos(t), np.sin(t)])


EX = np.array([[1, 3, 0, 2], [0, 0, 1, 3], [1, 3, 1, 5]], float)
U, s, Vt = np.linalg.svd(EX)
r = int((s > 1e-10).sum())
assert r == 2 and EX.shape == (3, 4)
for i in range(4):
    want = s[i] * U[:, i] if i < r else np.zeros(3)
    assert np.allclose(EX @ Vt[i], want)
svd_checked(EX)

OL, OR = np.array([0.0, 0.0]), np.array([6.0, 0.0])


def rect(o, d1, a, d2, b):
    assert abs(d1 @ d2) < 1e-12
    return [o, o + a * d1, o + a * d1 + b * d2, o + b * d2]


ROWSP = rect(OL, e(135), 1.9, e(45), 1.5)
NULSP = rect(OL, e(225), 1.3, e(315), 1.2)
COLSP = rect(OR, e(45), 1.9, e(135), 1.5)
LEFTN = rect(OR, e(315), 1.3, e(225), 1.1)


def centre(pts):
    return sum(pts) / len(pts)


ALT = ("Two crosses of rectangles as in Chapter 5. In R^n the row space holds v1 to vr and the null space holds "
       "v_{r+1} to vn. In R^m the column space holds u1 to ur and the left null space holds u_{r+1} to um. An arrow "
       "marked A v_i = sigma_i u_i goes across from the row space to the column space, an arrow marked A transpose "
       "u_i = sigma_i v_i goes back, and an arrow from the null space goes to 0.")


@figure("a1-svd-subspaces", size=(FULL, 2.9), alt=ALT)
def subspaces(c):
    c.view(-2.3, 8.3, -2.2, 3.1)
    c.region(ROWSP, color="accent", k=0.75, edge="ink", width=style.CTRL)
    c.region(COLSP, color="accent", k=0.75, edge="ink", width=style.CTRL)
    c.region(NULSP, color="accent", k=0.92, edge="ink", width=style.CTRL)
    c.region(LEFTN, color="accent", k=0.92, edge="ink", width=style.CTRL)
    c.right_angle(OL, OL + e(45), OL + e(315))
    c.right_angle(OR, OR + e(135), OR + e(225))
    for pts, name, basis in ((ROWSP, r"C(A^{\mathsf T})", r"\mathbf{v}_1, \dots, \mathbf{v}_r"),
                             (NULSP, "N(A)", r"\mathbf{v}_{r+1}, \dots, \mathbf{v}_n"),
                             (COLSP, "C(A)", r"\mathbf{u}_1, \dots, \mathbf{u}_r"),
                             (LEFTN, r"N(A^{\mathsf T})", r"\mathbf{u}_{r+1}, \dots, \mathbf{u}_m")):
        p = centre(pts)
        c.label(p + np.array([0, 0.2]), name, pos="center", size="footnotesize")
        c.label(p - np.array([0, 0.25]), basis, pos="center", size="scriptsize")
    c.label(OL + np.array([0, 2.75]), r"\mathbb{R}^n", pos="center")
    c.label(OR + np.array([0, 2.75]), r"\mathbb{R}^m", pos="center")
    rc, cc = centre(ROWSP), centre(COLSP)
    c.arrow(rc + np.array([0.7, 0.35]), cc + np.array([-0.7, 0.35]), label=r"A\mathbf{v}_i = \sigma_i\mathbf{u}_i",
            pos="above", at=0.5)
    c.arrow(cc + np.array([-0.7, -0.35]), rc + np.array([0.7, -0.35]),
            label=r"A^{\mathsf T}\mathbf{u}_i = \sigma_i\mathbf{v}_i", pos="below", at=0.5)
    nc = centre(NULSP)
    c.arrow(nc + np.array([0.5, -0.1]), OR - np.array([0.12, 0.06]), color="muted", label=r"A\mathbf{v}_i = \mathbf{0}",
            pos="below", at=0.3)
    c.point(OL, r"\mathbf{0}", pos="left")
    c.point(OR, r"\mathbf{0}", pos="right")
