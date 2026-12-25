"""G5, Chapter 7, fig:exc-excision. A space X, a subspace A, and a set Z whose closure lies in the interior of A.

X is the rounded rectangle [0, 4] x [0, 2.4]. A is the closed region inside the ellipse with centre (2.5, 1.2) and
semi-axes 1.15 and 0.85, tinted. Z is the closed region inside the ellipse with centre (2.65, 1.15) and semi-axes 0.5
and 0.32, in a dark tint. The program checks that the ellipse A lies inside the rectangle with a gap, and that each
point of Z satisfies the inequality of A with the value at most 0.75, so the closure of Z is in the interior of A.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, tint

XR = (0.0, 4.0, 0.0, 2.4)
A_C, A_R = np.array([2.5, 1.2]), np.array([1.15, 0.85])
Z_C, Z_R = np.array([2.65, 1.15]), np.array([0.5, 0.32])


def ellipse(c, r, n=120):
    return [(c[0] + r[0] * math.cos(t), c[1] + r[1] * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n,
                                                                                         endpoint=False)]


def a_value(p):
    return ((p[0] - A_C[0]) / A_R[0]) ** 2 + ((p[1] - A_C[1]) / A_R[1]) ** 2


for p in ellipse(A_C, A_R):
    assert XR[0] + 0.2 < p[0] < XR[1] - 0.2 and XR[2] + 0.2 < p[1] < XR[3] - 0.2
assert max(a_value(p) for p in ellipse(Z_C, Z_R, 400)) <= 0.75

ALT = ("A large rounded rectangle labelled X. Inside it, on the right, is a shaded oval labelled A. Inside the oval, "
       "away from its edge, is a smaller dark oval labelled Z.")


@figure("g5-exc-excision", size=(WIDE, 2.2), alt=ALT)
def plot(c):
    c.view(-0.1, 4.1, -0.1, 2.5)
    c.rounded_rect(XR[0], XR[2], XR[1], XR[3], 0.25, color="ink", width=1.0)
    c.label((0.3, 2.1), "X", pos="center")
    c.polygon(ellipse(A_C, A_R), fill=tint("accent", 0.8), color="accent", width=1.0)
    c.label((A_C[0] - 0.8, A_C[1] + 0.35), "A", pos="center")
    c.polygon(ellipse(Z_C, Z_R), fill=tint("accent", 0.4), color="accent", width=0.8)
    c.label(tuple(Z_C), "Z", pos="center", color="ink")
