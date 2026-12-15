"""N2, Chapter 4, fig:tot-steepest-ascent.

The function f(x, y) = x^2 + 2 y^2 at a = (1, 0.5), with grad f(a) = (2, 2), and its level curve x^2 + 2 y^2 = 1.5
through a. From a, an arrow of length D_u f(a) in the direction u, for the 15 unit vectors u at the angles
pi/4 + k pi/16, k = -7, ..., 7, from the direction of the gradient. The dashed circle has the diameter from a to
a + grad f(a).

The method: the program computes D_u f(a) with a difference quotient and checks it against grad f(a) . u. It checks
that each value is positive, that the largest one is at k = 0 and equals |grad f(a)|, and that each tip lies on the
dashed circle.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return x * x + 2 * y * y


A = np.array([1.0, 0.5])
G = np.array([2 * A[0], 4 * A[1]])
assert np.allclose(G, (2, 2))
C = A + G / 2
RAD = np.linalg.norm(G) / 2
H = 1e-6
TIPS = []
for k in range(-7, 8):
    t = math.pi / 4 + k * math.pi / 16
    u = np.array([math.cos(t), math.sin(t)])
    d = (f(*(A + H * u)) - f(*(A - H * u))) / (2 * H)
    assert abs(d - G @ u) < 1e-6 and d > 0
    TIPS.append(A + d * u)
    assert abs(np.linalg.norm(TIPS[-1] - C) - RAD) < 1e-6
assert np.allclose(TIPS[7], A + G)
LEVEL = f(*A)
assert abs(LEVEL - 1.5) < 1e-12
ALT = ("An ellipse, the level curve of x squared plus 2 y squared through the point a = (1, 0.5). From a, fifteen "
       "arrows fan out to the upper right, on the outer side of the ellipse. The middle and longest arrow is the "
       "gradient (2, 2). The arrows get shorter as their direction turns away from the gradient, and their tips lie "
       "on a dashed circle through a whose diameter is the gradient.")


@figure("n2-steepest-ascent", size=(2.9, 2.9), alt=ALT)
def steepest(c):
    t = np.linspace(0, 2 * math.pi, 181)
    c.path([(math.sqrt(LEVEL) * math.cos(s), math.sqrt(LEVEL / 2) * math.sin(s)) for s in t], color="ink",
           width=0.8, closed=True)
    c.circle(C, RAD, color="muted", width=0.6, dash="dashed")
    for k, tip in enumerate(TIPS):
        if k != 7:
            c.arrow(A, tip, color="muted", width=0.6)
    c.arrow(A, A + G, color="accent", width=1.3)
    c.label(A + G, r"\mathbf{a} + \nabla f(\mathbf{a})", pos="above", size="small", color="accent")
    c.point(A, r"\mathbf{a}", pos="below left")
    c.label((-math.sqrt(LEVEL), 0), r"f = 1.5", pos="left", size="small")
