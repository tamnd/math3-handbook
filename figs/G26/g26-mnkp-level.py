"""G26, Chapter 11, fig:mnkp-level. The problem of maximum of section 11.4 for the pentagon of ex:mnkp-pentagon.

The normals are u_1, ..., u_5 of the example and the lengths are a = (3, sqrt 5, 2 sqrt 2, sqrt 5, 3). With
h_1 = h_5 = 0 the polygon P(h) = {x : <x, u_i> <= h_i} lies in the quadrant x, y >= 0, and the set A becomes the
triangle a_2 h_2 + a_3 h_3 + a_4 h_4 = 1, h >= 0. Panel (a) draws this triangle with the weights t_i = a_i h_i as
barycentric coordinates, the level curves V = c V* for c = 0.2, 0.4, 0.6, 0.8, and the maximum as a dot. Panel (b)
draws P(h) for three points of the triangle; the largest is P(h*) = P/24.

The program clips the quadrant by the three half-planes to get P(h) and its area V(h). It checks that the support
numbers of the pentagon give sum a_i h_i = 24 = 2 area, so h* = h_P / 24 with t* = (1/4, 1/2, 1/4) and
V* = 12/576 = 1/48; that V is less than V* at the other points of a fine grid; and that the edges of P(h*) have
the lengths f(h*) = a/24 = lambda a with lambda = 2 V*. The level curves are traced on rays from t*, where V
decreases since the square root of V is concave on the triangle; the program checks the decrease on twelve rays.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

s5, s2 = math.sqrt(5), math.sqrt(2)
U = [np.array(u) for u in [(0, -1), (2 / s5, -1 / s5), (1 / s2, 1 / s2), (-1 / s5, 2 / s5), (-1, 0)]]
A = np.array([3, s5, 2 * s2, s5, 3])
PENT = [np.array(p, float) for p in [(0, 0), (3, 0), (4, 2), (2, 4), (0, 3)]]
assert np.allclose(sum(a * u for a, u in zip(A, U)), 0.0)


def clip(poly, u, h):
    """The part of the polygon with <x, u> <= h (Sutherland and Hodgman)."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        sp, sq = np.dot(p, u) - h, np.dot(q, u) - h
        if sp <= 0:
            out.append(p)
        if sp * sq < 0:
            out.append(p + (q - p) * sp / (sp - sq))
    return out


def area(poly):
    if len(poly) < 3:
        return 0.0
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))


def P(t):
    """P(h) with h_1 = h_5 = 0 and h_i = t_i / a_i for i = 2, 3, 4 (t = (t2, t3, t4), sum 1)."""
    poly = [np.array(p, float) for p in [(0, 0), (2, 0), (2, 2), (0, 2)]]
    for i, ti in zip((1, 2, 3), t):
        poly = clip(poly, U[i], ti / A[i])
    return poly


def V(t):
    return area(P(t))


HP = [max(float(np.dot(p, u)) for p in PENT) for u in U]
assert abs(HP[0]) < 1e-12 and abs(HP[4]) < 1e-12
assert abs(sum(a * h for a, h in zip(A, HP)) - 24.0) < 1e-12
TSTAR = np.array([A[i] * HP[i] / 24 for i in (1, 2, 3)])
assert np.allclose(TSTAR, (0.25, 0.5, 0.25))
VSTAR = V(TSTAR)
assert abs(VSTAR - 1 / 48) < 1e-12
assert np.allclose(sorted(map(tuple, np.round(P(TSTAR), 12))), sorted(map(tuple, np.round([p / 24 for p in PENT], 12))))

# the edge lengths of P(h*) are f(h*) = a / 24 = lambda a with lambda = 2 V*
star = P(TSTAR)
lengths = sorted(float(np.linalg.norm(star[(i + 1) % len(star)] - star[i])) for i in range(len(star)))
assert np.allclose(lengths, sorted(A / 24)) and abs(2 * VSTAR - 1 / 24) < 1e-12

M = 60
for i in range(M + 1):
    for j in range(M + 1 - i):
        t = np.array([i, j, M - i - j]) / M
        if np.linalg.norm(t - TSTAR) > 1e-9:
            assert V(t) < VSTAR - 1e-15

# the triangle in the page: corners for t = e_2, e_3, e_4
CORN = [np.array((-1.0, 0.0)), np.array((0.0, math.sqrt(3))), np.array((1.0, 0.0))]


def page(t):
    return t[0] * CORN[0] + t[1] * CORN[1] + t[2] * CORN[2]


def rmax(d):
    """The largest r with TSTAR + r d in the triangle, for a direction d with sum 0."""
    return min((-TSTAR[k] / d[k] for k in range(3) if d[k] < -1e-15), default=math.inf)


LEVELS = (0.2, 0.4, 0.6, 0.8)
NRAY = 360
CURVES = []
for c in LEVELS:
    pieces, cur = [], []
    for k in range(NRAY + 1):
        th = 2 * math.pi * k / NRAY
        # a direction in the plane sum t = 0, of unit length in the page
        e1, e2 = np.array((1.0, -1.0, 0.0)), np.array((1.0, 1.0, -2.0))
        d = math.cos(th) * e1 / np.linalg.norm(page(e1) - page(np.zeros(3))) \
            + math.sin(th) * e2 / np.linalg.norm(page(e2) - page(np.zeros(3)))
        r1 = rmax(d)
        if V(TSTAR + r1 * d) > c * VSTAR:
            if len(cur) > 1:
                pieces.append(cur)
            cur = []
            continue
        lo, hi = 0.0, r1
        for _ in range(60):
            mid = (lo + hi) / 2
            if V(TSTAR + mid * d) > c * VSTAR:
                lo = mid
            else:
                hi = mid
        cur.append(tuple(page(TSTAR + lo * d)))
    if len(cur) > 1:
        pieces.append(cur)
    CURVES.append(pieces)
# along each ray V decreases: check on twelve rays
for k in range(12):
    th = 2 * math.pi * k / 12
    d = np.array((math.cos(th), math.sin(th), -math.cos(th) - math.sin(th)))
    rs = np.linspace(0, rmax(d), 40)
    vs = [V(TSTAR + r * d) for r in rs]
    assert all(x >= y - 1e-15 for x, y in zip(vs, vs[1:]))

OTHERS = [np.array((0.55, 0.3, 0.15)), np.array((0.15, 0.35, 0.5))]
assert all(0 < V(t) < VSTAR for t in OTHERS)

ALT = ("Two panels. Left: a triangle with the corners named a 2 h 2 = 1, a 3 h 3 = 1 and a 4 h 4 = 1. Inside are level "
       "curves around a dot named h star at half the height of the triangle: two closed curves, and two outer ones "
       "that the sides cut into an arc near the top and an arc near the base. Two hollow dots mark two other points. Right: three polygons with "
       "a common corner at the origin and edges along the two axes. The largest, shaded, is P of h star, a small "
       "copy of the pentagon; the two others are drawn as outlines inside the same quadrant.")


@figure("g26-mnkp-level", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def levelfig(a, b):
    a.view(-1.5, 1.5, -0.35, 1.95)
    a.region([tuple(p) for p in CORN], color="accent", k=0.92, edge="ink")
    for pieces in CURVES:
        for pc in pieces:
            a.curve(pc, color="accent", width=0.8)
    a.label(tuple(CORN[0]), r"a_2 h_2 = 1", pos="below", size="footnotesize")
    a.label(tuple(CORN[1]), r"a_3 h_3 = 1", pos="above", size="footnotesize")
    a.label(tuple(CORN[2]), r"a_4 h_4 = 1", pos="below", size="footnotesize")
    a.point(tuple(page(TSTAR)), r"h^*", pos="right")
    for t in OTHERS:
        a.point(tuple(page(t)), hollow=True)
    b.view(-0.04, 0.26, -0.04, 0.26)
    b.region([tuple(p) for p in P(TSTAR)], color="accent", k=0.75, edge="accent")
    for t in OTHERS:
        b.polygon([tuple(p) for p in P(t)], color="ink", width=0.7)
    b.label((0.115, 0.095), r"P(h^*)", pos="center", size="footnotesize")
    b.point((0.0, 0.0), "0", pos="below left")
