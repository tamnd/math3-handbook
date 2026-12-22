"""S16, Chapter 3, fig:pll-opening, fig:pll-exterior-proof, fig:pll-angle-names, fig:pll-alternate-proof and
fig:pll-perpendicular.

fig:pll-opening: the triangle of three mountain tops, Brocken, Hohenhagen and Inselsberg, that Gauss measured, with
the three angles marked.
fig:pll-exterior-proof: Euclid's proof of the exterior angle inequality: M is the midpoint of AC, E is on the ray BM
with ME = BM, and the angle at A equals the angle ACE.
fig:pll-angle-names: a transversal t across two lines l and m: (a) a pair of alternate angles, (b) a pair of
corresponding angles.
fig:pll-alternate-proof: if l and m met at R, the triangle PQR would have an exterior angle at Q equal to a remote
interior angle at P.
fig:pll-perpendicular: the perpendicular from P to l: Q on the other side with AQ = AP and equal angles at A.

Method: the points are computed in the plane; check() tests the facts that the captions state.
"""
import math

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import intersect_lines, orient


def mark(c, v, a, b, **kw):
    """The angle mark at v between the rays toward a and b, whichever way is less than 180 degrees."""
    if orient(v, a, b) > 0:
        c.angle(v, a, b, **kw)
    else:
        c.angle(v, b, a, **kw)


def ang(v, a, b) -> float:
    u, w = np.subtract(a, v), np.subtract(b, v)
    return math.degrees(math.acos(np.dot(u, w) / np.linalg.norm(u) / np.linalg.norm(w)))


def check(ok: bool, what: str):
    if not ok:
        raise AssertionError(what)


# km east and north of a point south-west of Hohenhagen, from the latitude and longitude of the three tops
TOPS = {"Hohenhagen": (0.0, 70.7), "Brocken": (51.4, 105.5), "Inselsberg": (40.6, 0.0)}


ALT_PLL_OPENING = ("A long, narrow shaded triangle with a mountain name at each corner: Brocken at the top right, "
                   "Hohenhagen at the left, Inselsberg at the bottom. An arc marks each of the three angles; the "
                   "one at Hohenhagen is the widest.")


@figure("s16-pll-opening", size=(2.6, 2.2), alt=ALT_PLL_OPENING)
def opening(c):
    H, B, I = (np.array(TOPS[k]) for k in ("Hohenhagen", "Brocken", "Inselsberg"))
    c.region([H, B, I], color="accent", k=0.88)
    c.polygon([H, B, I], color="accent")
    for p, name, pos in ((H, "Hohenhagen", "left"), (B, "Brocken", "above"), (I, "Inselsberg", "below")):
        c.point(p)
        c.text(p, name, pos=pos)
    mark(c, H, B, I, r=14)
    mark(c, B, H, I, r=14)
    mark(c, I, H, B, r=16)
    check(abs(ang(H, B, I) + ang(B, H, I) + ang(I, H, B) - 180) < 1e-9, "the angles of a plane triangle")


ALT_PLL_EXTERIOR_PROOF = ("Triangle ABC, A at the top, B at the bottom left; BC runs on to D at the right. M is on "
                          "AC, one tick on AM and MC. Segment BM goes on to E at the top right, two ticks on BM and "
                          "ME. Segment CE. Angle BAC and angle ACE are shaded; a plain arc marks angle ACD.")


@figure("s16-pll-exterior-proof", size=(3.2, 1.9), alt=ALT_PLL_EXTERIOR_PROOF)
def exterior_proof(c):
    B, C, D, A = (np.array(p) for p in ((0.0, 0.0), (3.0, 0.0), (4.4, 0.0), (1.0, 2.0)))
    M = (A + C) / 2
    E = M + (M - B)
    c.polygon([A, B, C], color="ink")
    c.segment(C, D)
    c.segment(B, E, color="muted")
    c.segment(C, E, color="accent")
    c.equal_marks(A, M, 1)
    c.equal_marks(M, C, 1)
    c.equal_marks(B, M, 2)
    c.equal_marks(M, E, 2)
    mark(c, A, B, C, color="accent", fill=True, r=12)
    mark(c, C, A, E, color="accent", fill=True, r=12)
    mark(c, C, E, D, r=17)
    for p, n, pos in ((A, "A", "above left"), (B, "B", "below left"), (C, "C", "below"), (D, "D", "below"),
                      (M, "M", "above"), (E, "E", "above right")):
        c.point(p, n, pos=pos)
    check(abs(ang(A, B, C) - ang(C, A, E)) < 1e-9, "angle BAC = angle ACE")
    check(abs(ang(C, A, E) + ang(C, E, D) - ang(C, A, D)) < 1e-9, "E is inside the angle ACD")
    check(ang(C, A, D) > ang(C, A, E), "the exterior angle is larger")


def two_lines():
    P0, Q0 = np.array((0.9, -0.5)), np.array((2.5, 2.3))
    l = (np.array((-0.4, 0.0)), np.array((4.0, 0.0)))
    m = (np.array((-0.4, 1.35)), np.array((4.0, 1.75)))
    P = intersect_lines(l[0], l[1] - l[0], P0, Q0 - P0)
    Q = intersect_lines(m[0], m[1] - m[0], P0, Q0 - P0)
    return P0, Q0, l, m, P, Q


ALT_PLL_ANGLE_NAMES = ("Two panels, each with a horizontal line l, a line m above it, tilted slightly, and a "
                       "transversal t crossing l at P and m at Q. At P, the angle above l on the right of t is "
                       "shaded. At Q, (a) the angle below m on the left of t, (b) the angle above m on the right of "
                       "t.")


@figure("s16-pll-angle-names", size=(4.8, 1.75), panels=2, alt=ALT_PLL_ANGLE_NAMES)
def angle_names(a, b):
    for cv, kind in ((a, "alternate"), (b, "corresponding")):
        P0, Q0, l, m, P, Q = two_lines()
        cv.segment(*l)
        cv.segment(*m)
        cv.segment(P0, Q0, color="muted")
        cv.label(l[1], r"\ell", pos="right")
        cv.label(m[1], "m", pos="right")
        cv.label(Q0, "t", pos="above")
        cv.point(P, "P", pos="below right")
        cv.point(Q, "Q", pos="above left")
        if kind == "alternate":
            mark(cv, P, l[1], Q, color="accent", fill=True, r=12)
            mark(cv, Q, m[0], P, color="accent", fill=True, r=12)
            cv.caption = "alternate angles"
        else:
            mark(cv, P, l[1], Q, color="accent", fill=True, r=12)
            mark(cv, Q, m[1], Q0, color="accent", fill=True, r=12)
            cv.caption = "corresponding angles"


ALT_PLL_ALTERNATE_PROOF = ("Lines m and l meet at R at the far right; m passes through S at the top left and Q, and "
                           "l through P, lower down. A transversal joins P and Q, and triangle PQR is shaded. "
                           "Shaded arcs mark angle SQP, outside the triangle, and angle QPR, inside it.")


@figure("s16-pll-alternate-proof", size=(3.0, 1.55), alt=ALT_PLL_ALTERNATE_PROOF)
def alternate_proof(c):
    P, Q, R = np.array((0.0, 0.0)), np.array((0.5, 1.5)), np.array((4.0, 0.55))
    S = Q + 0.35 * (Q - R)
    L0 = P + 0.25 * (P - R)
    T0, T1 = P + 0.3 * (P - Q), Q + 0.3 * (Q - P)
    c.segment(L0, R)
    c.segment(S, R)
    c.segment(T0, T1, color="muted")
    c.region([P, Q, R], color="accent", k=0.88)
    mark(c, P, R, Q, color="accent", fill=True, r=13)
    mark(c, Q, S, P, color="accent", fill=True, r=13)
    for p, n, pos in ((P, "P", "below left"), (Q, "Q", 118), (R, "R", "right"), (S, "S", "above left")):
        c.point(p, n, pos=pos)
    c.label(P + 0.75 * (R - P), r"\ell", pos="below")
    c.label(Q + 0.75 * (R - Q), "m", pos="above")
    check(ang(Q, S, P) > ang(P, R, Q), "the exterior angle at Q is larger than the angle at P")


ALT_PLL_PERPENDICULAR = ("A horizontal line l with A, F and B from left to right. P is above F and Q below; segment "
                         "PQ crosses l at F at a right angle. AP and AQ have one tick each, and equal arcs mark "
                         "angle PAB and angle QAB.")


@figure("s16-pll-perpendicular", size=(2.6, 1.9), alt=ALT_PLL_PERPENDICULAR)
def perpendicular(c):
    A, B = np.array((0.0, 0.0)), np.array((3.0, 0.0))
    P = np.array((1.6, 1.3))
    Q = np.array((1.6, -1.3))
    F = np.array((1.6, 0.0))
    c.segment((-0.5, 0), (3.3, 0))
    c.segment(A, P, color="muted")
    c.segment(A, Q, color="muted")
    c.segment(P, Q, color="accent")
    c.equal_marks(A, P, 1)
    c.equal_marks(A, Q, 1)
    mark(c, A, B, P, r=16)
    mark(c, A, B, Q, r=19)
    c.right_angle(F, B, P)
    for p, n, pos in ((A, "A", "below left"), (B, "B", "below"), (P, "P", "above"), (Q, "Q", "below"),
                      (F, "F", "below right")):
        c.point(p, n, pos=pos)
    c.label((3.3, 0), r"\ell", pos="right")
    check(abs(ang(A, B, P) - ang(A, B, Q)) < 1e-9 and abs(np.linalg.norm(P - A) - np.linalg.norm(Q - A)) < 1e-9,
          "SAS data")
