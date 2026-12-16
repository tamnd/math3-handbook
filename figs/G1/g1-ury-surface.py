"""G1, Chapter 7, fig:ury-surface. The graph of a Urysohn function as a surface over the plane.

The sets are those of fig:ury-dyadic: closed discs A and B of radius 0.3 about (-1.5, 0) and (1.5, 0). The surface
is the graph of the metric function g = d(x, A) / (d(x, A) + d(x, B)) over the rectangle [-3, 3] x [-1.6, 1.6],
drawn as cells from back to front, shaded darker with the height. It is flat at height 0 over A and at height 1 over B. The program lifts the
boundaries of U_{1/4}, U_{1/2} and U_{3/4} of fig:ury-dyadic to the surface (at the heights t = 0.17, 0.5, 0.83 of that
figure) and checks that g is 0 on A, 1 on B, and between 0 and 1 at each grid point.
"""

import math

from mhb.figlib import WIDE, figure, style, tint

AC, BC, RAD = (-1.5, 0.0), (1.5, 0.0), 0.3
X0, X1, Y0, Y1 = -3.0, 3.0, -1.6, 1.6
NX, NY = 48, 26
UP = 1.6   # height units per unit of g


def g(x, y):
    a = max(math.dist((x, y), AC) - RAD, 0)
    b = max(math.dist((x, y), BC) - RAD, 0)
    return a / (a + b)


XS = [X0 + (X1 - X0) * i / NX for i in range(NX + 1)]
YS = [Y0 + (Y1 - Y0) * j / NY for j in range(NY + 1)]
Z = [[UP * g(x, y) for y in YS] for x in XS]
assert all(0 <= z <= UP for row in Z for z in row)
assert g(*AC) == 0 and g(AC[0] + 0.29, 0) == 0 and g(*BC) == 1 and g(BC[0], 0.29) == 1


def curve(t):
    """The curve g = t: for t < 1/2 round A and for t > 1/2 round B, by bisection along rays; for t = 1/2 the line
    x = 0."""
    if t == 0.5:
        return [(0.0, y) for y in (Y0, Y1)]
    c, s = (AC, t) if t < 0.5 else (BC, 1 - t)
    pts = []
    for k in range(121):
        u = (math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120))
        lo, hi = 0.0, 1.4
        for _ in range(60):
            mid = (lo + hi) / 2
            v = g(c[0] + mid * u[0], c[1] + mid * u[1])
            if (v if t < 0.5 else 1 - v) < s:
                lo = mid
            else:
                hi = mid
        pts.append((c[0] + lo * u[0], c[1] + lo * u[1]))
    return pts


LINES = {t: curve(t) for t in (0.17, 0.5, 0.83)}
for t, pts in LINES.items():
    assert all(abs(g(*p) - t) < 1e-6 and X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1 for p in pts)
ALT = ("A surface over a rectangle, seen from above at an angle and shaded darker where it is higher. It is low "
       "over the disc A on the left, high over the disc B on the right, and between them it rises like a slope. "
       "Three dark curves lie on the surface: an oval round A low down, a straight line across the middle, and an "
       "oval round B high up.")


@figure("g1-ury-surface", size=(WIDE, 2.4), view=(-62, 34), alt=ALT)
def surface(c):
    cells = []
    for i in range(NX):
        for j in range(NY):
            pts = [(XS[a], YS[b], Z[a][b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            cx, cy = (XS[i] + XS[i + 1]) / 2, (YS[j] + YS[j + 1]) / 2
            zc = sum(p[2] for p in pts) / 4
            cells.append((float(c.camera.depth((cx, cy, zc))), pts, zc))
    for _, pts, zc in sorted(cells, key=lambda t: t[0]):
        c.polygon(pts, fill=tint("accent", 0.93 - 0.55 * zc / UP), color="muted", width=style.GRID)
    for t, pts in LINES.items():
        c.polyline([(x, y, UP * t) for x, y in pts], color="ink", width=style.CURVE)
    c.label((AC[0], AC[1], 0), "A", pos="center", size="footnotesize")
    c.label((BC[0], BC[1], UP), "B", pos="center", size="footnotesize")
