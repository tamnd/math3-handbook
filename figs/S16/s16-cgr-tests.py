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


ALT_CGR_OPENING = ("(a) A shaded triangle of three thick rods, with a dot at each joint. (b) A dashed square with a "
                   "dot at each corner, and beside it a shaded rhombus of four rods, leaning right, with an angle "
                   "of about 60 degrees.")


@figure("s16-cgr-opening", size=(4.4, 1.6), panels=2, alt=ALT_CGR_OPENING)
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


ALT_CGR_MATCHING = ("Left: ABC, C on top; one tick on AB, two on BC, three on CA; one arc at A, two at B. Right: P "
                    "on top, R bottom left, Q right; one tick on RQ, two on RP, three on PQ; two arcs at R, one at "
                    "Q.")


@figure("s16-cgr-matching", size=(4.4, 1.6), alt=ALT_CGR_MATCHING)
def matching(c):
    A, B, C = T
    marked(c, A, B, C, "ABC", FILL)
    Q, R, P = move(T, 200, True, (4.6, 0.9))
    marked(c, Q, R, P, "QRP", FILL2)
    check("AB = QR", dist(A, B), dist(Q, R))
    check("BC = RP", dist(B, C), dist(R, P))


ALT_CGR_SAS = ("Left: ABC, C at the top; one tick on AB, two on AC, an arc at A. Right: the tilted DEF, D at the "
               "bottom, E at the right, F at the top left; one tick on DE, two on DF, an arc at D.")


@figure("s16-cgr-sas", size=(4.4, 1.5), alt=ALT_CGR_SAS)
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


ALT_CGR_BISECT = ("The segments AB and CD cross at M, A at the bottom left, B at the top right, C at the top, D at "
                  "the bottom. One tick marks AM and MB, two ticks CM and MD. The triangles AMC and BMD are shaded "
                  "and meet only at M.")


@figure("s16-cgr-bisect", size=(2.4, 1.6), alt=ALT_CGR_BISECT)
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


ALT_CGR_SSA = ("The shaded triangle ABC, base AC horizontal, B at the top right, an arc at A. BC' runs to C' "
               "between A and C; BC' and BC have one tick each. A dashed arc about B passes through C' and C.")


@figure("s16-cgr-ssa", size=(3.0, 1.5), alt=ALT_CGR_SSA)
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
