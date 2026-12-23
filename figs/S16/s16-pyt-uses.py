"""S16, Chapter 7: the figures of the converse and the uses of the theorem of Pythagoras.

fig:pyt-converse: (a) a triangle ABC with the sides a = 3, b = 4, c = 5; (b) the right triangle DEF with the legs a and b.
fig:pyt-acute-obtuse: the foot H of the perpendicular from A to the line BC, with x = CH, when the angle at C is
    (a) acute and (b) obtuse.
fig:pyt-special: (a) a square cut by its diagonal; (b) the triangle ABC with the angles 30 and 60 degrees and its
    mirror image ACD, which make the equilateral triangle ABD.
fig:pyt-distance: the points P and Q, and the point R = (x2, y1), on axes.
fig:pyt-box: a box with the edges a, b, c, the floor diagonal PR and the space diagonal PS.

Method: points from coordinates with numpy; each function asserts the lengths, the right angles and the sums
that its caption states. The box is drawn in an oblique projection, and its lengths are checked in space.
"""
import math

import numpy as np

from mhb.figlib import figure, tint
from mhb.figlib.geom import A

TOL = 1e-9


def dist(p, q):
    return float(np.linalg.norm(A(p) - A(q)))


def cross(u, v):
    return float(u[0] * v[1] - u[1] * v[0])


def angle(v, p, q):
    """The angle pvq in degrees."""
    u, w = A(p) - A(v), A(q) - A(v)
    return float(np.degrees(np.arccos(float(u @ w) / (np.linalg.norm(u) * np.linalg.norm(w)))))


def mark(c, v, p, q, color="ink", r=10.0, label=None):
    """The mark of the angle pvq at v, drawn on the inside whatever the orientation."""
    if cross(A(p) - A(v), A(q) - A(v)) > 0:
        c.angle(v, p, q, r=r, color=color, label=label)
    else:
        c.angle(v, q, p, r=r, color=color, label=label)


def mid(p, q):
    return (A(p) + A(q)) / 2


def turn(p, deg):
    t = math.radians(deg)
    return A((p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t)))


ALT_PYT_CONVERSE = ("(a) Triangle ABC, A at the top left, C at the bottom, B at the right; CB is a, CA b, AB c; no "
                    "angle is marked. (b) Triangle DEF, D at the top, a right angle at F at the bottom left, E at "
                    "the right; FE is a, FD b, DE c.")


@figure("s16-pyt-converse", size=(4.4, 1.7), panels=2, alt=ALT_PYT_CONVERSE)
def converse(a, b):
    # (a) the triangle ABC, turned so that no side is level
    C = A((0, 0))
    B, Aa = turn((3, 0), 20), turn((0, 4), 20)
    assert abs(dist(B, C) - 3) < TOL and abs(dist(Aa, C) - 4) < TOL and abs(dist(Aa, B) - 5) < TOL
    a.polygon([Aa, B, C])
    a.point(Aa, "A", pos="above")
    a.point(B, "B", pos="right")
    a.point(C, "C", pos="below left")
    a.label(mid(B, C), "a", pos="below right")
    a.label(mid(C, Aa), "b", pos="left")
    a.label(mid(Aa, B), "c", pos="above right")
    F, E, D = A((0, 0)), A((3, 0)), A((0, 4))
    assert abs(float((E - F) @ (D - F))) < TOL and abs(dist(D, E) - 5) < TOL
    b.polygon([D, E, F])
    b.right_angle(F, E, D)
    b.point(D, "D", pos="above")
    b.point(E, "E", pos="right")
    b.point(F, "F", pos="below left")
    b.label(mid(E, F), "a", pos="below")
    b.label(mid(F, D), "b", pos="left")
    b.label(mid(D, E), "c", pos="above right")


ALT_PYT_ACUTE_OBTUSE = ("Triangles ABC, A at the top, B at the right; AB is c, CA b. (a) C at the bottom left; a "
                        "dashed height y from A to H on CB, right-angle mark; braces mark x on CH and a on CB. (b) "
                        "H is left of C, on BC extended; dashed AH is y, dashed HC is x, right angle at H; CB is a.")


@figure("s16-pyt-acute-obtuse", size=(4.8, 1.8), panels=2, alt=ALT_PYT_ACUTE_OBTUSE)
def acute_obtuse(a, b):
    # (a) acute angle at C: the foot H on the segment CB
    C, B, Aa = A((0, 0)), A((4, 0)), A((1.3, 2.2))
    H = A((Aa[0], 0))
    x, y, la, lb, lc = dist(C, H), dist(Aa, H), dist(B, C), dist(C, Aa), dist(Aa, B)
    assert angle(C, Aa, B) < 90 and lc ** 2 < la ** 2 + lb ** 2
    assert abs(lc ** 2 - (la ** 2 + lb ** 2 - 2 * la * x)) < TOL
    a.polygon([Aa, B, C])
    a.segment(Aa, H, dash="dashed")
    a.right_angle(H, B, Aa)
    a.point(Aa, "A", pos="above")
    a.point(B, "B", pos="below right")
    a.point(C, "C", pos="below left")
    a.point(H, "H", pos="below")
    a.label(mid(C, Aa), "b", pos="above left")
    a.label(mid(Aa, B), "c", pos="above right")
    a.label(mid(Aa, H), "y", pos="right")
    a.brace(C, H, "x")
    a.brace(B, C, "a")
    # (b) obtuse angle at C: the foot H on the ray opposite to CB
    C, B, Aa = A((1.3, 0)), A((4.3, 0)), A((0, 1.8))
    H = A((0, 0))
    x, y, la, lb, lc = dist(C, H), dist(Aa, H), dist(B, C), dist(C, Aa), dist(Aa, B)
    assert angle(C, Aa, B) > 90 and lc ** 2 > la ** 2 + lb ** 2
    assert abs(lc ** 2 - (la ** 2 + lb ** 2 + 2 * la * x)) < TOL
    b.polygon([Aa, B, C])
    b.segment(H, C, dash="dashed")
    b.segment(Aa, H, dash="dashed")
    b.right_angle(H, B, Aa)
    b.point(Aa, "A", pos="above")
    b.point(B, "B", pos="below right")
    b.point(C, "C", pos="below")
    b.point(H, "H", pos="below left")
    b.label(mid(C, Aa), "b", pos="above right")
    b.label(mid(Aa, B), "c", pos="above right")
    b.label(mid(Aa, H), "y", pos="left")
    b.label(mid(C, B), "a", pos="below")
    b.brace(C, H, "x")


ALT_PYT_SPECIAL = ("(a) A square with its rising diagonal, the lower triangle shaded; sides s, diagonal s root 2, "
                   "45 degrees at both ends of it. (b) Shaded right triangle ABC: 60 degrees at B, bottom left, the "
                   "right angle at C, 30 degrees at A, top. BC is s, AB 2s, AC s root 3. Its dashed mirror image "
                   "ACD is on the right, CD s.")


@figure("s16-pyt-special", size=(4.4, 2.0), panels=2, alt=ALT_PYT_SPECIAL)
def special(a, b):
    s = 2.0
    P, Q, R, S = A((0, 0)), A((s, 0)), A((s, s)), A((0, s))
    assert abs(dist(P, R) - s * math.sqrt(2)) < TOL and abs(angle(P, Q, R) - 45) < 1e-9
    a.polygon([P, Q, R, S])
    a.polygon([P, Q, R], fill=tint("series1", 0.8))
    a.right_angle(Q, P, R)
    mark(a, P, Q, R, "series1", label=r"45^\circ")
    # The narrow angles at R and at A get their labels further out along the bisector, clear of both sides.
    mark(a, R, P, Q, "series1", r=12)
    a.label(R + 0.45 * A((math.cos(math.radians(247.5)), math.sin(math.radians(247.5)))), r"45^\circ",
            pos="center", color="series1")
    a.label(mid(P, Q), "s", pos="below")
    a.label(mid(Q, R), "s", pos="right")
    a.label(mid(P, R), r"s\sqrt2", pos="above left")
    # (b) B = (0, 0), D = (2s, 0), C the midpoint of BD, A above C; with s = 1.2
    s = 1.2
    B, D = A((0, 0)), A((2 * s, 0))
    C = mid(B, D)
    Aa = A((s, s * math.sqrt(3)))
    assert abs(dist(Aa, B) - 2 * s) < TOL and abs(dist(Aa, D) - 2 * s) < TOL
    assert abs(angle(Aa, B, C) - 30) < 1e-9 and abs(angle(B, Aa, C) - 60) < 1e-9
    assert abs(dist(Aa, C) - s * math.sqrt(3)) < TOL
    b.polygon([Aa, B, C], fill=tint("series1", 0.8))
    b.polygon([Aa, C, D], dash="dashed")
    b.right_angle(C, D, Aa)
    mark(b, Aa, B, C, "series1", r=16)
    b.label(Aa + 0.62 * A((math.cos(math.radians(255)), math.sin(math.radians(255)))), r"30^\circ",
            pos="center", color="series1")
    mark(b, B, C, Aa, "series1", label=r"60^\circ")
    b.point(Aa, "A", pos="above")
    b.point(B, "B", pos="below left")
    b.point(C, "C", pos="below")
    b.point(D, "D", pos="below right")
    b.label(mid(B, C), "s", pos="below")
    b.label(mid(C, D), "s", pos="below")
    b.label(mid(Aa, B), "2s", pos="above left")
    b.label(mid(Aa, C), r"s\sqrt3", pos="right")


ALT_PYT_DISTANCE = ("Axes x and y. P(x1, y1) is at the lower left, R(x2, y1) to its right, Q(x2, y2) straight above "
                    "R. Right triangle PRQ has a right-angle mark at R; PR is labelled absolute value of x2 minus "
                    "x1, RQ absolute value of y2 minus y1.")


@figure("s16-pyt-distance", size=(3.0, 2.1), alt=ALT_PYT_DISTANCE)
def distance(c):
    P, Q = A((1, 1)), A((5, 4))
    R = A((Q[0], P[1]))
    assert abs(dist(P, Q) ** 2 - ((Q[0] - P[0]) ** 2 + (Q[1] - P[1]) ** 2)) < TOL
    c.axes(0, 6, 0, 5, xticks=(), yticks=())
    c.polygon([P, R, Q], color="series1")
    c.right_angle(R, P, Q)
    c.point(P, "P(x_1, y_1)", pos="below")       # left of P it would cross the y axis
    c.point(Q, "Q(x_2, y_2)", pos="above")
    c.point(R, "R(x_2, y_1)", pos="below right")
    c.label(mid(P, R), "|x_2 - x_1|", pos="below")
    c.label(mid(R, Q), "|y_2 - y_1|", pos="right")


ALT_PYT_BOX = ("A box in perspective, hidden edges dashed. P is the front bottom left corner. The front bottom edge "
               "is a, the right bottom edge going back b, the front left upright c. R is the back bottom right "
               "corner, S just above it. Diagonal PR crosses the floor; PS goes through the box.")


@figure("s16-pyt-box", size=(2.6, 1.9), alt=ALT_PYT_BOX)
def box(c):
    la, lb, lc = 3.0, 2.0, 1.5

    def proj(p):
        x, y, z = p
        return A((x + 0.5 * y, z + 0.4 * y))

    V = {(i, j, k): A((i * la, j * lb, k * lc)) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    P3, R3, S3 = V[(0, 0, 0)], V[(1, 1, 0)], V[(1, 1, 1)]
    assert abs(float(np.linalg.norm(R3 - P3)) ** 2 - (la ** 2 + lb ** 2)) < TOL
    assert abs(float((S3 - R3) @ (R3 - P3))) < TOL
    assert abs(float(np.linalg.norm(S3 - P3)) ** 2 - (la ** 2 + lb ** 2 + lc ** 2)) < TOL
    hidden = {(0, 1, 0)}
    for u in V:
        for v in V:
            if u < v and sum(abs(p - q) for p, q in zip(u, v)) == 1:
                dash = "dashed" if u in hidden or v in hidden else "solid"
                c.segment(proj(V[u]), proj(V[v]), dash=dash, color="muted" if dash == "dashed" else "ink")
    P, R, S = proj(P3), proj(R3), proj(S3)
    c.segment(P, R, color="series1", width=1.2)
    c.segment(P, S, color="series2", width=1.2)
    c.point(P, "P", pos="below left")
    c.point(R, "R", pos="right")
    c.point(S, "S", pos="above right")
    c.label(proj((la / 2, 0, 0)), "a", pos="below")
    c.label(proj((la, lb / 2, 0)), "b", pos="below right")
    c.label(proj((0, 0, lc / 2)), "c", pos="left")
