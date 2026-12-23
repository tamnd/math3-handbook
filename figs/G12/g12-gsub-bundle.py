"""G12, Chapter 3, fig:gsub-bundle.

(a) The frames (v, w) of the tangent planes along a circle of latitude, with v along the circle. (b) The torus of all
frames over this circle. The horizontal curve is the choice in (a), drawn where it is in front. The vertical circle is one fiber.

The program checks that (v, w, p) is a rotation at each point and that the frames are continuous around the circle.
"""

import math

import numpy as np

from g12glieakit import Scene
from mhb.figlib import FULL, figure

LAT = math.radians(15)


def frame(t):
    p = np.array([math.cos(LAT) * math.cos(t), math.cos(LAT) * math.sin(t), math.sin(LAT)])
    v = np.array([-math.sin(t), math.cos(t), 0.0])
    return v, np.cross(p, v), p


for t in np.linspace(0, 2 * math.pi, 50):
    m = np.column_stack(frame(t))
    assert np.allclose(m.T @ m, np.eye(3)) and math.isclose(np.linalg.det(m), 1)
    assert np.linalg.norm(m - np.column_stack(frame(t + 0.01))) < 0.03
assert np.allclose(np.column_stack(frame(0)), np.column_stack(frame(2 * math.pi)))
AZ, EL = -70, 36
EYE = np.array([math.cos(math.radians(EL)) * math.cos(math.radians(AZ)),
                math.cos(math.radians(EL)) * math.sin(math.radians(AZ)), math.sin(math.radians(EL))])
ALT = ("On the left a sphere with a circle of latitude. At five points of the circle there are two short arrows, one along "
       "the circle and one toward the north pole. On the right a torus with a curve around its outside and a circle "
       "around its tube.")


@figure("g12-gsub-bundle", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.25), share=False, view=(AZ, EL), alt=ALT)
def bundle(l, r):
    l.circle((0, 0), 1.0, color="muted", width=0.8)
    ts = np.linspace(0, 2 * math.pi, 145)
    for a, b in zip(ts[:-1], ts[1:]):
        p, q = frame(a)[2], frame(b)[2]
        if (p + q) @ EYE > 0:
            l.path([p, q], color="ink", width=0.9)
        elif round(a / ts[1]) % 4 < 2:
            l.path([p, q], color="muted", width=0.6)
    for d in (-136, -103, -70, -37, -4):
        v, w, p = frame(math.radians(d))
        assert p @ EYE > 0
        l.path([p, p + 0.36 * v], color="accent", width=1.0, arrow="->")
        l.path([p, p + 0.36 * w], color="ink", width=1.0, arrow="->")
        l.point(p, r=1.4)
    v, w, p = frame(math.radians(-70))
    l.label(p, "p", pos="below", gap=4)
    l.label(p + 0.36 * w, "w", pos="above", gap=3)
    l.label(p + 0.36 * v, "v", pos="below", gap=4, color="accent")
    big, tube = 1.0, 0.42
    f = lambda a, b: ((big + tube * math.cos(b)) * math.cos(a), (big + tube * math.cos(b)) * math.sin(a), tube * math.sin(b))
    s = Scene(r)
    s.surface(f, np.linspace(0, 2 * math.pi, 49), np.linspace(0, 2 * math.pi, 19), "ink", k=(0.7, 0.96))
    seen = np.radians(np.linspace(AZ - 86, AZ + 86, 73))
    assert all(np.array([math.cos(a), math.sin(a), 0.0]) @ EYE > 0 for a in seen)
    s.curve([f(a, 0.0) for a in seen], bias=0.15, color="accent", width=1.6)
    s.curve([f(math.radians(-52), b) for b in np.linspace(0, 2 * math.pi, 73)], bias=0.06, color="ink", width=1.4)
    s.draw()
