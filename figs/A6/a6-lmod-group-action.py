"""A6, Chapter 1, fig:lmod-group-action. The group C3 acting on R^2 by rotation, and the module R[C3] = R^3.

Left: the generator g is the rotation through 2 pi / 3; a vector v and its images gv and g^2 v form an equilateral
triangle. Right: R^3 with g permuting the axes e1 -> e2 -> e3 -> e1. The line through (1, 1, 1) is fixed by g, and
on the plane x + y + z = 0 the map g is a rotation through 2 pi / 3. The program checks all of this: g^3 = 1, the
triangle has equal sides, the permutation matrix fixes (1, 1, 1), maps the plane into itself, and in an orthonormal
basis of the plane has the matrix of the rotation of the left panel.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

T = 2 * math.pi / 3
ROT = np.array([[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]])
assert np.allclose(np.linalg.matrix_power(ROT, 3), np.eye(2))
V = np.array([1.0, 0.35])
TRI = [V, ROT @ V, ROT @ ROT @ V]
SIDES = [np.linalg.norm(TRI[i] - TRI[(i + 1) % 3]) for i in range(3)]
assert max(SIDES) - min(SIDES) < 1e-12

P = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])          # g e1 = e2, g e2 = e3, g e3 = e1
assert (P @ np.eye(3)[:, 0] == np.eye(3)[:, 1]).all() and (np.linalg.matrix_power(P, 3) == np.eye(3)).all()
assert (P @ np.ones(3) == np.ones(3)).all()
U1 = np.array([1, -1, 0]) / math.sqrt(2)
U2 = np.array([1, 1, -2]) / math.sqrt(6)
BASIS = np.stack([U1, U2], axis=1)
assert np.allclose(BASIS.T @ BASIS, np.eye(2))
ON_PLANE = BASIS.T @ P @ BASIS
assert np.allclose(BASIS @ ON_PLANE, P @ BASIS)                  # g maps the plane into itself
assert np.allclose(ON_PLANE, ROT) or np.allclose(ON_PLANE, ROT.T)  # a rotation through 2 pi / 3

ALT = ("Two panels. Left: axes in the plane with three arrows v, gv and g squared v from the origin, at angles "
       "of 120 degrees, whose tips are joined into an equilateral triangle; a curved arrow marks the rotation g. "
       "Right: three axes e1, e2, e3 in space with curved arrows from e1 to e2, e2 to e3 and e3 to e1; a line "
       "through the origin and (1, 1, 1) is marked as fixed by g, and a shaded hexagon in the plane x + y + z = 0 "
       "is marked as rotated by g.")


@figure("a6-lmod-group-action", size=(FULL, 2.3), panels=2, share=False, view=(35, 22), alt=ALT)
def group_action(a, b):
    a.camera = None
    a.segment((-1.3, 0), (1.3, 0), color="muted", width=0.4)
    a.segment((0, -1.2), (0, 1.2), color="muted", width=0.4)
    names = ["v", "gv", "g^2v"]
    for w, n in zip(TRI, names):
        a.arrow((0, 0), tuple(w), color="accent", width=1.0, label=n)
    a.polygon([tuple(w) for w in TRI], color="accent", width=0.5, dash="dashed")
    a.arc((0, 0), 0.27, math.degrees(math.atan2(V[1], V[0])) + 8, math.degrees(math.atan2(V[1], V[0])) + 112,
          color="ink", width=0.6, arrow="->")
    a.label((0.1, 0.4), "g", pos="center", size="footnotesize")
    a.caption = r"$C_3$ on $\mathbb{R}^2$"

    L = 1.4
    for i, n in enumerate(["e_1", "e_2", "e_3"]):
        q = [0.0, 0.0, 0.0]
        q[i] = L
        b.arrow3((0, 0, 0), tuple(q), color="ink", label=n)
    for i in range(3):
        p = np.zeros(3)
        q = np.zeros(3)
        p[i] = 1.05
        q[(i + 1) % 3] = 1.05
        mid = (p + q) / 2 * 1.35
        b.curve([tuple(p), tuple(mid), tuple(q)], color="muted", width=0.6, smooth=True, arrow="->")
    hexagon = [math.cos(k * math.pi / 3) * U1 + math.sin(k * math.pi / 3) * U2 for k in range(6)]
    b.polygon3([tuple(0.75 * h) for h in hexagon], fill="accent", k=0.8, opacity=0.6, edge="accent")
    b.segment3((-0.5, -0.5, -0.5), (0.9, 0.9, 0.9), color="accent", width=1.0)
    # beside the lower part of the line, where the hexagon is wide enough for the name
    b.label((0.25, 0.25, 0.25), r"\mathbb{R}(1,1,1)", pos="right", color="accent", size="footnotesize")
    low = min((0.75 * h for h in hexagon), key=lambda h: b.P(h)[1])   # the lowest corner on the page
    b.label(tuple(low), r"x + y + z = 0", pos="below", color="accent", size="footnotesize")
    b.caption = r"$\mathbb{R}[C_3] = \mathbb{R}^3$"
