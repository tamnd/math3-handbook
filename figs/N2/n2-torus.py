"""N2, Chapter 14, fig:surf-torus.

The torus r(u, v) = ((R + a cos v) cos u, (R + a cos v) sin u, a sin v) with R = 2 and a = 0.7, shaded, with the
coordinate curve v = 0 (the outer equator, a horizontal circle of radius R + a) and the coordinate curve u = 0 (a
circle of radius a in the xz-plane) in colour.

The method: the torus is not convex, so the program uses the painter's method. It cuts the square of parameters into
small cells, drops the cells whose outer normal (cos v cos u, cos v sin u, sin v) points away from the eye, and
draws the others from back to front, leaving out the cells that the later cells cover completely. The two coloured
circles are cut into short pieces, and the pieces whose normal points to the eye are drawn last; for this view no
other part of the torus hides them. It checks that the normal r_u x r_v is (R + a cos v) a times the outer normal,
and the radii R + a and a of the two circles.
"""

import math

import numpy as np

from _surf import hidden
from mhb.figlib import figure, tint

R, A = 2.0, 0.7
VIEW = (-35, 32)
NU, NV = 56, 26


def r(u, v):
    return np.array([(R + A * math.cos(v)) * math.cos(u), (R + A * math.cos(v)) * math.sin(u), A * math.sin(v)])


def outer(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


for u in np.linspace(0, 2 * math.pi, 7):
    for v in np.linspace(0, 2 * math.pi, 7):
        ru = np.array([-(R + A * math.cos(v)) * math.sin(u), (R + A * math.cos(v)) * math.cos(u), 0.0])
        rv = np.array([-A * math.sin(v) * math.cos(u), -A * math.sin(v) * math.sin(u), A * math.cos(v)])
        assert np.allclose(np.cross(ru, rv), (R + A * math.cos(v)) * A * outer(u, v))
EQUATOR = [(t, 0.0) for t in np.linspace(0, 2 * math.pi, 161)]
MERIDIAN = [(0.0, t) for t in np.linspace(0, 2 * math.pi, 81)]
assert all(abs(np.linalg.norm(r(u, v)[:2]) - (R + A)) < 1e-12 and abs(r(u, v)[2]) < 1e-12 for u, v in EQUATOR)
assert all(abs(np.linalg.norm(r(u, v) - np.array([R, 0, 0])) - A) < 1e-12 for u, v in MERIDIAN)
ALT = ("A shaded ring, a torus, seen from above at an angle, with the hole in the middle. A horizontal circle in "
       "colour runs around the outer edge of the ring. A small circle in colour goes once around the tube on the "
       "front right of the ring.")


@figure("n2-torus", size=(3.7, 2.1), view=VIEW, alt=ALT)
def torus(c):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    items = []
    for i in range(NU):
        for j in range(NV):
            u0, u1 = 2 * math.pi * i / NU, 2 * math.pi * (i + 1) / NU
            v0, v1 = 2 * math.pi * j / NV, 2 * math.pi * (j + 1) / NV
            n = outer((u0 + u1) / 2, (v0 + v1) / 2)
            if n @ cam.eye <= 0:
                continue
            pts = [r(u0, v0), r(u1, v0), r(u1, v1), r(u0, v1)]
            k = 0.6 + 0.32 * max(0.0, float(n @ light))
            items.append((float(cam.depth(np.mean(pts, axis=0))), 0, pts, k))
    items.sort(key=lambda it: it[0])
    flat = [cam.project(np.array(pts)) for _, _, pts, _ in items]
    covered = hidden(flat)
    for n, (_, _, pts, k) in enumerate(items):
        if n not in covered:
            c.path(flat[n], color=tint("accent", k - 0.06), width=0.15, closed=True, fill=tint("accent", k))
    for curve in (EQUATOR, MERIDIAN):
        run = []
        for (u0, v0), (u1, v1) in zip(curve, curve[1:]):
            if outer((u0 + u1) / 2, (v0 + v1) / 2) @ cam.eye > 0:
                run = run or [r(u0, v0)]
                run.append(r(u1, v1))
            elif run:
                c.path(cam.project(np.array(run)), color="accent", width=1.0)
                run = []
        if run:
            c.path(cam.project(np.array(run)), color="accent", width=1.0)
    c.label(r(math.radians(-80), 0), r"v = 0", pos="below")
    c.label(r(0, math.radians(60)) + np.array([0.0, 0.0, 0.15]), r"u = 0", pos="above right")
