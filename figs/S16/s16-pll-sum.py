"""S16, Chapter 3, fig:pll-playfair, fig:pll-angle-sum, fig:pll-exterior-angle, fig:pll-polygon, fig:pll-ssa,
fig:pll-zigzag and fig:pll-star.

fig:pll-playfair: a line l, a point P not on it, the one parallel m through P, and two other lines through P that
meet l.
fig:pll-angle-sum: the line through C parallel to AB makes the angles alpha and beta again at C.
fig:pll-exterior-angle: the exterior angle ACD is split by the parallel CE into alpha and beta.
fig:pll-polygon: (a) the diagonals from one vertex cut a hexagon into 4 triangles; (b) the exterior angles of a
pentagon, one at each vertex.
fig:pll-ssa: two triangles ABC and ABC' with the same AB, the same angle at A and BC = BC'.
fig:pll-zigzag: two parallel lines and a bend X between them; the angle at X is a + b.
fig:pll-star: a five-pointed star with the angles at its five tips marked.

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


ALT_PLL_PLAYFAIR = ("Two horizontal lines: l at the bottom, and m at the top, through the point P. Two grey lines "
                    "cross at P, one slanting down to the left and one down to the right, and each of them crosses "
                    "l.")


@figure("s16-pll-playfair", size=(3.2, 1.5), alt=ALT_PLL_PLAYFAIR)
def playfair(c):
    P = np.array((1.8, 1.2))
    c.segment((-0.3, 0), (4.0, 0))
    c.segment((-0.3, 1.2), (4.0, 1.2), color="accent")
    for slope in (0.75, -1.1):
        x0, x1 = 1.8 - 1.2 / slope - 0.25 * (1 if slope > 0 else -1), 1.8 + 0.3 / slope
        c.segment((x0, 1.2 + slope * (x0 - 1.8)), (x1, 1.2 + slope * (x1 - 1.8)), color="muted")
    c.point(P, "P", pos="above")
    c.label((4.0, 0), r"\ell", pos="right")
    c.label((4.0, 1.2), "m", pos="right")


ALT_PLL_ANGLE_SUM = ("Shaded triangle ABC, A at the bottom left, B bottom right, C at the top. The line DE through "
                     "C is horizontal, D on the left. Alpha is marked at A and at angle DCA, beta at B and at angle "
                     "ECB, and gamma at angle ACB, between them.")


@figure("s16-pll-angle-sum", size=(3.0, 1.6), alt=ALT_PLL_ANGLE_SUM)
def angle_sum(c):
    A, B, C = np.array((0.0, 0.0)), np.array((3.4, 0.0)), np.array((1.2, 1.6))
    D, E = C + np.array((-1.4, 0)), C + np.array((1.9, 0))
    c.region([A, B, C], color="accent", k=0.88)
    c.polygon([A, B, C])
    c.segment(D, E, color="muted")
    mark(c, A, B, C, label=r"\alpha", r=14, color="accent")
    mark(c, B, C, A, label=r"\beta", r=18)   # a narrow angle: a larger arc gives the label room
    mark(c, C, A, B, label=r"\gamma", r=11)
    mark(c, C, D, A, label=r"\alpha", r=14, color="accent")
    mark(c, C, B, E, label=r"\beta", r=18)
    for p, n, pos in ((A, "A", "below left"), (B, "B", "below right"), (C, "C", "above"), (D, "D", "left"),
                      (E, "E", "right")):
        c.point(p, n, pos=pos)
    check(abs(ang(A, B, C) - ang(C, D, A)) < 1e-9 and abs(ang(B, C, A) - ang(C, B, E)) < 1e-9, "alternate angles")


ALT_PLL_EXTERIOR_ANGLE = ("Triangle ABC, A at the top, B at the bottom left; BC runs on to D at the right. A ray CE "
                          "rises between CA and CD. Alpha is marked at A and at angle ACE; beta at B and at angle "
                          "ECD.")


@figure("s16-pll-exterior-angle", size=(3.0, 1.6), alt=ALT_PLL_EXTERIOR_ANGLE)
def exterior_angle(c):
    A, B, C = np.array((0.9, 1.5)), np.array((0.0, 0.0)), np.array((2.4, 0.0))
    D = np.array((3.6, 0.0))
    E = C + 0.75 * (A - B)
    c.polygon([A, B, C])
    c.segment(C, D)
    c.segment(C, E, color="muted")
    mark(c, A, B, C, label=r"\alpha", r=12, color="accent")
    mark(c, B, C, A, label=r"\beta", r=14)
    mark(c, C, A, E, label=r"\alpha", r=13, color="accent")
    mark(c, C, E, D, label=r"\beta", r=17)
    for p, n, pos in ((A, "A", "above"), (B, "B", "below left"), (C, "C", "below"), (D, "D", "below"),
                      (E, "E", "right")):
        c.point(p, n, pos=pos)
    check(abs(ang(C, A, D) - ang(A, B, C) - ang(B, C, A)) < 1e-9, "exterior angle = alpha + beta")


ALT_PLL_POLYGON = ("(a) 4 triangles in a hexagon: three diagonals from the bottom left corner of a convex hexagon, "
                   "the 4 triangles in alternating shades. (b) the exterior angles: a convex pentagon with each "
                   "side extended a little past one end, all the same way round, and a shaded arc at each of the 5 "
                   "corners.")


@figure("s16-pll-polygon", size=(4.6, 1.9), panels=2, alt=ALT_PLL_POLYGON)
def polygon(a, b):
    H = [np.array(p) for p in ((0.0, 0.0), (1.6, -0.3), (2.6, 0.6), (2.4, 1.7), (1.1, 2.1), (-0.2, 1.2))]
    for i in range(1, 5):
        a.region([H[0], H[i], H[i + 1]], color="accent", k=0.92 - 0.08 * (i % 2))
    a.polygon(H)
    for i in (2, 3, 4):
        a.segment(H[0], H[i], color="muted")
    for i, p in enumerate(H):
        a.point(p)
    a.caption = "4 triangles in a hexagon"
    Pn = [np.array(p) for p in ((0.0, 0.0), (1.8, 0.0), (2.4, 1.3), (1.1, 2.1), (-0.3, 1.2))]
    b.polygon(Pn)
    n = len(Pn)
    for i in range(n):
        p, q = Pn[i], Pn[(i + 1) % n]
        r = q + 0.45 * (q - p) / np.linalg.norm(q - p)
        b.segment(q, r, color="muted")
        mark(b, q, r, Pn[(i + 2) % n], r=10, color="accent", fill=True)
    b.caption = "the exterior angles"
    tot = sum(180 - ang(Pn[i], Pn[i - 1], Pn[(i + 1) % n]) for i in range(n))
    check(abs(tot - 360) < 1e-9, "exterior angles add to 360")


ALT_PLL_SSA = ("A horizontal ray from A to the right. A segment rises from A to B, and an arc marks the angle at A. "
               "A dashed circle about B crosses the ray at two points, C and C prime. BC and BC prime carry one "
               "tick each.")


@figure("s16-pll-ssa", size=(3.0, 1.6), alt=ALT_PLL_SSA)
def ssa(c):
    A, B = np.array((0.0, 0.0)), np.array((2.0, 1.3))
    u = np.array((1.0, 0.0))
    r = 1.5
    # the points of the ray A + t u at the distance r from B
    t = [B[0] + s * math.sqrt(r * r - B[1] ** 2) for s in (-1, 1)]
    C1, C2 = A + t[0] * u, A + t[1] * u
    c.circle(B, r, color="muted", dash="dashed")
    c.segment(A, A + 3.5 * u)
    c.segment(A, B)
    c.segment(B, C1, color="accent")
    c.segment(B, C2, color="accent")
    c.equal_marks(B, C1, 1)
    c.equal_marks(B, C2, 1)
    mark(c, A, A + u, B, r=16)
    for p, n, pos in ((A, "A", "below left"), (B, "B", "above"), (C1, "C", "below"), (C2, "C'", "below")):
        c.point(p, n, pos=pos)
    check(abs(np.linalg.norm(C1 - B) - r) < 1e-9 and abs(np.linalg.norm(C2 - B) - r) < 1e-9, "BC = BC'")


ALT_PLL_ZIGZAG = ("Two horizontal parallel lines, U on the top one, V on the bottom one. Segments go from U down to "
                  "X, between the lines on the right, and from X down to V. Angle a is marked at U and angle b at "
                  "V, each against its line; the angle at X is marked x.")


@figure("s16-pll-zigzag", size=(2.4, 1.5), alt=ALT_PLL_ZIGZAG)
def zigzag(c):
    U, V = np.array((0.4, 1.4)), np.array((0.9, 0.0))
    X = np.array((2.0, 0.75))
    c.segment((-0.3, 1.4), (3.0, 1.4))
    c.segment((-0.3, 0.0), (3.0, 0.0))
    c.polyline([U, X, V], color="accent")
    mark(c, U, (3.0, 1.4), X, label="a", r=14)
    mark(c, V, (3.0, 0.0), X, label="b", r=14)
    mark(c, X, U, V, label="x", r=12, color="accent")
    for p, n, pos in ((U, "U", "above"), (V, "V", "below"), (X, "X", "right")):
        c.point(p, n, pos=pos)
    check(abs(ang(X, U, V) - ang(U, (3.0, 1.4), X) - ang(V, (3.0, 0.0), X)) < 1e-9, "x = a + b")


ALT_PLL_STAR = ("A five-pointed star of five crossing segments. Its tips are A at the top, E at the right, D at the "
                "bottom right, C at the bottom left and B at the left. A small shaded arc marks the angle at each "
                "tip.")


@figure("s16-pll-star", size=(2.0, 1.9), alt=ALT_PLL_STAR)
def star(c):
    pts = [np.array((math.cos(math.radians(90 + 72 * k + d)), math.sin(math.radians(90 + 72 * k + d)))) * s
           for k, d, s in ((0, 0, 1.0), (1, 8, 0.9), (2, -5, 1.05), (3, 6, 0.95), (4, -4, 1.0))]
    order = [0, 2, 4, 1, 3]
    c.polygon([pts[i] for i in order])
    for i in range(5):
        p = pts[order[i]]
        mark(c, p, pts[order[i - 1]], pts[order[(i + 1) % 5]], r=11, color="accent", fill=True)
    for k, n in enumerate("ABCDE"):
        c.point(pts[k], n, pos=90 + 72 * k)
    tot = sum(ang(pts[order[i]], pts[order[i - 1]], pts[order[(i + 1) % 5]]) for i in range(5))
    check(abs(tot - 180) < 1e-9, "the tips add to 180")
