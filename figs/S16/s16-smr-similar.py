"""S16, Chapter 6, fig:smr-similar, fig:smr-aa, fig:smr-not-similar, fig:smr-river, fig:smr-bisector and fig:smr-area.

fig:smr-similar: triangles ABC and DEF with equal matching angles and sides in the ratio 3 : 2.
fig:smr-aa: the proof of AA: B' on AB with AB' = DE, and the parallel B'C' to BC.
fig:smr-not-similar: (a) a square and a rectangle have the same angles; (b) a square and a rhombus have
proportional sides.
fig:smr-river: the width AT of a river from two similar right triangles TAB and DCB.
fig:smr-bisector: the bisector AD of angle A, and the parallel CE to it, with E on the line BA beyond A.
fig:smr-area: (a) a triangle with sides twice as long cut into 4 copies; (b) matching heights h and kh.

Method: the points are computed in the plane; check() tests the facts that the captions state.
"""
import math

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import intersect_lines, orient


def check(ok: bool, what: str):
    if not ok:
        raise AssertionError(what)


def dist(p, q) -> float:
    return float(np.linalg.norm(np.subtract(q, p)))


def ang(v, a, b) -> float:
    u, w = np.subtract(a, v), np.subtract(b, v)
    return math.degrees(math.acos(float(np.dot(u, w)) / (np.linalg.norm(u) * np.linalg.norm(w))))


def mark(c, v, a, b, **kw):
    """The angle mark at v between the rays toward a and b, whichever way is less than 180 degrees."""
    if orient(v, a, b) > 0:
        c.angle(v, a, b, **kw)
    else:
        c.angle(v, b, a, **kw)


def name(c, pts):
    for p, n, pos in pts:
        c.point(p, n, pos=pos)


@figure("s16-smr-similar", size=(4.0, 1.5))
def similar(c):
    A, B, C = np.array((0.6, 2.1)), np.array((0.0, 0.0)), np.array((3.0, 0.0))
    k = 2 / 3
    off = np.array((3.8, 0.0))
    D, E, F = off + k * A, off + k * B, off + k * C
    check(abs(dist(D, E) / dist(A, B) - k) < 1e-9 and abs(dist(E, F) / dist(B, C) - k) < 1e-9, "ratio 2/3")
    for (P, Q, R), r in (((A, B, C), 11.0), ((D, E, F), 9.0)):
        c.polygon([P, Q, R])
        mark(c, P, Q, R, r=r, color="series1")
        mark(c, Q, P, R, r=r, color="series2")
        mark(c, R, P, Q, r=r + 2, color="series3")
    name(c, ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"),
             (D, "D", "above"), (E, "E", "below left"), (F, "F", "below right")))


@figure("s16-smr-aa", size=(4.0, 1.6))
def aa(c):
    A, B, C = np.array((0.8, 2.4)), np.array((0.0, 0.0)), np.array((3.2, 0.0))
    k = 0.6
    off = np.array((3.9, 0.0))
    D, E, F = off + k * A, off + k * B, off + k * C
    B1 = A + k * (B - A)
    C1 = intersect_lines(B1, C - B, A, C - A)
    check(abs(dist(A, B1) - dist(D, E)) < 1e-9, "AB' = DE")
    check(abs(ang(B1, A, C1) - ang(B, A, C)) < 1e-9, "corresponding angles at B' and B")
    c.polygon([A, B, C])
    c.segment(B1, C1, color="series2", dash="dashed")
    c.polygon([D, E, F])
    mark(c, A, B, C, r=10, color="series1")
    mark(c, D, E, F, r=10, color="series1")
    mark(c, B, A, C, r=10, color="series3")
    mark(c, B1, A, C1, r=8, color="series3")
    mark(c, E, D, F, r=10, color="series3")
    c.equal_marks(A, B1, 1)
    c.equal_marks(D, E, 1)
    name(c, ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (B1, "B'", "left"),
             (C1, "C'", "right"), (D, "D", "above"), (E, "E", "below left"), (F, "F", "below right")))


@figure("s16-smr-not-similar", size=(4.0, 1.1), panels=2)
def not_similar(a, b):
    sq = [np.array(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
    rect = [np.array(p) for p in ((1.6, 0), (3.6, 0), (3.6, 1), (1.6, 1))]
    a.polygon(sq)
    a.polygon(rect)
    for P in (sq, rect):
        for i in range(4):
            a.right_angle(P[i], P[i - 1], P[(i + 1) % 4], s=4.5)
    t = math.radians(60)
    rh = [np.array((1.6, 0.0)), np.array((2.6, 0.0))]
    rh += [rh[1] + (math.cos(t), math.sin(t)), rh[0] + (math.cos(t), math.sin(t))]
    check(all(abs(dist(rh[i], rh[(i + 1) % 4]) - 1) < 1e-9 for i in range(4)), "rhombus sides 1")
    b.polygon(sq)
    b.polygon(rh)
    for P in (sq, rh):
        for i in range(4):
            b.equal_marks(P[i], P[(i + 1) % 4], 1)
    a.caption = "same angles"
    b.caption = "equal sides"


@figure("s16-smr-river", size=(3.6, 1.7))
def river(c):
    T = np.array((0.0, 2.2))                        # the tree on the far bank
    A = np.array((0.0, 0.0))                        # the stake on the near bank, opposite the tree
    B = np.array((2.4, 0.0))
    Cp = np.array((3.6, 0.0))
    D = intersect_lines(T, B - T, Cp, (0.0, -1.0))   # walk from C away from the river until D, B, T line up
    check(abs(dist(A, T) - dist(A, B) * dist(Cp, D) / dist(B, Cp)) < 1e-9, "AT = AB * CD / BC")
    c.region([(-0.6, 0.0), (4.2, 0.0), (4.2, 1.9), (-0.6, 1.9)], color="series1", k=0.88)
    c.segment((-0.6, 0.0), (4.2, 0.0), color="muted")
    c.segment((-0.6, 1.9), (4.2, 1.9), color="muted")
    c.segment(T, A)
    c.segment(A, Cp)
    c.segment(Cp, D)
    c.segment(T, D, color="series2", dash="dashed")
    c.right_angle(A, T, B)
    c.right_angle(Cp, B, D)
    name(c, ((T, "T", "above"), (A, "A", "below left"), (B, "B", "above right"), (Cp, "C", "above right"),
             (D, "D", "below")))


@figure("s16-smr-bisector", size=(3.0, 1.8))
def bisector(c):
    A, B, C = np.array((1.2, 1.8)), np.array((0.0, 0.0)), np.array((3.4, 0.0))
    u = (B - A) / dist(A, B) + (C - A) / dist(A, C)  # the bisector direction
    D = intersect_lines(A, u, B, C - B)
    E = intersect_lines(C, u, A, B - A)
    check(abs(dist(B, D) / dist(D, C) - dist(A, B) / dist(A, C)) < 1e-9, "BD/DC = AB/AC")
    check(abs(dist(A, E) - dist(A, C)) < 1e-9, "AE = AC")
    c.polygon([A, B, C])
    c.segment(A, D, color="series1")
    c.segment(A, E, color="muted", dash="dashed")
    c.segment(C, E, color="series2", dash="dashed")
    mark(c, A, B, D, r=12, color="series1")
    mark(c, A, D, C, r=14, color="series1")
    c.equal_marks(A, E, 2)
    c.equal_marks(A, C, 2)
    name(c, ((A, "A", "left"), (B, "B", "below left"), (C, "C", "below right"), (D, "D", "below"),
             (E, "E", "above")))


@figure("s16-smr-area", size=(4.0, 1.5), panels=2)
def area(a, b):
    A, B, C = np.array((0.8, 2.0)), np.array((0.0, 0.0)), np.array((3.0, 0.0))
    M, N, P = (A + B) / 2, (B + C) / 2, (C + A) / 2
    a.region([B, N, M], color="series1", k=0.8)
    a.polygon([A, B, C])
    a.polygon([M, N, P], color="muted")
    name(a, ((A, "", "above"), (B, "", "below"), (C, "", "below")))
    k = 1.6
    s = 1 / k
    A2, B2, C2 = s * A, s * B, s * C
    off = np.array((0.0, 0.0))
    small = [A2 + off, B2 + off, C2 + off]
    off2 = np.array((2.2, 0.0))
    big = [A + off2 - (0, 0), B + off2, C + off2]
    for tri, H in ((small, small[0]), (big, big[0])):
        b.polygon(tri)
        foot = np.array((H[0], 0.0))
        b.segment(H, foot, color="series2", dash="dashed")
        b.right_angle(foot, tri[2], H, s=4)
    b.label((small[0][0], small[0][1] / 2), "h", pos="right")
    b.label((big[0][0], big[0][1] / 2), "kh", pos="right")
    a.caption = "four copies at half size"
    b.caption = "matching heights"
