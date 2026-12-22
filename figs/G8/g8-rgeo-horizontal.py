"""G8, Chapter 3, fig:rgeo-horizontal.

The great circle t -> cos t z + sin t w of S^3 with z = (1, 0), w = (0, 1), orthogonal to the fibres e^{is}(cos t,
sin t) of the Hopf map. In the unitary coordinates a = (z_1 + i z_2)/sqrt 2, b = (z_1 - i z_2)/sqrt 2 the fibre
points are (e^{i(s + t)}, e^{i(s - t)})/sqrt 2. The projection from (0, i) gives (cos(s+t), sin(s+t),
cos(s-t))/(sqrt 2 - sin(s-t)). These points lie on the torus of revolution with the radii sqrt 2 and 1. (a) The
circle s = 0 and the fibres t = 0, pi/8, ..., 7 pi/8. (b) The image (e^{2it}/2, 0) on the sphere of radius 1/2.

The program checks the torus, the right angles and that t and t + pi lie on one fibre.
"""

import math

import numpy as np

from g8lcckit import Scene, grid, sphere
from g8rgeokit import parts
from mhb.figlib import FULL, figure

Q = math.sqrt(2)


def st(s, t):
    return np.array([math.cos(s + t), math.sin(s + t), math.cos(s - t)]) / (Q - math.sin(s - t))


def torus(u, v):
    return np.array([(Q + math.cos(u)) * math.cos(v), (Q + math.cos(u)) * math.sin(v), math.sin(u)])


def in_torus(p):
    return (np.hypot(p[:, 0], p[:, 1]) - Q) ** 2 + p[:, 2] ** 2 < 1 - 1e-9


def in_ball(p):
    return np.sum(p * p, axis=1) < 0.25 - 1e-9


def base(t):
    return 0.5 * np.array([math.cos(2 * t), math.sin(2 * t), 0])


for t in np.linspace(0, 6, 13):
    p = st(0, t)
    assert abs((math.hypot(p[0], p[1]) - Q) ** 2 + p[2] ** 2 - 1) < 1e-12
    d1 = st(1e-6, t) - st(-1e-6, t)
    d2 = st(0, t + 1e-6) - st(0, t - 1e-6)
    assert abs(d1 @ d2) / np.linalg.norm(d1) / np.linalg.norm(d2) < 1e-8
    assert np.linalg.norm(st(math.pi, t) - st(0, t + math.pi)) < 1e-12
    assert np.linalg.norm(base(t) - base(t + math.pi)) < 1e-12
ALT = ("On the left a pale torus in space with a thick circle on it, dashed where the torus hides it, and thin curves "
       "that cross the thick circle at right angles. On the right a sphere with a thick great circle, dashed on the "
       "far side, and points on its near half.")


def thick(ax, cam, pts, inside):
    """The thick circle, dashed where the surface hides it."""
    for seen, piece in parts(cam, pts, inside):
        ax.path(piece, color="accent", width=2.0 if seen else 0.9, dash="solid" if seen else "dashed")


@figure("g8-rgeo-horizontal", size=(FULL, 2.6), panels=2, ratios=(1.4, 1.0), share=False, view=(20, 62), alt=ALT)
def picture(a, b):
    ts = np.linspace(0, 2 * math.pi, 121)
    s = Scene(a)
    s.surface(grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 20, 40), color="light", width=0.03, k=(0.35, 0.95))
    s.draw()
    for k in range(8):
        for seen, piece in parts(s.cam, [st(u, math.pi * k / 8) for u in ts], in_torus):
            if seen:
                a.path(piece, color="muted", width=0.9)
    thick(a, s.cam, [st(0, u) for u in ts], in_torus)
    for k in range(16):
        p = st(0, math.pi * k / 8)
        if parts(s.cam, [p, p], in_torus)[0][0]:
            a.point(p, r=1.5)
    a.caption = r"$S^3$"
    s = Scene(b)
    s.surface(0.5 * grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.03, k=(0.35, 0.95))
    s.draw()
    thick(b, s.cam, [base(u / 2) for u in ts], in_ball)
    for k in range(8):
        p = base(math.pi * k / 8)
        if parts(s.cam, [p, p], in_ball)[0][0]:
            b.point(p, r=1.5)
    b.caption = r"$\mathbb{CP}^1$"
