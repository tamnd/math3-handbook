"""A17, Chapter 6, fig:pert-angles. Two planes through the origin of R^3 and their principal angles.

P is the plane x3 = 0 with the basis e1, e2. Q has the orthonormal basis e1, w = (0, cos phi, sin phi) with
phi = 40 degrees. The method: the program computes the singular values of Q1^T P1 with numpy and checks that they are
1 and cos phi, so that the principal angles are 0 and phi, and it checks that w is a unit vector orthogonal to e1.
"""

import numpy as np

from mhb.figlib import FULL, figure

phi = np.radians(40)
e1, e2, e3 = np.eye(3)
w = np.array([0.0, np.cos(phi), np.sin(phi)])
P1 = np.c_[e1, e2]
Q1 = np.c_[e1, w]
s = np.linalg.svd(Q1.T @ P1, compute_uv=False)
assert np.allclose(s, [1.0, np.cos(phi)], atol=1e-12)
assert np.isclose(w @ w, 1.0) and np.isclose(w @ e1, 0.0)
ANGLES = np.degrees(np.arccos(np.clip(s, -1, 1)))
assert np.allclose(ANGLES, [0.0, 40.0], atol=1e-6)

ALT = ("Two flat parallelograms through the origin in space: a horizontal plane P and a plane Q tilted up from it by "
       "40 degrees. They meet along a dashed line, and the vector e1 is an arrow on this line. In each plane another arrow "
       "points away from the dashed line at a right angle to it: e2 in P and w in Q. A small arc between the two arrows is marked "
       "theta 2 = phi.")

L = 1.2


@figure("a17-pert-angles", size=(FULL, 2.6), view=(55, 28), alt=ALT)
def angles(cv):
    cv.polygon3([(-L, 0, 0), (L, 0, 0), (L, L, 0), (-L, L, 0)], fill="muted", k=0.85)
    cv.polygon3([(-L, 0, 0), (L, 0, 0), tuple(L * e1 + L * w), tuple(-L * e1 + L * w)], fill="series1", k=0.8)
    cv.segment3((-L, 0, 0), (L, 0, 0), color="ink", width=0.5, dash="dashed")
    cv.arrow3((0, 0, 0), (1, 0, 0), label=r"e_1", pos="below")
    cv.arrow3((0, 0, 0), tuple(e2), label=r"e_2", pos="right")
    cv.arrow3((0, 0, 0), tuple(w), color="series1", label=r"w", pos="right")
    t = np.linspace(0, phi, 30)
    rr = 0.45
    cv.path([(0, rr * np.cos(a), rr * np.sin(a)) for a in t], color="ink", width=0.6)
    m = phi / 2
    cv.label((0, rr * np.cos(m), rr * np.sin(m)), r"\theta_2 = \varphi", pos="right", size="footnotesize")
    cv.label((-0.85 * L, 0.8 * L, 0), r"\mathcal{P}", pos="center")
    cv.label(tuple(-L * e1 + L * w), r"\mathcal{Q}", pos="above left", color="series1")
