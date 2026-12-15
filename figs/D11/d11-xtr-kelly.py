"""D11, Chapter 4, fig:xtr-kelly. The step of Kelly's proof of the Sylvester-Gallai theorem.

A line l holds three points of the set, and P is a point of the set off l, with Q the foot of the perpendicular from
P. Two of the three points, B and A, lie on one side of Q, with B nearer to Q; B may be Q itself. The method: the
program computes, in both cases, the distance from B to the line m = PA, the distance from Q to m and the distance
PQ, and checks that d(B, m) <= d(Q, m) < PQ, with equality only when B = Q. So B and m are a closer pair than P and
l.
"""

import math

from mhb.figlib import FULL, figure


def dist(p, a, b):
    return abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) / math.dist(a, b)


def foot(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


Q, P = (0.0, 0.0), (0.0, 1.4)
CASES = [dict(B=(1.1, 0.0), A=(2.6, 0.0), C=(-1.5, 0.0)), dict(B=Q, A=(2.4, 0.0), C=(-1.6, 0.0))]
for case in CASES:
    dB, dQ, dP = dist(case["B"], P, case["A"]), dist(Q, P, case["A"]), math.dist(P, Q)
    assert dB <= dQ + 1e-12 < dP and (case["B"] == Q or dB < dQ)
    case["d"] = dB
assert abs(CASES[0]["d"] - 0.7111) < 1e-3

ALT = ("Two panels, each with a horizontal line l holding three points C, B, A, a point P above the line and the foot "
       "Q of the perpendicular from P. A line m runs from P down to A. A short thick segment from B meets m at a "
       "right angle, and it is shorter than PQ. On the left B lies between Q and A; on the right B is Q.")


def panel(c, case):
    B, A, Cc = case["B"], case["A"], case["C"]
    c.segment((-2.0, 0.0), (3.1, 0.0), color="ink", width=0.8)
    c.label((3.1, 0.0), r"\ell", pos="right", size="footnotesize")
    dx, dy = A[0] - P[0], A[1] - P[1]
    c.segment((P[0] - 0.25 * dx, P[1] - 0.25 * dy), (A[0] + 0.15 * dx, A[1] + 0.15 * dy), color="muted", width=0.8)
    c.label((A[0] + 0.15 * dx, A[1] + 0.15 * dy), "m", pos="below right", size="footnotesize")
    c.segment(P, Q, color="ink", width=0.8, dash="dashed")
    if B != Q:
        c.right_angle(Q, A, P, s=4.0)
    F = foot(B, P, A)
    c.segment(B, F, color="accent", width=1.4)
    c.right_angle(F, B, A, s=4.0)
    c.point(P, "P", pos="above", size="footnotesize")
    c.point(A, "A", pos="below", size="footnotesize")
    c.point(Cc, "C", pos="below", size="footnotesize")
    if B == Q:
        c.point(B, "B = Q", pos="below", size="footnotesize")
    else:
        c.point(B, "B", pos="below", size="footnotesize")
        c.point(Q, "Q", pos="below", size="footnotesize", hollow=True)


@figure("d11-xtr-kelly", size=(FULL, 2.0), panels=2, alt=ALT)
def kelly(left, right):
    panel(left, CASES[0])
    panel(right, CASES[1])
