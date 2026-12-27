"""F8 Chapter 6, fig:rcfm-motzkin. The graph of M(x, y) = x^4 y^2 + x^2 y^4 - 3 x^2 y^2 + 1 over [-1.5, 1.5]^2.

The program computes M on a grid, checks that it is nowhere negative there, that it vanishes at (+-1, +-1) and
that M(0, 0) = 1, and checks the identity M (x^2 + y^2)^2 = x^2 y^2 (x^2 + y^2 + 1)(x^2 + y^2 - 2)^2 + (x^2 - y^2)^2
at the points of the grid. It cuts the triangles of the grid at the height 2.5 and paints them from back to front.
A ray from each zero toward the eye shows which zeros the surface hides: only (1, -1), behind the front corner.
"""

import math

from mhb.figlib import FULL, Camera, figure, tint

AZ, EL, TOP, N, H = -50, 40, 2.5, 24, 1.5
CAM = Camera(AZ, EL)
ZS = 0.6                                   # the vertical scale of the drawing


def M(x, y):
    return x ** 4 * y ** 2 + x ** 2 * y ** 4 - 3 * x ** 2 * y ** 2 + 1


GRID = [[(-H + 2 * H * i / N, -H + 2 * H * j / N) for j in range(N + 1)] for i in range(N + 1)]
for row in GRID:
    for x, y in row:
        s = x * x + y * y
        assert M(x, y) >= 0
        assert abs(M(x, y) * s * s - (x * x * y * y * (s + 1) * (s - 2) ** 2 + (x * x - y * y) ** 2)) < 1e-9
assert M(0, 0) == 1 and all(M(a, b) == 0 for a in (-1, 1) for b in (-1, 1))
assert N % 6 == 0                          # the points (+-1, +-1) and (0, 0) are points of the grid


def visible(x, y, z):
    """True if the ray from (x, y, z) toward the eye stays above the cut surface (z in the units of M)."""
    e = CAM.eye
    for k in range(1, 4001):
        s = k / 1000
        px, py, pz = x + s * e[0], y + s * e[1], ZS * z + 0.01 + s * e[2]
        if abs(px) > H or abs(py) > H:
            return True
        if ZS * min(M(px, py), TOP) > pz:
            return False
    return True


ZEROS = [(a, b) for a in (-1, 1) for b in (-1, 1)]
SEEN = [p for p in ZEROS if visible(p[0], p[1], 0)]
assert SEEN == [(-1, -1), (-1, 1), (1, 1)] and visible(0, 0, 1)


def cut(tri):
    """The part of a triangle in space with z <= TOP."""
    out = []
    for k in range(3):
        p, q = tri[k], tri[(k + 1) % 3]
        if p[2] <= TOP:
            out.append(p)
        if (p[2] <= TOP) != (q[2] <= TOP):
            t = (TOP - p[2]) / (q[2] - p[2])
            out.append(tuple(p[i] + t * (q[i] - p[i]) for i in range(3)))
    return out


def shade(poly):
    a, b, c = poly[0], poly[1], poly[2]
    u = [b[i] - a[i] for i in range(3)]
    v = [c[i] - a[i] for i in range(3)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    ln = math.sqrt(sum(t * t for t in n)) or 1.0
    light = (-0.4, -0.5, 0.77)
    d = abs(sum(n[i] * light[i] for i in range(3))) / ln
    return 0.88 - 0.45 * d


ALT = ("A surface over the square from -1.5 to 1.5 in x and y. It has the height 1 over the origin, rises toward "
       "the four corners of the square, where it is cut off at the height 2.5, and touches the floor z = 0 at the "
       "four points (1, 1), (1, -1), (-1, 1) and (-1, -1). Dots mark three of them and the point of height 1 over "
       "the origin. The point (1, -1) is hidden behind the front corner. Along the axes x = 0 and y = 0 it stays at "
       "the height 1.")


@figure("f8-rcfm-motzkin", size=(FULL * 0.7, 2.9), view=(AZ, EL), alt=ALT)
def motzkin(c):
    floor = [(-H, -H, 0), (H, -H, 0), (H, H, 0), (-H, H, 0)]
    c.path(floor, color="muted", width=0.4, closed=True, fill="white")
    tris = []
    for i in range(N):
        for j in range(N):
            q = [GRID[i][j], GRID[i + 1][j], GRID[i + 1][j + 1], GRID[i][j + 1]]
            p3 = [(x, y, M(x, y)) for x, y in q]
            for tri in ((p3[0], p3[1], p3[2]), (p3[0], p3[2], p3[3])):
                poly = cut(tri)
                if len(poly) >= 3:
                    tris.append(poly)
    tris.sort(key=lambda poly: sum(CAM.depth((x, y, ZS * z)) for x, y, z in poly) / len(poly))
    for poly in tris:
        pts = [(x, y, ZS * z) for x, y, z in poly]
        c.path(pts, color="muted", width=0.15, closed=True, fill=tint("accent", shade(poly)))
    for a, b in SEEN:
        c.point((a, b, 0), r=1.8)
    c.point((0, 0, ZS * 1), r=1.8)
    c.label((0, -H - 0.35, 0), "x", pos="center", size="footnotesize")
    c.label((H + 0.35, 0, 0), "y", pos="center", size="footnotesize")
    c.segment((-H, -H, 0), (-H, -H, ZS * TOP), color="muted", width=0.4)
    for z in (1, 2):
        c.segment((-H, -H, ZS * z), (-H - 0.08, -H - 0.08, ZS * z), color="muted", width=0.4)
        c.label((-H - 0.08, -H - 0.08, ZS * z), str(z), pos="left", size="scriptsize", gap=2)
    c.label((-H, -H, ZS * TOP), "z", pos="above", size="footnotesize", gap=2)
