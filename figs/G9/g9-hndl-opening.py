"""G9, Chapter 7, fig:hndl-opening. The four handles D^k x D^(3-k) of dimension 3.

The part S^(k-1) x D^(3-k) of the surface, which is glued, is dark. (a) k = 0, a ball. (b) k = 1, a beam with the two dark ends.
(c) k = 2, a plate with a dark rim. (d) k = 3, a dark ball. The program checks the dark part of each patch from the
coordinates (x, y) of D^k x D^(3-k): it is dark exactly if |x| = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU = 2 * math.pi
CAM = Camera(-62, 24)
LIGHT = CAM.eye + 0.9 * CAM.up - 0.6 * CAM.right
LIGHT /= np.linalg.norm(LIGHT)


def ball(r):
    us, vs = np.linspace(0, TAU, 41), np.linspace(-math.pi / 2, math.pi / 2, 21)
    out = []
    for u0, u1 in zip(us[:-1], us[1:]):
        for v0, v1 in zip(vs[:-1], vs[1:]):
            q = r * np.array([(math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v))
                              for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))])
            um, vm = (u0 + u1) / 2, (v0 + v1) / 2
            out.append((q, np.array([math.cos(vm) * math.cos(um), math.cos(vm) * math.sin(um), math.sin(vm)])))
    return out


def drum(r, half, axis):
    """The patches (points, normal, on the side) of the cylinder of radius r around the axis."""
    e = np.roll(np.eye(3), -axis - 1, axis=0)                 # e[2] is the axis
    ts = np.linspace(0, TAU, 65)
    out = []
    for a, b in zip(ts[:-1], ts[1:]):
        p, q = (r * (math.cos(t) * e[0] + math.sin(t) * e[1]) for t in (a, b))
        m = (a + b) / 2
        out.append((np.array([p - half * e[2], q - half * e[2], q + half * e[2], p + half * e[2]]),
                    math.cos(m) * e[0] + math.sin(m) * e[1], True))
    for s in (-1, 1):
        out.append((np.array([r * (math.cos(t) * e[0] + math.sin(t) * e[1]) + s * half * e[2] for t in ts[:-1]]),
                    s * e[2], False))
    return out


BEAM, PLATE = drum(0.42, 1.0, 0), drum(1.0, 0.22, 2)
for q, _, side in BEAM:                                        # x is the first coordinate, and the ends are |x| = 1
    assert np.allclose(np.abs(q[:, 0]), 1) and (np.ptp(q[:, 0]) < 1e-12) == (not side)
for q, _, side in PLATE:                                       # x is (first, second), and the rim is |x| = 1
    assert np.allclose(np.hypot(q[:, 0], q[:, 1]), 1) and (np.ptp(q[:, 2]) > 0.4) == side

ALT = ("Four solid bodies in a row. A light ball. A light horizontal beam with two dark round ends. A light round plate with a "
       "dark rim. A dark ball.")


def colour(n, dark):
    x = max(0.0, float(n @ LIGHT))
    return tint("series1", 0.45 * x) if dark else tint("muted", 0.70 + 0.24 * x)


def draw(ax, patches):
    ax.camera = CAM
    for q, n, dark in sorted(patches, key=lambda it: CAM.depth(it[0].mean(axis=0))):
        if n @ CAM.eye > 0:
            c = colour(n, dark)
            ax.path(q, color=c, width=0.2, closed=True, fill=c)


@figure("g9-hndl-opening", size=(FULL, 1.45), panels=4, cols=4, share=True, alt=ALT)
def opening(a, b, c, d):
    draw(a, [(q, n, False) for q, n in ball(0.8)])
    draw(b, [(q, n, not side) for q, n, side in BEAM])
    draw(c, [(q, n, side) for q, n, side in PLATE])
    draw(d, [(q, n, True) for q, n in ball(0.8)])
