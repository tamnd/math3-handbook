"""N2, Chapter 9, fig:lag-box.

The largest box with faces parallel to the coordinate planes inside the ellipsoid x^2/4 + y^2/(9/4) + z^2 = 1 (the
semi-axes a = 2, b = 3/2, c = 1). Its corner in the first octant is (a, b, c)/sqrt 3 = (1.155, 0.866, 0.577), and its
volume is 8abc/(3 sqrt 3) = 4.619.

The method: the program checks that the corner lies on the ellipsoid, and compares the volume 8xyz at the corner with
a search over a grid of 200 x 200 points (x, y) of the first quadrant, with z from the equation. The outline of the
ellipsoid is the convex hull of the images of 4000 of its points; the three dashed curves are its sections by the
coordinate planes.
"""

import math

import numpy as np

from mhb.figlib import Camera, figure


def cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]

AX = np.array([2.0, 1.5, 1.0])
K = AX / math.sqrt(3)
assert abs(((K / AX) ** 2).sum() - 1) < 1e-12
VOL = 8 * K.prod()
assert abs(VOL - 8 * AX.prod() / (3 * math.sqrt(3))) < 1e-12 and abs(VOL - 4.6188) < 1e-4
best = 0.0
for x in np.linspace(0.01, 1.99, 200):
    for y in np.linspace(0.01, 1.49, 200):
        s = 1 - (x / 2) ** 2 - (y / 1.5) ** 2
        if s > 0:
            best = max(best, 8 * x * y * math.sqrt(s))
assert best <= VOL + 1e-9 and VOL - best < 1e-2
VIEW = (-58, 20)
cam = Camera(*VIEW)
u, v = np.meshgrid(np.linspace(0, math.pi, 50), np.linspace(0, 2 * math.pi, 80))
SURF = np.stack([AX[0] * np.sin(u) * np.cos(v), AX[1] * np.sin(u) * np.sin(v), AX[2] * np.cos(u)], -1).reshape(-1, 3)
P2 = cam.project(SURF)


def hull(pts):
    pts = sorted(map(tuple, pts))
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross2(np.subtract(lo[-1], lo[-2]), np.subtract(p, lo[-2])) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross2(np.subtract(up[-1], up[-2]), np.subtract(p, up[-2])) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


OUT = hull(P2)
CORNERS = [np.array([sx * K[0], sy * K[1], sz * K[2]]) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
FACES = []
for k in range(3):
    for s in (-1, 1):
        f = [p for p in CORNERS if p[k] * s > 0]
        cen = np.mean(f, axis=0)
        i, j = [m for m in range(3) if m != k]
        f.sort(key=lambda p: math.atan2(p[j] - cen[j], p[i] - cen[i]))
        FACES.append(f)
ALT = ("An ellipsoid drawn by its outline and three dashed sections, longest along x. Inside it sits a shaded box "
       "with faces parallel to the coordinate planes, whose eight corners touch the ellipsoid. The corner in the "
       "first octant is marked with its coordinates (a, b, c)/sqrt 3.")


@figure("n2-box-in-ellipsoid", size=(3.0, 2.3), view=VIEW, alt=ALT)
def box(c):
    t = np.linspace(0, 2 * math.pi, 121)
    for p, q in [((0, 1), (2,)), ((0, 2), (1,)), ((1, 2), (0,))]:
        pts = np.zeros((len(t), 3))
        pts[:, p[0]] = AX[p[0]] * np.cos(t)
        pts[:, p[1]] = AX[p[1]] * np.sin(t)
        for a, b in zip(pts[:-1], pts[1:]):
            c.segment3(a, b, color="muted", width=0.4, dash="dashed")
    for f in FACES:
        c.polygon3(f, k=0.82, opacity=0.55, edge="ink", width=0.6)
    c.path(OUT, color="ink", width=1.0, closed=True)      # 2D points: already on the page
    c.point(K, color="accent")
    c.label(K, r"(a, b, c)/\sqrt 3", pos="above right", size="small")
