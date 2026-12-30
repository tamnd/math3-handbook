"""G26, Chapter 12, fig:vltn-cut. The steps of the theorem of Bolyai and Gerwien.

Panel (a): the triangle a = (0, 0), b = (3, 0), c = (1, 1.6), cut along the segment between the midpoints M of ac
and N of bc; the top piece MNc turns by pi about N to M'Nb with M' = 2N - M. Panel (b): the parallelogram P(x) with
b = 2, h = 1, x = 0.4, cut by the segment from (0, 0) to (x + r, h), r = 0.8, into T and Q, and the copy T + (b, 0).
Panel (c): the rectangle with the sides b = 1.6 and a = 0.6, and the parallelogram P(s) with s = sqrt(1 - a^2), whose
slanted side has the length 1. The program checks the areas and the positions of the points.
"""

import math

from mhb.figlib import FULL, figure


def area(pts):
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


def add(p, q, t=1.0):
    return (p[0] + t * q[0], p[1] + t * q[1])


# (a) a triangle becomes a parallelogram
A, B, C = (0.0, 0.0), (3.0, 0.0), (1.0, 1.6)
M = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
N = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
M2 = (2 * N[0] - M[0], 2 * N[1] - M[1])
assert math.isclose(2 * N[0] - C[0], B[0]) and math.isclose(2 * N[1] - C[1], B[1])
assert math.isclose(M2[0], B[0] + M[0] - A[0]) and math.isclose(M2[1], B[1] + M[1] - A[1])
assert math.isclose(area([A, B, M2, M]), area([A, B, C]))

# (b) P(x) ~ P(x + r)
BB, H, X, R = 2.0, 1.0, 0.4, 0.8


def par(x):
    return [(0.0, 0.0), (BB, 0.0), (BB + x, H), (x, H)]


T = [(0.0, 0.0), (X + R, H), (X, H)]
Q = [(0.0, 0.0), (BB, 0.0), (BB + X, H), (X + R, H)]
T2 = [add(p, (BB, 0.0)) for p in T]
assert math.isclose(area(T) + area(Q), area(par(X)))
assert math.isclose(area(Q) + area(T2), area(par(X + R)))
assert math.isclose(area(par(X + R)), BB * H)

# (c) a rectangle and P(s) with a side of length 1
SA, SB = 0.6, 1.6
S = math.sqrt(1 - SA * SA)
assert math.isclose(math.hypot(S, SA), 1.0)
P_S = [(0.0, 0.0), (SB, 0.0), (SB + S, SA), (S, SA)]
assert math.isclose(area(P_S), SA * SB)
assert math.isclose(area(P_S) / 1.0, SA * SB)  # base 1, height ab

ALT = ("Three panels. Left: a triangle cut by the segment between the midpoints M and N of two sides; the small top "
       "triangle, turned by a half turn about N, fills the gap at the right, and the result is a parallelogram. "
       "Middle: a parallelogram cut by a segment from its lower left corner into a thin triangle T and a piece Q; the "
       "triangle moved to the right by the length of the base gives a more slanted parallelogram. Right: a dashed "
       "rectangle and a parallelogram with the same base and height whose slanted side has length 1.")


@figure("g26-vltn-cut", size=(FULL, 1.7), panels=3, share=True, ratios=(1.25, 1.25, 1.0), alt=ALT)
def cutfig(a, b, c):
    a.view(-0.35, 3.85, -0.4, 1.9)
    a.region([A, B, N, M], color="light", k=1.0, edge="ink")
    a.region([M, N, C], color="accent", k=0.6, edge="ink")
    a.region([M2, N, B], color="accent", k=0.85, edge="accent")
    a.segment(M, N, color="ink")
    a.points([A, B, C], ["a", "b", "c"], pos=["below left", "below", "above"])
    a.point(M, "M", pos="left")
    a.point(N, "N", pos="above right")
    a.point(M2, "M'", pos="right")

    b.view(-0.3, 3.75, -0.4, 1.4)
    b.region(Q, color="light", k=1.0, edge="ink")
    b.region(T, color="accent", k=0.6, edge="ink")
    b.region(T2, color="accent", k=0.85, edge="accent")
    b.label((0.56, 0.7), "T", pos="center", size="footnotesize")
    b.label((1.25, 0.4), "Q", pos="center", size="footnotesize")
    b.label((3.3, 0.35), "T + (b, 0)", pos="right", size="footnotesize")

    c.view(-0.45, 2.65, -0.4, 1.2)
    c.polygon([(0, 0), (SB, 0), (SB, SA), (0, SA)], color="muted", dash="dashed")
    c.region(P_S, color="accent", k=0.75, edge="ink")
    c.label((0.66, 0.2), "1", pos="center", size="footnotesize")
    c.label((SB / 2, 0.0), "b", pos="below", size="footnotesize")
    c.label((0.0, SA / 2), "a", pos="left", size="footnotesize")
