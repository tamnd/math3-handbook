"""G24, Chapter 1, fig:dan-imo2015: IMO 2015 Problem 4.

The triangle ABC with its circumcircle and circumcentre O. A circle with centre A meets BC at D and E and the
circumcircle at F and G. The circle BDF meets AB again at K, and the circle CGE meets CA again at L. The lines FK and
GL meet at X on the line AO. The program computes every point, asserts the order of the points in the problem, and
asserts that X lies on AO.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (circle_through, circles_meet, circumcircle, dist, line_circle, line_meet, orient,  # noqa: E402
                    pt, second_point)

from mhb.figlib import figure  # noqa: E402

B, C, A = pt(0.0, 0.0), pt(4.0, 0.0), pt(1.6, 2.8)
O, R = circumcircle(A, B, C)
GAMMA = (A, 3.0)
D, E = sorted(line_circle(B, C, GAMMA), key=lambda P: float(P[0]))
assert 0 < D[0] < E[0] < C[0]
F, G = sorted(circles_meet((O, R), GAMMA), key=lambda P: orient(A, B, P))
assert orient(A, B, F) < 0 < orient(A, C, G)
K = second_point(B, A, circle_through(B, D, F))
L = second_point(C, A, circle_through(C, G, E))
assert 0 < (K - B) @ (A - B) < (A - B) @ (A - B) and 0 < (L - C) @ (A - C) < (A - C) @ (A - C)
X = line_meet(F, K, G, L)
assert abs(orient(A, O, X)) < 1e-9 * (1 + dist(A, X))
assert np.isclose(dist(A, F), dist(A, G)) and np.isclose(dist(O, F), dist(O, G))

ALT = ("A triangle ABC with its circumcircle and centre O. A grey circle with centre A cuts BC at D and E and the "
       "circumcircle at F, on the arc AB, and G, on the arc CA. Two dashed circles go through B, D, F and through "
       "C, G, E; they meet AB again at K and CA again at L. The thick lines FK and GL meet at X, and X lies on the "
       "dashed line AO.")


@figure("g24-dan-imo2015", size=(3.4, 3.3), alt=ALT)
def imo2015(c):
    c.circle(O, R, color="ink")
    c.circle(*GAMMA, color="muted")
    c.circle(*circle_through(B, D, F), color="muted", dash="dashed")
    c.circle(*circle_through(C, G, E), color="muted", dash="dashed")
    c.polygon([A, B, C], color="ink")
    far = max((A, X, O), key=lambda P: float((P - A) @ (O - A)))
    c.segment(A, far, color="muted", dash="dashed")
    c.segment(F, X, color="accent", width=1.2)
    c.segment(G, X, color="accent", width=1.2)
    for P, name in ((A, "A"), (B, "B"), (C, "C"), (D, "D"), (E, "E"), (F, "F"), (G, "G"), (K, "K"), (L, "L"),
                    (O, "O"), (X, "X")):
        c.point(P, name, pos=205 if name == "F" else "auto")
