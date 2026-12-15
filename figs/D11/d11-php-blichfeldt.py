"""D11, Chapter 5, fig:php-blichfeldt. Blichfeldt's lemma: a region of area more than 1, cut by the unit grid and
stacked in one unit square.

The region is an ellipse with centre (1.35, 0.95), half axes 1.2 and 0.48, turned by 25 degrees, of area
pi * 1.2 * 0.48 = 1.81. Left: the ellipse over the grid lines. Right: each piece moved by an integer vector into the
square [0, 1] x [0, 1], drawn twice as large. The method: the program cuts a polygon with 720 corners along the ellipse by each unit cell,
moves the pieces, checks that their areas add up to the area of the polygon and that it is more than 1, and finds a
point of the square in two pieces. Its two preimages x and y lie in the ellipse and differ by an integer vector.
"""

import math

from mhb.figlib import FULL, figure, tint

CX, CY, A, B, T = 1.35, 0.95, 1.2, 0.48, math.radians(25)


def ell(s):
    u, v = A * math.cos(s), B * math.sin(s)
    return (CX + u * math.cos(T) - v * math.sin(T), CY + u * math.sin(T) + v * math.cos(T))


POLY = [ell(2 * math.pi * k / 720) for k in range(720)]


def area(p):
    return abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))) / 2


def clip(poly, x0, y0):
    """Sutherland-Hodgman clipping of a polygon by the cell [x0, x0 + 1] x [y0, y0 + 1]."""
    def cut(pts, inside, meet):
        out = []
        for i in range(len(pts)):
            p, q = pts[i - 1], pts[i]
            if inside(q):
                if not inside(p):
                    out.append(meet(p, q))
                out.append(q)
            elif inside(p):
                out.append(meet(p, q))
        return out

    def mx(c):
        return lambda p, q: (c, p[1] + (q[1] - p[1]) * (c - p[0]) / (q[0] - p[0]))

    def my(c):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (c - p[1]) / (q[1] - p[1]), c)

    pts = cut(poly, lambda p: p[0] >= x0, mx(x0))
    pts = cut(pts, lambda p: p[0] <= x0 + 1, mx(x0 + 1)) if pts else pts
    pts = cut(pts, lambda p: p[1] >= y0, my(y0)) if pts else pts
    pts = cut(pts, lambda p: p[1] <= y0 + 1, my(y0 + 1)) if pts else pts
    return pts


PIECES = {}
for i in range(-1, 4):
    for j in range(-1, 3):
        q = clip(POLY, i, j)
        if len(q) >= 3 and area(q) > 1e-9:
            PIECES[(i, j)] = q
assert abs(sum(area(q) for q in PIECES.values()) - area(POLY)) < 1e-9
assert abs(area(POLY) - math.pi * A * B) < 0.01 and area(POLY) > 1
assert len(PIECES) == 6


def inside(p, poly):
    x, y, c = p[0], p[1], False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c


def inner(p):
    """How far p lies inside the ellipse, shrunk about its centre, and away from the grid lines."""
    u, v = p[0] - CX, p[1] - CY
    r = math.hypot((u * math.cos(T) + v * math.sin(T)) / A, (-u * math.sin(T) + v * math.cos(T)) / B)
    return min(1 - r, abs(p[0] - round(p[0])), abs(p[1] - round(p[1])))


HIT, BEST = None, 0.0
for a in range(1, 40):
    for b in range(1, 40):
        z = (a / 40, b / 40)
        cells = [k for k in PIECES if inside((z[0] + k[0], z[1] + k[1]), POLY)]
        if len(cells) == 2:
            sc = min(inner((z[0] + k[0], z[1] + k[1])) for k in cells)
            if sc > BEST:
                HIT, BEST = (z, cells[0], cells[1]), sc
assert HIT is not None
Z, K1, K2 = HIT
X, Y = (Z[0] + K1[0], Z[1] + K1[1]), (Z[0] + K2[0], Z[1] + K2[1])
assert inside(X, POLY) and inside(Y, POLY) and X != Y and BEST > 0.1
assert (round(Y[0] - X[0], 9), round(Y[1] - X[1], 9)) == (1, 0)

COLS = ["1D4ED8", "B45309", "0D9488", "86198F", "BE123C", "1F2328"]
ORDER = sorted(PIECES)
ALT = ("Left: a tilted ellipse over a grid of unit squares; the grid cuts it into pieces, each in its own colour. "
       "Two points x and y of the ellipse are marked. Right: one unit square, with all the pieces moved into it "
       "and drawn see-through. They overlap, and a point z where two of them overlap is marked; x and y are the "
       "two points that move to z.")


@figure("d11-php-blichfeldt", size=(FULL, 2.2), panels=2, alt=ALT)
def blichfeldt(left, right):
    for i in range(0, 4):
        left.segment((i, -0.2), (i, 2.2), color=tint("ink", 0.55), width=0.4)
    for j in range(0, 3):
        left.segment((-0.1, j), (3.1, j), color=tint("ink", 0.55), width=0.4)
    for n, k in enumerate(ORDER):
        left.path(PIECES[k], closed=True, fill="#" + COLS[n % len(COLS)], opacity=0.3, color="#" + COLS[n % 6],
                  width=0.6)
    left.point(X, r=2.0)
    left.label(X, "x", pos="above left", size="footnotesize")
    left.point(Y, r=2.0)
    left.label(Y, "y", pos="above left", size="footnotesize")
    for d in (right,):
        d.polygon([(0, 0), (2, 0), (2, 2), (0, 2)], color="ink", width=0.8)
        for n, k in enumerate(ORDER):
            d.path([(2 * (p[0] - k[0]), 2 * (p[1] - k[1])) for p in PIECES[k]], closed=True, fill="#" + COLS[n % 6],
                   opacity=0.3, color="#" + COLS[n % 6], width=0.6)
        d.point((2 * Z[0], 2 * Z[1]), r=2.0)
        d.label((2 * Z[0], 2 * Z[1]), "z", pos="above left", size="footnotesize")
        d.label((0, 0), "0", pos="below left", size="scriptsize")
        d.label((2, 0), "1", pos="below", size="scriptsize")
        d.label((0, 2), "1", pos="left", size="scriptsize")
