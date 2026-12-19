"""N3, Chapter 1, fig:ms-great-circle.

Two points u and w of the unit sphere, the great circle through them, and the shorter arc of it from u to w, whose
length is the angle between u and w. The chord, of Euclidean length |u - w|, is shorter than the arc.

The method: the sphere is drawn by an orthographic camera (mhb.figlib.Camera), so its outline is a circle of radius 1.
The great circle is the set cos(t) u + sin(t) p with p the unit vector in the plane of u and w orthogonal to u. Parts
of a curve on the near side (depth > 0) are solid and parts on the far side are dashed. The program checks that the
points lie on the sphere, that the arc has length arccos(u . w), and that the chord is shorter.
"""

import math

import numpy as np

from mhb.figlib import Camera, FULL, figure

CAM = Camera(-60, 20)


def on_sphere(lat, lon):
    a, b = math.radians(lat), math.radians(lon)
    return np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])


U = on_sphere(50, -105)
W = on_sphere(-10, -5)
TH = math.acos(float(U @ W))
P = W - (U @ W) * U
P /= np.linalg.norm(P)
assert abs(np.linalg.norm(U) - 1) < 1e-12 and abs(np.linalg.norm(W) - 1) < 1e-12 and abs(P @ U) < 1e-12


def gc(t):
    return math.cos(t) * U + math.sin(t) * P


assert np.allclose(gc(TH), W)
ARC = [gc(t) for t in np.linspace(0, TH, 80)]
length = sum(np.linalg.norm(ARC[i + 1] - ARC[i]) for i in range(len(ARC) - 1))
assert abs(length - TH) < 1e-4 and np.linalg.norm(U - W) < TH
assert CAM.depth(U) > 0 and CAM.depth(W) > 0
ALT = ("A sphere drawn as a circle, with its equator as an ellipse, the far half dashed. Two points u and w on the "
       "near side of the sphere are joined by a thick arc of the great circle through them, the rest of that great "
       "circle drawn thin, dashed on the far side. A dashed straight chord joins u and w through the inside of the "
       "sphere, and two thin radii join the centre O to u and to w.")


def curve3(c, pts, color, width, near_dash="solid"):
    """A curve on the sphere: near pieces solid (or near_dash), far pieces dashed."""
    run, side = [], None
    for p in pts:
        s = CAM.depth(p) >= 0
        if side is not None and s != side:
            c.path([CAM.project(q) for q in run + [p]], color=color, width=width,
                   dash=near_dash if side else "dashed")
            run = [run[-1]]
        run.append(p)
        side = s
    c.path([CAM.project(q) for q in run], color=color, width=width, dash=near_dash if side else "dashed")


@figure("n3-ms-great-circle", size=(FULL, 2.4), alt=ALT)
def great_circle(c):
    c.view(-1.15, 1.15, -1.15, 1.15)
    c.circle((0, 0), 1.0, color="ink", width=0.6)
    eq = [np.array([math.cos(t), math.sin(t), 0.0]) for t in np.linspace(0, 2 * math.pi, 181)]
    curve3(c, eq, "muted", 0.4)
    curve3(c, [gc(t) for t in np.linspace(0, 2 * math.pi, 241)], "muted", 0.6)
    c.path([CAM.project(p) for p in ARC], color="accent", width=1.6)
    o, u, w = CAM.project(np.zeros(3)), CAM.project(U), CAM.project(W)
    c.segment(o, u, color="muted", width=0.4)
    c.segment(o, w, color="muted", width=0.4)
    c.segment(u, w, color="ink", width=0.6, dash="dashed")
    c.point(o, "O", pos="below left")
    c.point(u, "u", pos="above left")
    c.point(w, "w", pos="above right")
    mid = CAM.project(gc(TH / 2))
    c.label(mid, r"d(u, w)", pos="above right", color="accent", size="footnotesize", halo=True)
