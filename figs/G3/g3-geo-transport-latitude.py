"""G3, Chapter 8, fig:geo-transport-latitude.

Left: a tangent vector of the unit sphere carried by parallel transport once around the circle of latitude v0 = 0.6,
drawn at twelve points, with the cone that touches the sphere along the circle. Right: the cone cut along a
generator and laid flat. It is a sector of radius cot v0 and angle 2 pi sin v0, and in the plane the transported
vectors are all parallel.

The method: the program finds the field by the Runge-Kutta method for the transport equations (alg:geo-transport)
and checks it against the closed form, a rotation by -t sin v0 in the orthonormal frame (x_u / |x_u|, x_v). It also
checks that the vectors laid flat on the sector are all equal, to 1e-8.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import SPHERE_SYMBOLS, sphere, transport
from mhb.figlib import FULL, figure

V0 = 0.6
S = math.sin(V0)
L = math.cos(V0) / S
APEX = np.array([0.0, 0.0, 1 / S])
NT = 12
ts = np.linspace(0, 2 * math.pi, 1201)
AB = transport(SPHERE_SYMBOLS, lambda t: np.array([t, V0]), lambda t: np.array([1.0, 0.0]), [0.0, 1.0],
               2 * math.pi, 1200)
FRAME = AB * np.array([math.cos(V0), 1.0])   # the components in the orthonormal frame
for t, (A, B) in zip(ts, FRAME):
    assert abs(A - math.sin(t * S)) < 1e-9 and abs(B - math.cos(t * S)) < 1e-9
A0 = -math.pi / 2 - math.pi * S


def flat(t):
    a = A0 + t * S
    return L * np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]), -np.array(
        [math.cos(a), math.sin(a)])


FLAT = []
for t, (A, B) in zip(ts, FRAME):
    p, e1, e2 = flat(t)
    FLAT.append(A * e1 + B * e2)
FLAT = np.array(FLAT)
assert np.abs(FLAT - FLAT[0]).max() < 1e-8
IDX = [100 * k for k in range(NT + 1)]
ALT = ("Two panels. Left: a ball with a circle of latitude in its northern half and a cone resting on the ball along "
       "that circle. Short arrows tangent to the ball sit at twelve points of the circle; they turn slowly as one "
       "goes round, so the last arrow does not match the first. Right: the cone cut open and flattened into a fan "
       "shape; on its arc the same arrows all point the same way.")
H = 0.32


def x_u(t):
    return np.array([-math.sin(t), math.cos(t), 0.0])


def x_v(t):
    return np.array([-math.sin(V0) * math.cos(t), -math.sin(V0) * math.sin(t), math.cos(V0)])


VIEW = {"view": (-70, 18), "alt": ALT}


@figure("g3-geo-transport-latitude", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.1), share=False, **VIEW)
def transport_latitude(a, b):
    s = Scene(a)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18), color="light", edge="muted",
              width=0.03, k=(0.15, 0.7))

    def cone(u, w):
        p = sphere(u, V0)
        return p + w * (APEX - p)
    s.surface(grid(cone, 0, 2 * math.pi, 0, 1, 36, 6), color="series3", edge="series3", width=0.02,
              k=(0.75, 0.92), opacity=0.45)
    s.curve([sphere(t, V0) for t in ts[::10]], color="series1", width=1.1, bias=0.08)
    for i in IDX:
        t = ts[i]
        A, B = FRAME[i]
        p = sphere(t, V0)
        q = p + H * (A * x_u(t) + B * x_v(t))
        s.arrow(p, q, color="series3" if i == IDX[-1] else "series2", width=0.8, bias=0.12)
    s.dot(sphere(0, V0), r=0.035, bias=0.2)
    s.draw()
    b.camera = None
    arc = [flat(t)[0] for t in ts[::10]]
    b.region([np.zeros(2)] + arc, color="series3", k=0.85, edge="series3", width=0.4)
    b.curve(arc, color="series1", width=1.1)
    for i in IDX:
        p = flat(ts[i])[0]
        b.arrow(p, p + 0.45 * FLAT[i], color="series3" if i == IDX[-1] else "series2", width=0.8)
    b.point(np.zeros(2), r=1.4)
    b.angle(np.zeros(2), arc[0], arc[-1], label=r"2\pi\sin v_0", r=12)
