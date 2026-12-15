"""S16, Chapter 2, fig:cgr-opening, fig:cgr-matching, fig:cgr-sas, fig:cgr-bisect and fig:cgr-ssa.

fig:cgr-opening: (a) three rods joined at their ends make one triangle; (b) four rods of 1 unit make a square, and
the same rods fold into a rhombus with an angle of 60 degrees.
fig:cgr-matching: the triangle ABC and a congruent copy, turned over, named QRP; ticks mark the sides and arcs the
angles, so that A goes to Q, B to R and C to P.
fig:cgr-sas: two triangles ABC and DEF with AB = DE, AC = DF and the included angles at A and D equal.
fig:cgr-bisect: the segments AB and CD cross at their common midpoint M; the triangles AMC and BMD.
fig:cgr-ssa: the triangles ABC and ABC' have AB in common, the angle at A in common and BC = BC', but they are not
congruent; C and C' are the two points where the circle about B of radius BC meets the ray from A.

Method: each copy is a rotation, a reflection and a shift of the first triangle, computed with numbers; check()
tests the equal lengths that the marks claim.
"""
import math

import numpy as np

from mhb.figlib import FULL, figure

from s16kit_cgr import FILL, FILL2, ang, check, dist, names, tri


def move(pts, turn: float, flip: bool, shift):
    """Reflect (in the x-axis) if flip, turn by `turn` degrees, then shift."""
    t = math.radians(turn)
    R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    out = []
    for p in pts:
        p = np.array([p[0], -p[1] if flip else p[1]], float)
        out.append(R @ p + np.asarray(shift, float))
    return out


@figure("s16-cgr-opening", size=(4.4, 1.6), panels=2)
def opening(a, b):
    P = [(0, 0), (1.6, 0), (0.5, 1.1)]
    a.polygon(P, fill=FILL, color="series1", width=2.2)
    for p in P:
        a.point(p, r=2.4)
    a.caption = "three rods: one shape"
    s = 1.1
    sq = [(0, 0), (s, 0), (s, s), (0, s)]
    b.polygon(sq, color="muted", dash="dashed")
    d = (s * math.cos(math.radians(60)), s * math.sin(math.radians(60)))
    rh = [(1.6, 0), (1.6 + s, 0), (1.6 + s + d[0], d[1]), (1.6 + d[0], d[1])]
    b.polygon(rh, fill=FILL2, color="series2", width=2.2)
    for p in sq + rh:
        b.point(p, r=2.4)
    b.caption = "four rods: many shapes"
    check("rhombus side", dist(rh[1], rh[2]), s)


T = [(0.0, 0.0), (2.0, 0.0), (0.6, 1.3)]       # A, B, C


def marked(c, A, B, C, n, fill):
    """The triangle with ticks: AB one, BC two, CA three; arcs: A one, B two, C none."""
    tri(c, A, B, C, fill=fill)
    c.equal_marks(A, B, 1)
    c.equal_marks(B, C, 2)
    c.equal_marks(C, A, 3)
    ang(c, A, B, C, 1)
    ang(c, B, A, C, 2)
    names(c, dict(zip(n, (A, B, C))))


@figure("s16-cgr-matching", size=(4.4, 1.6))
def matching(c):
    A, B, C = T
    marked(c, A, B, C, "ABC", FILL)
    Q, R, P = move(T, 200, True, (4.6, 0.9))
    marked(c, Q, R, P, "QRP", FILL2)
    check("AB = QR", dist(A, B), dist(Q, R))
    check("BC = RP", dist(B, C), dist(R, P))


@figure("s16-cgr-sas", size=(4.4, 1.5))
def sas(c):
    A, B, C = (0, 0), (2.1, 0), (0.7, 1.2)
    tri(c, A, B, C, fill=FILL)
    D, E, F = move([A, B, C], 25, False, (3.2, -0.2))
    tri(c, D, E, F, fill=FILL2)
    for X, Y, Z in ((A, B, C), (D, E, F)):
        c.equal_marks(X, Y, 1)
        c.equal_marks(X, Z, 2)
        ang(c, X, Y, Z, 1, color="series3")
    names(c, {"A": A, "B": B, "C": C})
    names(c, {"D": D, "E": E, "F": F})
    check("AB = DE", dist(A, B), dist(D, E))


@figure("s16-cgr-bisect", size=(2.4, 1.6))
def bisect(c):
    M = np.array((1.0, 0.7))
    u, v = np.array((1.0, 0.55)), np.array((0.45, -0.75))
    A, B, C, D = M - u, M + u, M - v, M + v
    c.segment(A, B)
    c.segment(C, D)
    c.polygon([A, M, C], fill=FILL)
    c.polygon([B, M, D], fill=FILL2)
    c.equal_marks(A, M, 1)
    c.equal_marks(M, B, 1)
    c.equal_marks(C, M, 2)
    c.equal_marks(M, D, 2)
    names(c, {"A": A, "B": B, "C": C, "D": D})
    c.label(M, "M", pos="right", gap=4)
    check("AM = MB", dist(A, M), dist(M, B))


@figure("s16-cgr-ssa", size=(3.0, 1.5))
def ssa(c):
    A, B = np.array((0.0, 0.0)), np.array((2.2, 1.3))
    d = np.array((1.0, 0.0))
    r = 1.45
    # the points X = A + t d with |X - B| = r: t^2 - 2 t (B . d) + |B|^2 - r^2 = 0
    bd = B @ d
    disc = bd * bd - (B @ B - r * r)
    t1, t2 = bd - math.sqrt(disc), bd + math.sqrt(disc)
    C1, C2 = A + t1 * d, A + t2 * d
    a1 = math.degrees(math.atan2(*(C1 - B)[::-1])) - 12
    a2 = math.degrees(math.atan2(*(C2 - B)[::-1])) + 12
    c.arc(B, r, a1 % 360, a2 % 360, color="muted", width=0.5, dash="dashed")
    c.polygon([A, B, C2], fill=FILL)
    c.segment(B, C1, color="series2")
    c.equal_marks(B, C1, 1, color="series2")
    c.equal_marks(B, C2, 1)
    ang(c, A, C2, B, 1, r=14)
    names(c, {"A": A, "B": B}, centre=(1.6, 0.3))
    c.label(C1, "C'", pos="below", gap=2.4)
    c.label(C2, "C", pos="below", gap=2.4)
    check("BC = BC'", dist(B, C1), dist(B, C2))
