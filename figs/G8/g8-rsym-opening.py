"""G8, Chapter 11, fig:rsym-opening.

A flag F near a point p and its image under exp_p(v) -> exp_p(-v), for the sphere, the plane and the disc model of the
hyperbolic plane. The flag is the same set of tangent vectors at p in the three panels. Four geodesics go through p.

The program checks on the sphere and in the disc that the map keeps the distances between the points of the flag.
"""

import cmath
import math

import numpy as np

from g8chadkit import Disc, dist
from g8rsymkit import flag, rot
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint
from rmetkit import Scene, grid, sphere

DIRS = [20, 65, 110, 155]
BASE = 0.62 * np.array([math.cos(math.radians(20)), math.sin(math.radians(20))])
POLE, CLOTH = [BASE + q @ rot(6).T for q in flag()]
ALL = np.vstack([POLE, CLOTH])
P = np.array([math.cos(0.42) * math.cos(-1.0), math.cos(0.42) * math.sin(-1.0), math.sin(0.42)])
E1 = np.array([math.sin(1.0), math.cos(1.0), 0.0])
E2 = np.cross(P, E1)


def exps(v):
    r = math.hypot(*v)
    return P if r < 1e-12 else math.cos(r) * P + math.sin(r) / r * (v[0] * E1 + v[1] * E2)


def expd(v):
    r = math.hypot(*v)
    return cmath.rect(math.tanh(r / 2), math.atan2(v[1], v[0]))


for a in ALL[::3]:
    for b in ALL[::4]:
        assert abs(exps(a) @ exps(b) - exps(-a) @ exps(-b)) < 1e-12
        if abs(a - b).max() > 1e-9:
            assert abs(dist(expd(a), expd(b)) - dist(expd(-a), expd(-b))) < 1e-9
ALT = ("Three panels: a sphere, a square and a disc. In each one four curves go through a middle point, and two small "
       "flags lie on opposite sides of the point, one upside down.")


def ray(deg, r):
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


def flags(ax, f):
    for s in (1, -1):
        ax.path([f(s * q) for q in CLOTH], color="series2", width=0.8, closed=True, fill=tint("series2", 0.55))
        ax.path([f(s * q) for q in POLE], color="ink", width=1.3)


@figure("g8-rsym-opening", size=(FULL, 1.9), panels=3, share=False, view=(-62, 27), alt=ALT)
def picture(a, b, c):
    s = Scene(a)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24), color="muted", edge="muted", width=0.05,
              k=(0.7, 0.96))
    s.draw()
    for d in DIRS:
        a.path([exps(ray(d, r)) for r in np.linspace(-1.42, 1.42, 61)], color="series1", width=1.0)
    flags(a, exps)
    a.point(P, "p", pos="below", r=1.6, gap=5)
    b.camera = None
    w = 1.45
    b.region([(-w, -w), (w, -w), (w, w), (-w, w)], color="muted", k=0.9, edge="muted", width=0.5)
    for d in DIRS:
        u = ray(d, 1.0)
        u = u * w / abs(u).max()
        b.path([-u, u], color="series1", width=1.0)
    flags(b, lambda q: q)
    b.point((0, 0), "p", pos="below", r=1.6, gap=5)
    disc = Disc(c)
    for d in DIRS:
        z = cmath.rect(1.0, math.radians(d))
        disc.path([-z, z], color="series1", width=1.0)
    flags(c, lambda q: (expd(q).real, expd(q).imag))
    disc.dot(0j, "p", pos="below", r=1.6, gap=5)
