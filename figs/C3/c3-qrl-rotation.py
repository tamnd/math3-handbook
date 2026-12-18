"""C3, Chapter 4, fig:qrl-rotation. The Givens rotation with c = 3/5 and s = 4/5 turns x = (3, 4) onto (5, 0).

The program checks that G = [[c, s], [-s, c]] is orthogonal with determinant 1, that G x = (5, 0) to 1e-15, and that the angle from (5, 0) to x is arctan(4/3) = 53.13 degrees, the arc the figure draws."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

C, S = 0.6, 0.8
G = np.array([[C, S], [-S, C]])
X = np.array([3.0, 4.0])
assert np.allclose(G @ G.T, np.eye(2)) and abs(np.linalg.det(G) - 1) < 1e-15
assert np.allclose(G @ X, (5, 0), atol=1e-15)
TH = math.degrees(math.atan2(4, 3))
assert abs(TH - 53.13) < 0.01

ALT = ("Axes in the plane. A black arrow from the origin to x = (3, 4), and an accent arrow from the origin to "
       "(5, 0) on the first axis. A grey arc of radius 5 joins their tips, and an arrow on the arc points from x "
       "down to (5, 0). The angle between the two arrows at the origin is marked theta.")


@figure("c3-qrl-rotation", size=(WIDE, 2.4), alt=ALT)
def rotation(c):
    c.axes(-0.5, 5.8, -0.5, 4.6, xlabel="", ylabel="", xticks=(1, 2, 3, 4, 5), yticks=(1, 2, 3, 4), zero="")
    c.arc((0, 0), 5, 0, TH, color="muted", width=0.6)
    a = math.radians(TH * 0.45)
    b = math.radians(TH * 0.4)
    c.arrow((5 * math.cos(a), 5 * math.sin(a)), (5 * math.cos(b), 5 * math.sin(b)), color="muted", width=0.6)
    c.arrow((0, 0), tuple(X), color="ink", width=1.0)
    c.arrow((0, 0), (5, 0), color="accent", width=1.1)
    c.angle((0, 0), (5, 0), tuple(X), label=r"\theta", r=22)
    c.label(tuple(X), "x = (3, 4)", pos="above left", gap=2)
    c.label((5, 0), "G x = (5, 0)", pos="above right", color="accent", gap=3)
