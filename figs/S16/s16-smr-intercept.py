"""S16, Chapter 6, fig:smr-opening, fig:smr-intercept, fig:smr-third-ratio, fig:smr-converse-fail and fig:smr-divide.

fig:smr-opening: Thales and the pyramid: the pyramid of height H throws a shadow, and a stick of height h throws a
shadow at the same time; the sun's rays are parallel.
fig:smr-intercept: (a) a triangle ABC with DE parallel to BC; (b) the triangles BDE and CDE of the proof by areas,
which have the same base DE and equal heights.
fig:smr-third-ratio: the line through E parallel to AB meets BC at F, and BDEF is a parallelogram, so BF = DE.
fig:smr-converse-fail: AD/AB = DE/BC holds for two points E and E' on AC, and only DE is parallel to BC.
fig:smr-divide: a segment AB cut into 5 equal parts by parallel lines from equal steps on a second ray.

Method: the points are computed in the plane; check() tests the ratios and the parallels that the captions state.
"""
import math

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import intersect_lines, orient


def check(ok: bool, what: str):
    if not ok:
        raise AssertionError(what)


def cross(u, v) -> float:
    return u[0] * v[1] - u[1] * v[0]


def parallel(p, q, r, s) -> bool:
    return abs(cross(np.subtract(q, p), np.subtract(s, r))) < 1e-9


def dist(p, q) -> float:
    return float(np.linalg.norm(np.subtract(q, p)))


def mark(c, v, a, b, **kw):
    """The angle mark at v between the rays toward a and b, whichever way is less than 180 degrees."""
    if orient(v, a, b) > 0:
        c.angle(v, a, b, **kw)
    else:
        c.angle(v, b, a, **kw)


ALT_SMR_OPENING = ("A ground line at the bottom. Left: a shaded pyramid, side view, with a dotted height H to the "
                   "middle of its base; a dashed sun ray from its top to the ground, and a brace for shadow L from "
                   "the base middle to there. Right: an upright stick h, its dashed ray, and a brace for its shadow "
                   "l.")


@figure("s16-smr-opening", size=(4.4, 1.6), alt=ALT_SMR_OPENING)
def opening(c):
    # the pyramid: apex over the centre of a base of width 3; the shadow tip S on the ground
    base_l, base_r, H = np.array((0.0, 0.0)), np.array((3.0, 0.0)), 2.0
    apex = np.array((1.5, H))
    ray = np.array((1.6, -1.0))                       # the direction of the sun's rays (down to the right)
    S = apex + (H / -ray[1]) * ray                    # where the ray through the apex meets the ground
    foot = np.array((1.5, 0.0))
    c.region([base_l, base_r, apex], color="series3", k=0.8)
    c.polygon([base_l, base_r, apex])
    c.segment(apex, S, color="series2", dash="dashed")
    c.segment(foot, apex, color="muted", dash="dotted")
    c.segment((-0.3, 0), (S[0] + 2.6, 0), color="ink")
    c.brace(S, foot, r"\text{shadow } L", amplitude=4)
    c.label((1.5, 1.0), "H", pos="right")
    # the stick of height h, its shadow tip s
    h = 0.8
    x0 = S[0] + 0.9
    top = np.array((x0, h))
    s = top + (h / -ray[1]) * ray
    c.segment((x0, 0), top, color="series1", width=2.0)
    c.segment(top, s, color="series2", dash="dashed")
    c.label((x0, h / 2), "h", pos="left")
    c.brace(s, (x0, 0), r"\ell", amplitude=4)
    check(abs(H / dist(foot, S) - h / dist((x0, 0), s)) < 1e-9, "H : L = h : l")


ALT_SMR_INTERCEPT = ("Triangle ABC twice, A at the top, B bottom left, C bottom right, D on AB, E on AC. (a) a "
                     "parallel cut: segment DE, level with BC. (b) two triangles on one base: segments BE and CD "
                     "cross; triangles BDE and CDE overlap, shaded in two colours, on the base DE.")


@figure("s16-smr-intercept", size=(4.2, 1.7), panels=2, alt=ALT_SMR_INTERCEPT)
def intercept(a, b):
    A, B, C = np.array((1.0, 2.2)), np.array((0.0, 0.0)), np.array((3.2, 0.0))
    t = 0.4
    D, E = A + t * (B - A), A + t * (C - A)
    check(parallel(D, E, B, C), "DE parallel to BC")
    check(abs(dist(A, D) / dist(A, B) - dist(A, E) / dist(A, C)) < 1e-9, "AD/AB = AE/AC")
    for cv in (a, b):
        cv.polygon([A, B, C])
        cv.segment(D, E, color="series2")
    b.region([B, D, E], color="series1", k=0.75)
    b.region([C, D, E], color="series3", k=0.75)
    b.segment(B, E, color="muted")
    b.segment(C, D, color="muted")
    for cv in (a, b):
        for p, n, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (D, "D", "left"),
                          (E, "E", "right")):
            cv.point(p, n, pos=pos)
    a.caption = "a parallel cut"
    b.caption = "two triangles on one base"


ALT_SMR_THIRD_RATIO = ("Triangle ABC, A at the top, B at the bottom left, C at the bottom right. D is on AB, E on "
                       "AC and F on BC. Segments join D to E, level with BC, and E to F, slanting the same way as "
                       "AB.")


@figure("s16-smr-third-ratio", size=(2.6, 1.6), alt=ALT_SMR_THIRD_RATIO)
def third_ratio(c):
    A, B, C = np.array((1.0, 2.2)), np.array((0.0, 0.0)), np.array((3.2, 0.0))
    t = 0.4
    D, E = A + t * (B - A), A + t * (C - A)
    F = intersect_lines(E, A - B, B, C - B)
    check(abs(dist(B, F) - dist(D, E)) < 1e-9, "BF = DE")
    c.polygon([A, B, C])
    c.segment(D, E, color="series2")
    c.segment(E, F, color="series2")
    for p, n, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (D, "D", "left"),
                      (E, "E", "right"), (F, "F", "below")):
        c.point(p, n, pos=pos)


ALT_SMR_CONVERSE_FAIL = ("Triangle ABC: A at the top right, B bottom left, C bottom right. D is on AB; E and E "
                         "prime are on AC, E prime higher. Segment DE is level with BC; the dashed segment DE prime "
                         "slopes up. DE and DE prime have one tick each.")


@figure("s16-smr-converse-fail", size=(2.8, 1.7), alt=ALT_SMR_CONVERSE_FAIL)
def converse_fail(c):
    A, B, C = np.array((2.6, 2.4)), np.array((0.0, 0.0)), np.array((3.0, 0.0))
    t = 0.55
    D, E = A + t * (B - A), A + t * (C - A)
    # the second point E2 on the segment AC with DE2 = DE: the circle about D through E meets AC again
    u = (C - A) / dist(A, C)
    w = D - A
    proj = float(np.dot(w, u))
    s1 = dist(A, E)
    s2 = 2 * proj - s1
    E2 = A + s2 * u
    check(0 < s2 < dist(A, C) and abs(dist(D, E2) - dist(D, E)) < 1e-9, "DE' = DE with E' on AC")
    check(abs(dist(A, D) / dist(A, B) - dist(D, E2) / dist(B, C)) < 1e-9, "AD/AB = DE'/BC")
    check(not parallel(D, E2, B, C), "DE' is not parallel to BC")
    c.polygon([A, B, C])
    c.segment(D, E, color="series1")
    c.segment(D, E2, color="series2", dash="dashed")
    c.equal_marks(D, E, 1)
    c.equal_marks(D, E2, 1)
    for p, n, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (D, "D", "left"),
                      (E, "E", "right"), (E2, "E'", "right")):
        c.point(p, n, pos=pos)


ALT_SMR_DIVIDE = ("A horizontal segment AB. A ray rises from A to the right with five evenly spaced points, P1 to "
                  "P5. Segment P5B is solid; dashed segments from P1, P2, P3 and P4, in the same direction, meet AB "
                  "at four points; the second from A is X.")


@figure("s16-smr-divide", size=(3.4, 1.5), alt=ALT_SMR_DIVIDE)
def divide(c):
    A, B = np.array((0.0, 0.0)), np.array((4.0, 0.0))
    d = np.array((0.62, 0.42))                       # one step on the second ray from A
    P = [A + k * d for k in range(6)]
    c.segment(A, B)
    c.segment(A, P[5] + 0.4 * d, color="muted")
    for k in range(1, 6):
        q = intersect_lines(P[k], B - P[5], A, B - A)
        c.segment(P[k], q, color="series2" if k == 5 else "series1", dash="solid" if k == 5 else "dashed")
        c.point(P[k], f"P_{k}", pos="above left")
        c.point(q)
        check(abs(q[0] - 4.0 * k / 5) < 1e-9, "equal parts")
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="below right")
    c.label((4.0 * 2 / 5, 0), "X", pos="below")
