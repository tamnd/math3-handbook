"""G1, Chapter 5, fig:tcpt-sphere. Stereographic projection of the sphere S^2 onto the plane, and its inverse tau.

The unit sphere sits with its centre on the plane z = 0, seen from the side. The inverse of stereographic projection
from N = (0, 0, 1) is tau(t) = (2t, |t|^2 - 1) / (|t|^2 + 1). The circles of radius r = 1/2, 1 and 2 about 0 in the
plane go to the circles of the sphere at the heights (r^2 - 1)/(r^2 + 1) = -3/5, 0 and 3/5. The program checks these
heights, that each image lies on the sphere, and that N, the point t = (2, 0) and tau(t) = (4/5, 0, 3/5) lie on one
line. A point of a curve is drawn dashed when the sphere hides it: it is inside the sphere, or the line from it
towards the viewer meets the sphere first.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

AZ, EL = -60.0, 18.0
CAM = Camera(AZ, EL)
NP = np.array([0.0, 0.0, 1.0])


def tau(x, y):
    d = x * x + y * y + 1
    return np.array([2 * x / d, 2 * y / d, (x * x + y * y - 1) / d])


RADII = [0.5, 1.0, 2.0]
TS = np.linspace(0, 2 * math.pi, 181)
IMGS = [[tau(r * math.cos(t), r * math.sin(t)) for t in TS] for r in RADII]
for r, img in zip(RADII, IMGS):
    for p in img:
        assert abs(p @ p - 1) < 1e-12 and abs(p[2] - (r * r - 1) / (r * r + 1)) < 1e-12
T = np.array([2.0, 0.0, 0.0])
TT = tau(2.0, 0.0)
assert np.allclose(TT, [0.8, 0.0, 0.6]) and np.linalg.norm(np.cross(TT - NP, T - NP)) < 1e-12
ALT = ("A sphere seen from the side, with its centre on a horizontal plane drawn as a parallelogram. In the plane, "
       "three circles about the centre, of radius one half, one and two. On the sphere, their images: a circle below "
       "the equator, the equator, and a circle above the equator, nearer the north pole N. A line from N through a "
       "point tau(t) of the sphere goes on to the point t of the plane.")


def hidden(p):
    p = np.asarray(p, dtype=float)
    d = float(p @ CAM.eye)
    q = p - d * CAM.eye
    s = 1 - float(q @ q)
    return s > 1e-9 and d < math.sqrt(s) - 1e-9


def draw(c, pts, color, width=0.8):
    run, hid = [], None
    for p in pts:
        h = hidden(p)
        if hid is not None and h != hid:
            if len(run) > 1:
                c.path(run, color=color, width=width, dash="dashed" if hid else "solid")
            run = [run[-1]]
        run.append(p)
        hid = h
    if len(run) > 1:
        c.path(run, color=color, width=width, dash="dashed" if hid else "solid")


@figure("g1-tcpt-sphere", size=(FULL * 0.8, 2.6), view=(AZ, EL), alt=ALT)
def sphere(c):
    s = 2.4
    c.path([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], color="muted", width=0.5, closed=True)
    rim = [np.cos(t) * CAM.right + np.sin(t) * CAM.up for t in np.linspace(0, 2 * math.pi, 181)]
    c.path(rim, color="ink", width=0.7)
    for r, img in zip(RADII, IMGS):
        draw(c, [np.array([r * math.cos(t), r * math.sin(t), 0.0]) for t in TS], "muted", 0.6)
        draw(c, img, "accent")
    draw(c, [NP + k / 100 * (T - NP) for k in range(101)], "ink", 0.6)
    c.point(tuple(NP), label="N", pos="above")
    c.point(tuple(TT), r=1.6, color="accent")
    c.label(tuple(TT), r"\tau(t)", pos=15, size="footnotesize", color="accent", gap=9, halo=True)
    c.point(tuple(T), label="t", pos="below", r=1.6)
