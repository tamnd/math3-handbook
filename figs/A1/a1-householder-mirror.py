"""A1, Chapter 10, fig:householder-mirror. A Householder reflection sends x = (3, 4) to the axis, by two mirrors.

The method: |x| = 5, so Hx is (5, 0) or (-5, 0). For the target y the program takes v = x - y, the mirror line
orthogonal to v through 0, and H = I - 2 v v^T / v^T v; it checks that H is orthogonal and symmetric, that H x = y,
and that H v = -v. The left panel has v = (-2, 4) and y = (5, 0); the right panel has v = (8, 4) and y = (-5, 0), the
choice of the sign that the code makes because x1 = 3 > 0. A thin arc of radius 5 shows that the length stays.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = np.array([3.0, 4.0])
R = float(np.linalg.norm(X))
assert abs(R - 5) < 1e-12


def householder(v):
    return np.eye(2) - 2 * np.outer(v, v) / (v @ v)


CASES = []
for y in (np.array([R, 0.0]), np.array([-R, 0.0])):
    v = X - y
    H = householder(v)
    assert np.allclose(H @ X, y) and np.allclose(H.T @ H, np.eye(2)) and np.allclose(H, H.T)
    assert np.allclose(H @ v, -v)
    CASES.append((y, v, H))
assert np.allclose(CASES[0][1], (-2, 4)) and np.allclose(CASES[1][1], (8, 4))
assert np.allclose(CASES[0][2], [[0.6, 0.8], [0.8, -0.6]])
O = np.zeros(2)
ALT = ("Two panels with the arrow x = (3, 4). On the left a dashed mirror line through the origin, at a right angle "
       "to v = (-2, 4), reflects x onto (5, 0). On the right another mirror, at a right angle to v = (8, 4), "
       "reflects x onto (-5, 0). An arc of radius 5 joins x to its image in each panel.")


def panel(c, y, v, vpos):
    m = np.array([-v[1], v[0]]) / np.linalg.norm(v)      # the direction of the mirror
    c.axes(-5.6, 5.6, -0.8, 5.0, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    m = m * np.sign(m[1])                                 # point it up
    t0 = 0.8 / m[1]                                       # from y = -0.8 ...
    t1 = min(4.8 / m[1], 5.4 / abs(m[0]))                 # ... to the top or the side of the window
    c.segment(-t0 * m, t1 * m, color="accent", dash="dashed", width=0.6)
    c.label(t1 * m, r"\text{mirror}", pos="above", color="accent", size="footnotesize")
    a0, a1 = sorted((math.degrees(math.atan2(X[1], X[0])), math.degrees(math.atan2(y[1], y[0]))))
    c.arc(O, R, a0, a1, color="light", width=0.6)
    c.segment(X, y, color="muted", width=0.4, dash="dotted")
    c.arrow(O, X, label=r"\mathbf{x} = (3, 4)", pos="above")
    c.arrow(O, y, color="accent", width=1.2, label=rf"H\mathbf{{x}} = ({y[0]:.0f}, 0)", pos="below")
    vs = v / np.linalg.norm(v) * 1.6
    c.arrow(O, vs, color="muted", label=rf"\mathbf{{v}} = ({v[0]:.0f}, {v[1]:.0f})", pos=vpos)


@figure("a1-householder-mirror", size=(FULL, 2.4), panels=2, alt=ALT)
def mirror(a, b):
    panel(a, *CASES[0][:2], "left")
    panel(b, *CASES[1][:2], "above right")
