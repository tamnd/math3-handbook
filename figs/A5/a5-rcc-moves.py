"""A5, Chapter 3, fig:rcc-moves. The three ways to make a new point with ruler and compass.

Left: two lines meet in one point. Middle: a line and a circle meet in two points. Right: two circles meet in two
points, which lie on the common chord, the line that is the difference of the two circle equations. The program
computes the meeting points and checks that they lie on both curves.
"""

import math

from mhb.figlib import figure

# Left: the line through P1, P2 and the line through Q1, Q2.
P1, P2, Q1, Q2 = (-1.0, -0.6), (1.2, 0.9), (-0.9, 0.8), (1.1, -0.5)


def meet(p, q, r, s):
    """The meeting point of the lines pq and rs."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p, q, r, s
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


X = meet(P1, P2, Q1, Q2)


def on_line(z, p, q):
    return abs((q[0] - p[0]) * (z[1] - p[1]) - (q[1] - p[1]) * (z[0] - p[0])) < 1e-9


assert on_line(X, P1, P2) and on_line(X, Q1, Q2)

# Middle: the circle with centre 0 and radius 1, and the line y = 0.4 x + 0.3.
C0, R0 = (0.0, 0.0), 1.0
M, B = 0.4, 0.3
qa, qb, qc = 1 + M * M, 2 * M * B, B * B - R0 * R0
LC = [((-qb + s * math.sqrt(qb * qb - 4 * qa * qc)) / (2 * qa)) for s in (-1, 1)]
LC = [(x, M * x + B) for x in LC]
assert all(abs(x * x + y * y - 1) < 1e-12 for x, y in LC)

# Right: circles with centres (0, 0) and (1.2, 0) and radii 1 and 0.8; the chord is x = (1 + 1.44 - 0.64)/2.4.
A0, RA, A1, RB = (0.0, 0.0), 1.0, (1.2, 0.0), 0.8
XC = (RA ** 2 - RB ** 2 + A1[0] ** 2) / (2 * A1[0])
YC = math.sqrt(RA ** 2 - XC ** 2)
CC = [(XC, YC), (XC, -YC)]
assert all(abs((x - A1[0]) ** 2 + y * y - RB ** 2) < 1e-12 for x, y in CC)

ALT = ("Three panels. Left: two lines cross at one marked point. Middle: a line cuts a circle at two marked points. "
       "Right: two overlapping circles meet at two marked points, joined by a dashed vertical chord.")


@figure("a5-rcc-moves", size=(5.3, 1.75), panels=3, share=True, alt=ALT)
def moves(a, b, c):
    a.segment(P1, P2, color="ink", width=0.7)
    a.segment(Q1, Q2, color="ink", width=0.7)
    for p in (P1, P2, Q1, Q2):
        a.point(p, color="muted", r=1.5)
    a.point(X, color="accent", r=2.4)
    a.view(-1.25, 1.35, -1.1, 1.1)

    b.circle(C0, R0, color="ink", width=0.7)
    b.point(C0, color="muted", r=1.5)
    b.segment((-1.25, M * -1.25 + B), (1.25, M * 1.25 + B), color="ink", width=0.7)
    for p in LC:
        b.point(p, color="accent", r=2.4)
    b.view(-1.3, 1.3, -1.1, 1.1)

    c.circle(A0, RA, color="ink", width=0.7)
    c.circle(A1, RB, color="ink", width=0.7)
    for p in (A0, A1):
        c.point(p, color="muted", r=1.5)
    c.segment((XC, -1.05), (XC, 1.05), color="muted", width=0.6, dash="dashed")
    for p in CC:
        c.point(p, color="accent", r=2.4)
    c.view(-1.1, 2.1, -1.1, 1.1)
