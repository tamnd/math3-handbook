"""A1, Chapter 5, fig:four-subspaces. The four fundamental subspaces of an m x n matrix A of rank r.

On the left, R^n: the row space C(A^T) (dimension r) and the null space N(A) (dimension n - r) drawn as two
rectangles that meet at 0 at a right angle. On the right, R^m: the column space C(A) (dimension r) and the left null
space N(A^T) (dimension m - r). The arrows: A takes the row space onto the column space and N(A) to 0; A^T takes the
column space onto the row space and N(A^T) to 0. The method: the program builds each rectangle from two
perpendicular sides, checks the right angles, and checks the four dimensions of the matrix of ex:four-subspaces
(m = 3, n = 4, r = 2) add up: r + (n - r) = n and r + (m - r) = m.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.geom import rank


def e(deg):
    t = np.radians(deg)
    return np.array([np.cos(t), np.sin(t)])


EX = [[1, 3, 0, 2], [0, 0, 1, 3], [1, 3, 1, 5]]      # the 3 x 4 matrix of ex:four-subspaces
m, n, r = 3, 4, rank(EX)
assert r == 2 and r + (n - r) == n and r + (m - r) == m

OL, OR = np.array([0.0, 0.0]), np.array([6.0, 0.0])


def rect(o, d1, a, d2, b):
    assert abs(d1 @ d2) < 1e-12
    return [o, o + a * d1, o + a * d1 + b * d2, o + b * d2]


ROWSP = rect(OL, e(135), 1.9, e(45), 1.5)
NULSP = rect(OL, e(225), 1.3, e(315), 1.2)
COLSP = rect(OR, e(45), 1.9, e(135), 1.5)
LEFTN = rect(OR, e(315), 1.3, e(225), 1.1)
assert abs((ROWSP[3] - OL) @ (NULSP[3] - OL)) < 1e-12        # the sides at the two right-angle marks
assert abs((COLSP[3] - OR) @ (LEFTN[3] - OR)) < 1e-12


def centre(pts):
    return sum(pts) / len(pts)


ALT = ("Two crosses of rectangles. On the left, in R^n, the row space of dimension r sits above the origin and the "
       "null space of dimension n - r sits below it, at a right angle. On the right, in R^m, the column space of "
       "dimension r sits above and the left null space of dimension m - r below. Arrows marked A and A transpose "
       "go across.")


@figure("a1-four-subspaces", size=(FULL, 2.9), alt=ALT)
def four(c):
    c.view(-2.3, 8.3, -2.2, 3.1)
    c.region(ROWSP, color="accent", k=0.75, edge="ink", width=style.CTRL)
    c.region(COLSP, color="accent", k=0.75, edge="ink", width=style.CTRL)
    c.region(NULSP, color="accent", k=0.92, edge="ink", width=style.CTRL)
    c.region(LEFTN, color="accent", k=0.92, edge="ink", width=style.CTRL)
    c.right_angle(OL, OL + e(45), OL + e(315))
    c.right_angle(OR, OR + e(135), OR + e(225))
    for pts, name, dim in ((ROWSP, r"C(A^{\mathsf T})", "r"), (NULSP, "N(A)", "n - r"),
                           (COLSP, "C(A)", "r"), (LEFTN, r"N(A^{\mathsf T})", "m - r")):
        p = centre(pts)
        c.label(p + np.array([0, 0.2]), name, pos="center", size="footnotesize")
        c.label(p - np.array([0, 0.25]), rf"\dim {dim}", pos="center", size="scriptsize")
    c.label(OL + np.array([0, 2.75]), r"\mathbb{R}^n", pos="center")
    c.label(OR + np.array([0, 2.75]), r"\mathbb{R}^m", pos="center")
    rc, cc = centre(ROWSP), centre(COLSP)
    c.arrow(rc + np.array([0.7, 0.35]), cc + np.array([-0.7, 0.35]), label="A", pos="above", at=0.5)
    c.arrow(cc + np.array([-0.7, -0.35]), rc + np.array([0.7, -0.35]), label=r"A^{\mathsf T}", pos="below", at=0.5)
    nc, lc = centre(NULSP), centre(LEFTN)
    c.arrow(nc + np.array([0.5, -0.1]), OR - np.array([0.12, 0.06]), color="muted", label="A", pos="below", at=0.22)
    c.arrow(lc + np.array([-0.5, -0.1]), OL + np.array([0.12, -0.06]), color="muted", label=r"A^{\mathsf T}",
            pos="below", at=0.22)
    c.point(OL, r"\mathbf{0}", pos="left")
    c.point(OR, r"\mathbf{0}", pos="right")
