"""G24, Chapter 3, fig:rax-power: the power of a point as a product of directed lengths.

(a) A point P inside a circle and a chord AB through P. (b) A point P outside, a secant through P that meets the circle
at A and B, and a tangent PT. In both panels F is the foot of the perpendicular from O to the line AB. The program
asserts that F is the midpoint of AB, that PA . PB (directed) equals |OP|^2 - r^2, negative in (a) and positive in
(b), and that |PT|^2 is the same number in (b).
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, foot, line_circle, midpoint, on_circle, pt, tangent_points  # noqa: E402
from g24rax import power  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O, RHO = pt(0, 0), 1.6
CIRCLE = (O, RHO)


def chord(P, deg):
    """The two points of the line through P in the direction deg on the circle, A nearer the start of the line."""
    Q = P + np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
    A, B = line_circle(P, Q, CIRCLE)
    u = Q - P
    if (A - P) @ u > (B - P) @ u:
        A, B = B, A
    return A, B, u / np.linalg.norm(u)


P1 = on_circle((O, 0.75), 115.0) + 0.85 * np.array([math.cos(math.radians(25.0)), math.sin(math.radians(25.0))])
A1, B1, u1 = chord(P1, 25.0)
F1 = foot(O, A1, B1)
assert np.allclose(F1, midpoint(A1, B1))
prod1 = ((A1 - P1) @ u1) * ((B1 - P1) @ u1)
assert np.isclose(prod1, power(P1, CIRCLE)) and prod1 < 0

P2 = on_circle((O, 0.8), 250.0) + 2.9 * np.array([math.cos(math.radians(-20.0)), math.sin(math.radians(-20.0))])
A2, B2, u2 = chord(P2, 160.0)
F2 = foot(O, A2, B2)
assert np.allclose(F2, midpoint(A2, B2))
prod2 = ((A2 - P2) @ u2) * ((B2 - P2) @ u2)
assert np.isclose(prod2, power(P2, CIRCLE)) and prod2 > 0
T2 = max(tangent_points(P2, CIRCLE), key=lambda X: X[1])
assert np.isclose(dist(P2, T2) ** 2, prod2)

ALT = ("Two panels with a circle with centre O. (a) A point P inside the circle and a chord AB through P; the "
       "perpendicular from O meets the chord at its midpoint F, with a right-angle mark. (b) A point P outside the "
       "circle; a line from P cuts the circle at A and then B, with the foot F of the perpendicular from O between "
       "them; a second line from P touches the circle at T, and the radius OT is perpendicular to PT.")


@figure("g24-rax-power", size=(5.0, 2.4), panels=2, alt=ALT)
def power_fig(a, b):
    for c in (a, b):
        c.circle(O, RHO, color="ink", width=0.8)
        c.point(O, "O", pos=225)
    a.segment(A1 - 0.25 * u1, B1 + 0.25 * u1, color="accent", width=0.9)
    a.segment(O, F1, color="muted", width=0.6, dash="dashed")
    a.right_angle(F1, O, B1)
    a.point(A1, "A", pos=150)
    a.point(B1, "B", pos=90)
    a.point(P1, "P", pos=-65)
    a.point(F1, "F", pos=115)
    a.caption = "$P$ inside: the product is negative"
    b.segment(P2, B2 + 0.25 * u2, color="accent", width=0.9)
    b.segment(P2, T2, color="accent", width=0.9)
    b.segment(O, T2, color="muted", width=0.6)
    b.segment(O, F2, color="muted", width=0.6, dash="dashed")
    b.right_angle(F2, O, P2)
    b.right_angle(T2, O, P2)
    b.point(A2, "A", pos=-80)
    b.point(B2, "B", pos=-150)
    b.point(P2, "P", pos=0)
    b.point(F2, "F", pos=-100)
    b.point(T2, "T", pos=60)
    b.caption = "$P$ outside: secant and tangent"
