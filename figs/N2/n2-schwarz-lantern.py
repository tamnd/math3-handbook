"""N2, Chapter 14, fig:surf-schwarz-lantern.

Three Schwarz lanterns L(m, n) inscribed in the cylinder of radius 1 and height 1 around the z-axis, with m = 8 and
n = 1, 4, 16. On the n + 1 circles at the heights k/n there are m equally spaced points, turned by pi/m on every
second circle. Each point and the two nearest points on the next circle (or on the circle before) form a triangle;
there are 2mn triangles.

The method: the program builds the triangles, turns each normal outward and draws all of them from back to front;
the open top shows the inner side of the far wall, which is darker. It adds up the areas of the triangles and checks
the areas 6.14, 6.40 and 9.65 of the caption against the formula A(m, n) = 2m sin(pi/m) sqrt(1 + n^2 (1 -
cos(pi/m))^2) of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

M = 8
NS = (1, 4, 16)
VIEW = (-70, 15)


def point(k, j, n):
    a = 2 * math.pi * j / M + (k % 2) * math.pi / M
    return np.array([math.cos(a), math.sin(a), k / n])


def triangles(n):
    out = []
    for k in range(n):
        for j in range(M):
            if k % 2 == 0:
                out.append([point(k, j, n), point(k, j + 1, n), point(k + 1, j, n)])
                out.append([point(k + 1, j, n), point(k + 1, j - 1, n), point(k, j, n)])
            else:
                out.append([point(k, j, n), point(k, j + 1, n), point(k + 1, j + 1, n)])
                out.append([point(k + 1, j + 1, n), point(k + 1, j, n), point(k, j, n)])
    return out


def formula(m, n):
    return 2 * m * math.sin(math.pi / m) * math.sqrt(1 + n * n * (1 - math.cos(math.pi / m)) ** 2)


for n, want in zip(NS, (6.14, 6.40, 9.65)):
    tris = triangles(n)
    assert len(tris) == 2 * M * n
    area = sum(np.linalg.norm(np.cross(b - a, c - a)) / 2 for a, b, c in tris)
    assert abs(area - formula(M, n)) < 1e-9 and round(area, 2) == want
ALT = ("Three panels, each with a polyhedron made of thin triangles, inscribed in a short cylinder of radius 1 and "
       "height 1. The first has one row of 16 triangles and looks like an eight-sided drum. The second has four rows "
       "and its faces fold in and out a little. The third has sixteen rows and folds like an accordion.")


def lantern(c, n):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    items = []
    for t in triangles(n):
        a, b, d = t
        nn = np.cross(b - a, d - a)
        mid = (a + b + d) / 3
        if nn @ np.array([mid[0], mid[1], 0.0]) < 0:
            nn = -nn
        nn /= np.linalg.norm(nn)
        if nn @ cam.eye > 0:
            k = 0.55 + 0.38 * max(0.0, float(nn @ light))
        else:
            k = 0.4 + 0.2 * max(0.0, float(-nn @ light))
        items.append((float(cam.depth(mid)), t, k))
    items.sort(key=lambda it: it[0])
    for _, t, k in items:
        c.path(cam.project(np.array(t)), color=tint("accent", 0.3), width=0.25, closed=True,
               fill=tint("accent", k))


@figure("n2-schwarz-lantern", size=(FULL, 1.9), panels=3, view=VIEW, alt=ALT)
def lanterns(a, b, c):
    for canvas, n in zip((a, b, c), NS):
        lantern(canvas, n)
