"""G24, Chapter 6, fig:hmt-opening: a circle inside a circle, touching it, and the line through the two points of contact.

The circle omega touches Gamma from inside at T and touches the chord AB of Gamma at P. The program computes A and B
as the points of the tangent at P on Gamma and M as the second point of the line TP on Gamma. It asserts that omega
is inside Gamma and touches it only at T, that |MA| = |MB|, that M and T are on opposite sides of AB, and that the
tangent to Gamma at M is parallel to AB.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (dist, line_circle, on_circle, orient, perp, pt, second_point,  # noqa: E402
                    tangent_dir)

from mhb.figlib import figure  # noqa: E402

O, R = pt(0.0, 0.0), 2.0
r = 0.8
T = on_circle((O, R), 125.0)
Q = O + (R - r) / R * (T - O)
P = on_circle((Q, r), -35.0)
u = perp(P - Q)
A, B = sorted(line_circle(P, P + u, (O, R)), key=lambda X: X[0])
M = second_point(T, P, (O, R))

assert np.isclose(dist(O, Q) + r, R)
assert np.isclose(dist(Q, T), r)
assert abs(float((P - Q) @ (B - A))) < 1e-9
assert np.isclose(dist(M, A), dist(M, B))
assert orient(A, B, M) * orient(A, B, T) < 0
assert abs(float(tangent_dir((O, R), M) @ perp(B - A))) < 1e-9

ALT = ("A large circle Gamma and a small circle omega inside it, touching it at T in the upper left. A chord AB of "
       "Gamma touches omega at P. The line from T through P meets Gamma again at M, below the chord, and M is "
       "half way along the arc AB that does not contain T; thin chords AM and MB carry equal marks. A dashed line touches Gamma at M; it is parallel to AB.")


@figure("g24-hmt-opening", size=(2.8, 2.8), alt=ALT)
def opening(cv):
    cv.circle(O, R, color="ink", width=0.9)
    cv.circle(Q, r, color="accent", width=0.9)
    cv.segment(A, B, color="ink", width=0.9)
    cv.segment(T, M, color="accent", width=0.7)
    t = tangent_dir((O, R), M)
    cv.segment(M - 1.1 * t, M + 1.1 * t, color="muted", width=0.6, dash="dashed")
    cv.segment(A, M, color="muted", width=0.5)
    cv.segment(M, B, color="muted", width=0.5)
    cv.equal_marks(A, M, 1)
    cv.equal_marks(M, B, 1)
    cv.point(T, "T", pos=125)
    cv.point(P, "P", pos=-80)
    cv.point(A, "A", pos=180)
    cv.point(B, "B", pos=60)
    cv.point(M, "M", pos=-60)
    cv.label(on_circle((O, R), 40.0), r"\Gamma", pos=40)
    cv.label(on_circle((Q, r), 230.0), r"\omega", pos=230)
