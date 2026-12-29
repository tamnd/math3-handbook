"""G24, Chapter 4, fig:cev-desargues: two triangles in perspective from a point.

The triangles ABC and A'B'C' are in perspective from O: O, A, A' are on one line, and so on. The pairs of
corresponding side lines meet at X, Y, Z. The program computes X, Y, Z as meeting points and asserts that they lie on
one line, and that the figure is in general position (no two of the ten points close together).
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, line_meet, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O = pt(0.0, 0.0)
A, B, C = pt(1.0, 1.04), pt(1.0, 0.06), pt(1.68, -0.57)
A2, B2, C2 = 1.54 * A, 2.05 * B, 2.6 * C
X = line_meet(B, C, B2, C2)
Y = line_meet(C, A, C2, A2)
Z = line_meet(A, B, A2, B2)
assert abs(orient(X, Y, Z)) < 1e-9 * (1 + dist(X, Y) * dist(X, Z))
PTS = [O, A, B, C, A2, B2, C2, X, Y, Z]
assert min(dist(P, Q) for P, Q in itertools.combinations(PTS, 2)) > 0.45

ALT = ("Three lines from a point O at the left carry the points A and A', B and B', C and C', with the first point of "
       "each pair nearer to O. The triangle ABC is small and the triangle A'B'C' is larger. The side lines BC and "
       "B'C' meet at X, CA and C'A' at Y, and AB and A'B' at Z. The three points X, Y, Z lie on one line, drawn in "
       "colour.")


def span(c, pts, margin=0.25, **kw):
    u = pts[1] - pts[0]
    u = u / dist(pts[0], pts[1])
    s = sorted(pts, key=lambda P: float(P @ u))
    c.segment(s[0] - margin * u, s[-1] + margin * u, **kw)


@figure("g24-cev-desargues", size=(3.6, 2.6), alt=ALT)
def desargues(c):
    for P, Q in ((A, A2), (B, B2), (C, C2)):
        c.segment(O, Q + 0.25 * (Q - O) / dist(O, Q), color="muted", width=0.6)
    for P, Q, R in ((B, C, X), (C, A, Y), (A, B, Z)):
        c.segment(P, R, color="muted", width=0.5, dash="dashed")
    for P, Q, R in ((B2, C2, X), (C2, A2, Y), (A2, B2, Z)):
        c.segment(P, R, color="muted", width=0.5, dash="dashed")
    c.polygon([A, B, C], color="ink", width=1.1)
    c.polygon([A2, B2, C2], color="ink", width=1.1)
    span(c, [X, Y, Z], color="accent", width=1.1)
    c.point(O, "O", pos=180)
    for P, n, p in ((A, "A", 150), (B, "B", -110), (C, "C", -150), (A2, "A'", 0), (B2, "B'", -90), (C2, "C'", -60),
                    (X, "X", -150), (Y, "Y", 60), (Z, "Z", 45)):
        c.point(P, n, pos=p)
