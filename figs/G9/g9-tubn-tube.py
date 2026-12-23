"""G9, Chapter 5, fig:tubn-tube. The normal bundle of a curve in a sphere, and a tube.

S is the curve with the longitude u and the latitude 0.32 sin(2 u) on the unit sphere M. The tube sends the fibre at z to
the open arc of length 0.6 with the middle z on the great circle that is orthogonal to S at z. (a) The bundle, drawn as a
cylinder over S. (b) The images of the fibres on M. The program checks that they are orthogonal to S, that they lie on the
sphere, and that no two of the drawn arcs come closer than 0.03.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU, C = 2 * math.pi, 0.3


def curve(u):
    w = 0.32 * math.sin(2 * u)
    return np.array([math.cos(w) * math.cos(u), math.cos(w) * math.sin(u), math.sin(w)])


def normal(u):
    d = (curve(u + 1e-5) - curve(u - 1e-5)) / 2e-5
    n = np.cross(curve(u), d / np.linalg.norm(d))
    assert abs(n @ d) < 1e-6 and abs(n @ curve(u)) < 1e-6
    return n


def fibre(u, s):
    """The point at the distance s from curve(u) on the normal great circle."""
    return math.cos(s) * curve(u) + math.sin(s) * normal(u)


US = np.linspace(0, TAU, 41)[:-1]
ARCS = [np.array([fibre(u, s) for s in np.linspace(-C, C, 9)]) for u in US]
assert all(np.allclose(np.linalg.norm(a, axis=1), 1) for a in ARCS)
for i in range(len(ARCS)):
    for j in range(i):
        assert np.linalg.norm(ARCS[i][:, None] - ARCS[j][None], axis=2).min() > 0.03

ALT = ("Two panels. On the left, a wavy closed curve with a wall of upright segments, one through each point of the curve. On "
       "the right, a sphere with the same wavy curve on it and short arcs across the curve, which do not meet each other.")


def lit(cam):
    light = cam.eye + 0.8 * cam.up - 0.5 * cam.right
    return light / np.linalg.norm(light)


@figure("g9-tubn-tube", size=(FULL * 0.85, 2.1), panels=2, alt=ALT)
def tube(a, b):
    a.camera = cam = Camera(-60, 24)
    light = lit(cam)
    base = lambda u: np.array([math.cos(u), math.sin(u), 0.32 * math.sin(2 * u)])
    up, h = np.array([0, 0, 1.0]), 0.42
    ts = np.linspace(0, TAU, 81)
    items = []
    for k, (t0, t1) in enumerate(zip(ts[:-1], ts[1:])):
        q = np.array([base(t0) - h * up, base(t1) - h * up, base(t1) + h * up, base(t0) + h * up])
        n = np.array([math.cos((t0 + t1) / 2), math.sin((t0 + t1) / 2), 0])
        depth = cam.depth(np.array([math.cos(t0), math.sin(t0), 0]))
        items.append((depth, q, tint("series2", 0.88 - 0.3 * abs(float(n @ light))), None))
        items.append((depth + 0.12, np.array([base(t0), base(t1)]), "series1", 1.5))
        if k % 2 == 0:
            items.append((depth + 0.09, np.array([base(t0) - h * up, base(t0) + h * up]), "series2", 0.7))
    for _, q, colour, width in sorted(items, key=lambda it: it[0]):
        if width is None:
            a.path(q, color=colour, width=0.2, closed=True, fill=colour)
        else:
            a.path(q, color=colour, width=width)

    b.camera = cam = Camera(-60, 24)
    light = lit(cam)
    us, vs = np.linspace(0, TAU, 49), np.linspace(-math.pi / 2, math.pi / 2, 25)
    ball = lambda u, v: np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])
    for u0, u1 in zip(us[:-1], us[1:]):
        for v0, v1 in zip(vs[:-1], vs[1:]):
            n = ball((u0 + u1) / 2, (v0 + v1) / 2)
            if n @ cam.eye > -0.12:
                fill = tint("muted", 0.9 - 0.32 * max(0.0, float(n @ light)))
                b.path([ball(u0, v0), ball(u1, v0), ball(u1, v1), ball(u0, v1)], color=fill, width=0.2, closed=True, fill=fill)
    for arc in ARCS:
        seen = [p for p in arc if p @ cam.eye > 0]
        if len(seen) > 1:
            b.path(seen, color="series2", width=0.9)
    run = []
    line = [curve(u) for u in np.linspace(0, 2 * TAU, 481)]
    start = next(i for i in range(1, 300) if line[i] @ cam.eye > 0 >= line[i - 1] @ cam.eye)
    for p in line[start:start + 241]:
        if p @ cam.eye > 0:
            run.append(p)
        elif len(run) > 1:
            b.path(run, color="series1", width=1.5)
            run = []
        else:
            run = []
    if len(run) > 1:
        b.path(run, color="series1", width=1.5)
