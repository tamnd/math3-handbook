"""N2, Chapter 14, fig:surf-mobius.

The Moebius band r(u, v) = ((2 + v cos(u/2)) cos u, (2 + v cos(u/2)) sin u, v sin(u/2)) on [0, 2 pi] x [-1/2, 1/2],
with the centre circle v = 0 and the normal N(u, 0)/2 = (cos u sin(u/2), sin u sin(u/2), -cos(u/2)) at u = k pi/4
for k = 0, ..., 7 and at u = 2 pi. The arrow at u = 0 is dark (ink) and the arrow at u = 2 pi is light (grey); they
start at the same point r(0, 0) = r(2 pi, 0) = (2, 0, 0) and point in opposite directions.

The method: the band has one side, so no cell can be dropped. The program draws all cells, the pieces of the centre
circle and short pieces of the arrows in one order from back to front, with the cells a little transparent, so that
the parts of the arrows behind the band show dimmed; the shade of a cell depends on the angle between its normal and
the light, up to sign. It checks the formula for N(u, 0) against r_u x r_v, that N(0, 0) = (0, 0, -2) and N(2 pi, 0)
= (0, 0, 2), and that N is not 0 on a grid of the domain.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

VIEW = (-60, 22)


def r(u, v):
    w = 2 + v * math.cos(u / 2)
    return np.array([w * math.cos(u), w * math.sin(u), v * math.sin(u / 2)])


def normal(u, v):
    h = 1e-6
    ru = (r(u + h, v) - r(u - h, v)) / (2 * h)
    rv = (r(u, v + h) - r(u, v - h)) / (2 * h)
    return np.cross(ru, rv)


def half_normal(u):
    return np.array([math.cos(u) * math.sin(u / 2), math.sin(u) * math.sin(u / 2), -math.cos(u / 2)])


for u in np.linspace(0, 2 * math.pi, 17):
    assert np.allclose(normal(u, 0), 2 * half_normal(u), atol=1e-6)
    for v in np.linspace(-0.5, 0.5, 5):
        assert np.linalg.norm(normal(u, v)) > 1
assert np.allclose(normal(0, 0), (0, 0, -2), atol=1e-6) and np.allclose(normal(2 * math.pi, 0), (0, 0, 2), atol=1e-6)
US = [k * math.pi / 4 for k in range(8)] + [2 * math.pi]
ALT = ("A twisted ring, the Moebius band, seen from above at an angle. Nine arrows stand on its centre circle at "
       "right angles to the band. Going around the band, the arrows turn with the twist. The first arrow, dark, "
       "points down; the last arrow, light grey, starts at the same point and points up.")


@figure("n2-mobius", size=(3.8, 2.5), view=VIEW, alt=ALT)
def mobius(c):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    items = []
    nu, nv = 96, 8
    for i in range(nu):
        for j in range(nv):
            u0, u1 = 2 * math.pi * i / nu, 2 * math.pi * (i + 1) / nu
            v0, v1 = -0.5 + j / nv, -0.5 + (j + 1) / nv
            pts = [r(u0, v0), r(u1, v0), r(u1, v1), r(u0, v1)]
            n = normal((u0 + u1) / 2, (v0 + v1) / 2)
            n /= np.linalg.norm(n)
            k = 0.55 + 0.35 * abs(float(n @ light))
            items.append((float(cam.depth(np.mean(pts, axis=0))), "cell", pts, k))
    s = np.linspace(0, 2 * math.pi, 97)
    for a, b in zip(s, s[1:]):
        p, q = r(a, 0), r(b, 0)
        items.append((float(cam.depth((p + q) / 2)) + 0.01, "line", [p, q], 0))
    for u in US:
        p = r(u, 0)
        color = "ink" if u == 0 else ("muted" if u == 2 * math.pi else "accent")
        t = np.linspace(0, 1, 11)
        for a, b in zip(t, t[1:]):
            pa, pb = p + a * half_normal(u), p + b * half_normal(u)
            kind = "tip" if b == 1 else "arrow"
            items.append((float(cam.depth((pa + pb) / 2)), kind, [pa, pb], color))
    items.sort(key=lambda it: it[0])
    for _, kind, pts, k in items:
        if kind == "cell":
            c.path(cam.project(np.array(pts)), color=None, closed=True, fill=tint("accent", k), opacity=0.8)
        elif kind == "line":
            c.path(pts, color="muted", width=0.5)
        else:
            c.path(pts, color=k, width=1.0, arrow="->" if kind == "tip" else "")
    c.point(r(0, 0))
    c.label(r(0, 0) + half_normal(0), r"u = 0", pos="right")
    c.label(r(0, 0) + half_normal(2 * math.pi), r"u = 2\pi", pos="right", color="muted")
