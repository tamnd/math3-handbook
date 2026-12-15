"""D11, Chapter 10, fig:cgeo-diagonal. The two cases in the proof that every polygon has a diagonal.

In both panels v is the leftmost corner and u, w are its two neighbours. Left: no other corner lies in the triangle
uvw (shaded), and uw is a diagonal. Right: some corners lie in the triangle uvw. Among them x is the one farthest from
the line uw, and vx is a diagonal. The method: the program checks that both polygons are simple, that v is the
leftmost corner with an angle less than 180 degrees, which corners lie in the triangle uvw, that x is the farthest
one from uw, and that the drawn diagonal meets no side of the polygon except at its ends and has its midpoint inside.
"""

import itertools

from mhb.figlib import FULL, figure

LEFT = [(0.0, 1.0), (1.6, 0.0), (3.4, 0.6), (2.6, 1.4), (3.8, 2.6), (1.8, 2.4)]
RIGHT = [(0.0, 1.0), (3.6, -0.2), (2.4, 0.9), (3.0, 1.3), (1.4, 1.2), (3.8, 2.6), (2.2, 2.2), (3.0, 3.0)]


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def proper(p, q, r, s):
    return cross(p, q, r) * cross(p, q, s) < 0 and cross(r, s, p) * cross(r, s, q) < 0


def edges(poly):
    return list(zip(poly, poly[1:] + poly[:1]))


def simple(poly):
    n = len(poly)
    es = edges(poly)
    return not any(proper(*es[i], *es[j]) for i, j in itertools.combinations(range(n), 2) if j - i not in (1, n - 1))


def inside(p, poly):
    c = False
    for a, b in edges(poly):
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            c = not c
    return c


def in_tri(d, a, b, c):
    s = [cross(a, b, d), cross(b, c, d), cross(c, a, d)]
    return all(x > 0 for x in s) or all(x < 0 for x in s)


def diagonal(poly, p, q):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return inside(m, poly) and not any(proper(p, q, a, b) for a, b in edges(poly))


def setup(poly):
    assert simple(poly)
    v = min(poly)
    i = poly.index(v)
    u, w = poly[i - 1], poly[(i + 1) % len(poly)]
    assert cross(u, v, w) != 0
    inner = [d for d in poly if d not in (u, v, w) and in_tri(d, u, v, w)]
    return v, u, w, inner


V1, U1, W1, IN1 = setup(LEFT)
assert IN1 == [] and diagonal(LEFT, U1, W1)
V2, U2, W2, IN2 = setup(RIGHT)
assert len(IN2) >= 2
X2 = max(IN2, key=lambda d: abs(cross(U2, W2, d)))
assert diagonal(RIGHT, V2, X2) and not diagonal(RIGHT, U2, W2)

ALT = ("Two polygons. In each the leftmost corner v and its neighbours u and w form a shaded triangle. Left: the "
       "triangle holds no other corner, and the segment uw is drawn as a diagonal. Right: four corners of the polygon "
       "lie inside the triangle; the one farthest from uw is x, and the segment vx is drawn as a diagonal.")


@figure("d11-cgeo-diagonal", size=(FULL, 2.2), panels=2, alt=ALT)
def diag(left, right):
    for c, poly, (v, u, w), d in ((left, LEFT, (V1, U1, W1), (U1, W1)), (right, RIGHT, (V2, U2, W2), (V2, X2))):
        c.polygon([u, v, w, u], fill="light", color="light", width=0.3)
        c.polygon(poly + poly[:1], color="ink", width=1.1)
        c.segment(*d, color="accent", width=1.3)
        for p in poly:
            c.point(p, r=1.7)
        c.label(v, "v", pos="left")
        c.label(u, "u", pos="above")
        c.label(w, "w", pos="below")
    right.label(X2, "x", pos="above")
