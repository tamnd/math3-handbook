"""G26, Chapter 2, fig:cbod-polygons. A body between a polygon P and its dilate lambda P.

K is an ellipse with centre C, half axes 1.4 and 0.85, turned by 20 degrees; the origin is an interior point of K.
P is the heptagon with corners on the boundary of K at seven equally spaced parameter values. Since 0 is an interior
point of P, the least lambda with K inside lambda P is the largest ratio h_K(u)/h_P(u) over unit vectors u. The
program finds it, prints it for the caption, and checks P inside K and K inside lambda P.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([0.25, 0.1])
A, B, PHI = 1.4, 0.85, math.radians(20)
E = np.array([math.cos(PHI), math.sin(PHI)])
F = np.array([-math.sin(PHI), math.cos(PHI)])


def ell(s):
    s = np.atleast_1d(s)
    return C + np.outer(A * np.cos(s), E) + np.outer(B * np.sin(s), F)


BD = ell(np.linspace(0, 2 * math.pi, 4000, endpoint=False))
P = ell(0.3 + 2 * math.pi * np.arange(7) / 7)

th = np.linspace(0, 2 * math.pi, 20000, endpoint=False)
U = np.array([np.cos(th), np.sin(th)])
hK = C @ U + np.sqrt(A**2 * (E @ U) ** 2 + B**2 * (F @ U) ** 2)     # exact support function of K
assert np.allclose(hK, np.max(BD @ U, axis=0), atol=1e-5)
hP = np.max(P @ U, axis=0)
assert np.all(hP > 0)                                   # 0 is an interior point of P
LAM = float(np.max(hK / hP))
assert np.all(hP <= hK + 1e-12)                         # P inside K
assert np.all(hK <= LAM * hP + 1e-12)                   # K inside lambda P
assert abs(LAM - 1.14) < 0.005, LAM
print(f"lambda = {LAM:.4f}")

ALT = ("An oval body K with the origin inside it. A heptagon P has its seven corners on the boundary of K, so it lies "
       "in K. A larger dashed heptagon, P scaled by about 1.14 from the origin, holds K and touches it.")


@figure("g26-cbod-polygons", size=(FULL, 2.4), alt=ALT)
def polygons(c):
    c.region(BD[::20], color="accent", edge="accent")
    c.polygon(P, color="ink", width=0.7)
    c.polygon(LAM * P, color="muted", dash="dashed", width=0.6)
    c.point((0, 0), r=1.2)
    c.label(C + np.array([0.35, 0.05]), "K", pos="center")
    c.label(0.8 * (P[1] + P[2]) / 2, "P", pos="center")
    c.label(LAM * P[4] - np.array([0.03, 0.03]), r"\lambda P", pos="below left")
