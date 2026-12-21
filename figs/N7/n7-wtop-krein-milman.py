"""N7, Chapter 7, fig:wtop-krein-milman. The Krein-Milman theorem for a set in the plane.

A is the convex hull of the unit disc and the point p = (2.6, 0). The tangents from p touch the circle at the angles
+-theta with cos(theta) = 1/2.6. The extreme points of A are p and the far arc from theta to 360 - theta degrees. For
the functional psi(x) = cos(theta) x_1 + sin(theta) x_2 the largest value on A is 1, taken on the segment from the
tangent point to p. The program checks these facts on samples of the disc.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([2.6, 0.0])
TH = math.acos(1 / 2.6)
L = np.array([math.cos(TH), math.sin(TH)])
T = L.copy()                                   # the upper tangent point
assert abs(L @ P - 1) < 1e-15 and abs(L @ T - 1) < 1e-15
assert abs((P - T) @ T) < 1e-14                # the segment from T to p is tangent
for s in np.linspace(0, 2 * math.pi, 721):
    q = np.array([math.cos(s), math.sin(s)])
    assert L @ q <= 1 + 1e-15
ARC = [(math.cos(t), math.sin(t)) for t in np.linspace(TH, 2 * math.pi - TH, 120)]
HULL = ARC + [tuple(P)]

ALT = ("Two panels. Left: a shaded set shaped like an ice cream cone lying on its side: a disc and a point to its "
       "right, joined by two tangent segments. The point and the far arc of the circle are drawn thick. Right: the "
       "same set with an arrow for a functional psi and dashed parallel level lines of psi; the last level line touches "
       "the set along the upper tangent segment, which is drawn thick, with dots at its two ends.")


@figure("n7-wtop-krein-milman", size=(FULL, 1.9), panels=2, share=True, aspect="equal", alt=ALT)
def krein_milman(left, right):
    for cv in (left, right):
        cv.view(-1.3, 3.0, -1.35, 1.45)
        cv.region(HULL, color="accent", k=0.8, edge="muted")
    left.path(ARC, color="accent", width=2.0)
    left.point(tuple(P), r=2.2, color="accent")
    left.label(tuple(P), "p", pos="right", size="scriptsize", gap=3)
    left.label((-0.2, 0), "A", pos="center", size="footnotesize")
    left.caption = r"$A = \overline{\operatorname{conv}} \operatorname{ext} A$"
    d = np.array([-L[1], L[0]])
    for lev in (1.0, 0.2, -0.6):
        base = lev * L
        right.segment(tuple(base - 1.6 * d), tuple(base + 1.6 * d), color="muted", width=0.4, dash="dashed")
    right.arrow((0, 0), tuple(0.6 * L), color="ink", width=0.7)
    right.label(tuple(0.6 * L), r"\psi", pos="above left", size="scriptsize", gap=2)
    right.segment(tuple(T), tuple(P), color="ink", width=2.0)
    right.point(tuple(T), r=2.0, color="ink")
    right.point(tuple(P), r=2.0, color="ink")
    right.label(tuple((T + P) / 2), r"A_\psi", pos="above right", size="scriptsize", color="ink", gap=2)
    right.caption = r"the face $A_\psi$ where $\psi$ is largest"
