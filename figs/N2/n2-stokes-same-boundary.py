"""N2, Chapter 15, fig:sg-same-boundary.

Two surfaces with the same edge: the upper half of the unit sphere, r(phi, theta) = (sin phi cos theta, sin phi sin
theta, cos phi) for 0 <= phi <= pi/2, and the unit disc in the xy-plane. Both carry the upward normal: the outward
normal r on the hemisphere and e_3 on the disc, drawn at length 0.35 at a few points. The common edge, the unit
circle, carries three arrows in the counterclockwise direction seen from above.

The method: the program puts the cells of the two surfaces, the pieces of the circle and short pieces of the normal
arrows into one list and draws it from back to front; the hemisphere cells are half transparent, so the disc shows
through them. It checks that the counterclockwise direction is the induced orientation for both surfaces: at each
point of the circle, n x v points into the surface (up for the hemisphere, to the centre for the disc).
"""

import math

import numpy as np

from mhb.figlib import figure, tint

VIEW = (-60, 24)
LEN = 0.35


def sphere(phi, theta):
    return np.array([math.sin(phi) * math.cos(theta), math.sin(phi) * math.sin(theta), math.cos(phi)])


def disc(s, theta):
    return np.array([s * math.cos(theta), s * math.sin(theta), 0.0])


E3 = np.array([0.0, 0.0, 1.0])
for t in np.linspace(0, 2 * math.pi, 25):
    p = disc(1, t)
    v = np.array([-math.sin(t), math.cos(t), 0.0])
    assert np.allclose(np.cross(p, v), E3)
    assert np.allclose(np.cross(E3, v), -p)
ALT = ("A transparent dome, the upper half of a sphere, standing on a flat disc that closes its base. Short arrows "
       "stand at right angles on the dome and point out and up; short arrows stand on the disc and point straight "
       "up. The circle where dome and disc meet carries arrows that run counterclockwise seen from above.")


@figure("n2-stokes-same-boundary", size=(3.4, 2.4), view=VIEW, alt=ALT)
def same_boundary(c):
    cam = c.camera
    light = cam.eye + 0.6 * cam.up - 0.4 * cam.right
    light /= np.linalg.norm(light)
    items = []
    nphi, nth = 8, 32
    for i in range(nphi):
        for j in range(nth):
            p0, p1 = (math.pi / 2) * i / nphi, (math.pi / 2) * (i + 1) / nphi
            t0, t1 = 2 * math.pi * j / nth, 2 * math.pi * (j + 1) / nth
            pts = [sphere(p0, t0), sphere(p1, t0), sphere(p1, t1), sphere(p0, t1)]
            n = sphere((p0 + p1) / 2, (t0 + t1) / 2)
            k = 0.62 + 0.3 * max(0.0, float(n @ light))
            if n @ cam.eye < 0:
                k -= 0.1
            items.append((float(cam.depth(np.mean(pts, axis=0))), "cell", pts, k))
    for i in range(4):
        for j in range(nth):
            s0, s1 = i / 4, (i + 1) / 4
            t0, t1 = 2 * math.pi * j / nth, 2 * math.pi * (j + 1) / nth
            pts = [disc(s0, t0), disc(s1, t0), disc(s1, t1), disc(s0, t1)]
            items.append((float(cam.depth(np.mean(pts, axis=0))), "disc", pts, 0.55))
    s = np.linspace(0, 2 * math.pi, 129)
    for a, b in zip(s, s[1:]):
        p, q = disc(1, a), disc(1, b)
        items.append((float(cam.depth((p + q) / 2)) + 0.01, "edge", [p, q], 0))
    for t in (3.9, 5.0, 6.1):
        p, q = disc(1, t), disc(1, t + 0.06)
        items.append((float(cam.depth((p + q) / 2)) + 0.02, "tip", [p, q], "ink"))
    feet = [(sphere(ph, th), sphere(ph, th)) for ph in (0.0, 0.75) for th in ((0.0,) if ph == 0 else (0.3, 2.4, 4.4))]
    feet += [(disc(sd, th), E3) for sd, th in ((0.0, 0.0), (0.55, 1.2), (0.55, 3.4), (0.55, 5.4))]
    for p, n in feet:
        t = np.linspace(0, 1, 7)
        for a, b in zip(t, t[1:]):
            pa, pb = p + a * LEN * n, p + b * LEN * n
            items.append((float(cam.depth((pa + pb) / 2)), "arrow" if b < 1 else "head", [pa, pb], 0))
    items.sort(key=lambda it: it[0])
    for _, kind, pts, k in items:
        if kind == "cell":
            c.path(cam.project(np.array(pts)), color=tint("accent", k - 0.08), width=0.1, closed=True,
                   fill=tint("accent", k), opacity=0.55)
        elif kind == "disc":
            c.path(cam.project(np.array(pts)), color=tint("accent", 0.45), width=0.1, closed=True,
                   fill=tint("accent", k))
        elif kind == "edge":
            c.path(pts, color="ink", width=1.1)
        elif kind == "tip":
            c.path(pts, color=k, width=1.1, arrow="->")
        else:
            c.path(pts, color="ink", width=0.8, arrow="->" if kind == "head" else "")
    c.label(sphere(0.75, 0.3) + LEN * sphere(0.75, 0.3), r"\mathbf{n}", pos="right")
    c.label(disc(1, 5.6), r"\partial S", pos="below right")
