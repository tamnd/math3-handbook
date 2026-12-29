"""G26, Chapter 5, fig:brmk-hexagon. A triangle T, its difference body T - T and the overlaps T meet T + x.

T = conv{0, e1, e2}. T - T is the hexagon with corners +-(1, 0), +-(0, 1), +-(1, -1), of area 3 = 6 area(T). For x in
T - T the overlap T meet (T + x) is the triangle x^+ + (1 - phi(x)) T, where x^+ is the positive part of x and
phi(x) = max(sum of positive parts, sum of negative parts) is the least s >= 0 with x in s(T - T). The program checks
this for a grid of vectors x by clipping polygons, and draws the dilates (1/3)(T - T) and (2/3)(T - T), on whose
boundaries the overlap area is constant.
"""

import math

from mhb.figlib import FULL, figure

T = [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)]
H = [(1.0, 0.0), (1.0, -1.0), (0.0, -1.0), (-1.0, 0.0), (-1.0, 1.0), (0.0, 1.0)]
H = H[::-1] if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(H, H[1:] + H[:1])) < 0 else H


def area(pts):
    return 0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])))


def clip(poly, a, b, c):
    """The part of the polygon with a x + b y <= c."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        fp, fq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if fp <= 0:
            out.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def overlap(x):
    """T meet (T + x): T cut by x1 <= y1, x2 <= y2 and y1 + y2 <= 1 + x1 + x2."""
    P = clip(T, -1.0, 0.0, -x[0])
    P = clip(P, 0.0, -1.0, -x[1]) if P else P
    P = clip(P, 1.0, 1.0, 1 + x[0] + x[1]) if P else P
    return P


def phi(x):
    pos = max(x[0], 0) + max(x[1], 0)
    neg = max(-x[0], 0) + max(-x[1], 0)
    return max(pos, neg)


assert math.isclose(area(H), 6 * area(T))
for i in range(-10, 11):
    for j in range(-10, 11):
        x = (i / 10, j / 10)
        P = overlap(x)
        want = (1 - phi(x)) ** 2 * area(T) if phi(x) <= 1 else 0.0
        assert math.isclose(area(P) if len(P) >= 3 else 0.0, want, abs_tol=1e-12)
X = (0.3, -0.15)
OV = overlap(X)
assert math.isclose(area(OV), (1 - phi(X)) ** 2 * area(T))

ALT = ("Two panels. Left: a right triangle T with corners at the origin and on the two axes, inside the hexagon "
       "T minus T, with two smaller dashed hexagons at one third and two thirds of the size. Right: the triangle T and "
       "a translate of it, which overlap in a smaller triangle of the same shape.")


@figure("g26-brmk-hexagon", size=(FULL, 2.4), panels=2, cols=2, share=False, alt=ALT)
def hexfig(a, b):
    a.view(-1.3, 1.3, -1.2, 1.2)
    a.region(H, color="light", edge="ink")
    for s in (1 / 3, 2 / 3):
        a.polygon([(s * x, s * y) for x, y in H], color="muted", dash="dashed")
    a.region(T, color="accent", edge="accent")
    a.label((0.3, 0.28), "T", pos="center")
    a.label((-0.75, -0.55), "T - T", pos="center")
    b.view(-0.3, 1.6, -0.45, 1.2)
    b.region(T, color="light", edge="ink")
    b.polygon([(p[0] + X[0], p[1] + X[1]) for p in T], color="ink", dash="dashed")
    b.region(OV, color="accent", edge="accent")
    b.label((0.0, 0.5), "T", pos="left")
    b.label((1.3, -0.15), "T + x", pos="right")
