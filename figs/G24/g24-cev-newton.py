"""G24, Chapter 4, fig:cev-newton: the Newton line of a complete quadrilateral.

The lines BC, CA, AB and a fourth line through D, E, F. The diagonals AD, BE, CF have the midpoints L, M, N. The
points A', B', C' are the midpoints of the sides of ABC, and L, M, N lie on the side lines B'C', C'A', A'B'. The
program asserts that no two of the four lines are parallel, that no three pass through one point, and that L, M, N
lie on one line.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, line_meet, midpoint, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = pt(1.3, 3.0), pt(0.0, 0.0), pt(4.2, 0.0)
E0, F0 = C + 0.25 * (A - C), A + 0.35 * (B - A)
D = line_meet(E0, F0, B, C)
E, F = line_meet(D, E0, C, A), line_meet(D, E0, A, B)
LINES = [(B, C), (C, A), (A, B), (D, E)]
for (P, Q), (R, S) in itertools.combinations(LINES, 2):
    assert abs(orient(P, Q, Q + (S - R))) > 1e-6  # no two parallel
VERTS = [A, B, C, D, E, F]
assert min(dist(P, Q) for P, Q in itertools.combinations(VERTS, 2)) > 0.5  # six different vertices
L, M, N = midpoint(A, D), midpoint(B, E), midpoint(C, F)
A1, B1, C1 = midpoint(B, C), midpoint(C, A), midpoint(A, B)
assert abs(orient(L, M, N)) < 1e-9
for P, U, V in ((L, B1, C1), (M, C1, A1), (N, A1, B1)):
    assert abs(orient(P, U, V)) < 1e-9

ALT = ("A triangle ABC with B and C on a horizontal base, and a fourth line that crosses the sides AB at F and CA at E "
       "and meets the line BC at D beyond C. Dashed segments join the opposite vertices: A to D, B to E and C to F. "
       "Their midpoints L, M, N lie on one line, drawn in colour. A dotted triangle joins the midpoints A', B', C' "
       "of the sides of ABC; L lies on B'C', M on C'A' and N on A'B'.")


def span(c, pts, margin=0.3, **kw):
    u = pts[1] - pts[0]
    u = u / dist(pts[0], pts[1])
    s = sorted(pts, key=lambda P: float(P @ u))
    c.segment(s[0] - margin * u, s[-1] + margin * u, **kw)


@figure("g24-cev-newton", size=(3.6, 2.5), alt=ALT)
def newton(c):
    c.polygon([A1, B1, C1], color="muted", width=0.5, dash="dotted")
    span(c, [B, C, D], color="ink", width=0.9)
    span(c, [C, A, E], color="ink", width=0.9)
    span(c, [A, B, F], color="ink", width=0.9)
    span(c, [D, E, F], color="ink", width=0.9)
    for P, Q in ((A, D), (B, E), (C, F)):
        c.segment(P, Q, color="muted", width=0.6, dash="dashed")
    span(c, [L, M, N], margin=0.5, color="accent", width=1.1)
    for P, n, p in ((A, "A", 15), (B, "B", 140), (C, "C", -90), (D, "D", -90), (E, "E", 45), (F, "F", 205),
                    (L, "L", -90), (M, "M", -80), (N, "N", -65), (A1, "A'", -90), (B1, "B'", 20), (C1, "C'", 180)):
        c.point(P, n, pos=p)
