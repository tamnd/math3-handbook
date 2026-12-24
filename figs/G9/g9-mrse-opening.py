"""G9, Chapter 6, fig:mrse-opening. A standing torus in five levels of water, with the four critical points of the height.

The torus is ((R + r cos u) sin v, r sin u, (R + r cos u) cos v) with R = 1 and r = 0.42, seen in an orthographic
projection from a point a little above and beside its axis. The front faces are painted from back to front, and the part
with height <= a is tinted. A line on the torus is visible at a point if the ray to the eye meets no other point of the
torus. The program checks the critical points and counts the pieces of the level curves: 1, 2, one curve with a double
point, 1 and 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

R, r = 1.0, 0.42
TURN, UP = math.radians(38), math.radians(20)
EYE = np.array([math.cos(UP) * math.sin(TURN), math.cos(UP) * math.cos(TURN), math.sin(UP)])
RIGHT = np.array([-math.cos(TURN), math.sin(TURN), 0.0])
TOP = np.cross(EYE, RIGHT)
TOP = TOP * np.sign(TOP[2])
TAU = 2 * math.pi
LEVELS = [-0.95, 0.05, R - r, 1.0, None]
CRITICAL = [np.array([0, 0, z]) for z in (-R - r, -R + r, R - r, R + r)]


def torus(u, v):
    q = R + r * np.cos(u)
    return np.stack([q * np.sin(v), r * np.sin(u), q * np.cos(v)], axis=-1)


def normal(u, v):
    return np.stack([np.cos(u) * np.sin(v), np.sin(u), np.cos(u) * np.cos(v)], axis=-1)


def flat(p):
    p = np.asarray(p, float)
    return np.stack([p @ RIGHT, p @ TOP], axis=-1)


def inside(p):
    return (np.hypot(p[..., 0], p[..., 2]) - R) ** 2 + p[..., 1] ** 2 - r * r


STEPS = np.linspace(0.02, 3.2, 640)


def visible(p):
    """Whether the ray from the point p of the torus to the eye stays outside the torus."""
    return bool(np.all(inside(p + STEPS[:, None] * EYE) > -2e-3))


for z, (u, v) in zip(CRITICAL, [(0, math.pi), (math.pi, math.pi), (math.pi, 0), (0, 0)]):
    assert np.allclose(torus(u, v), z)
    e = 1e-5
    assert abs(torus(u + e, v)[2] - torus(u - e, v)[2]) < 1e-9 and abs(torus(u, v + e)[2] - torus(u, v - e)[2]) < 1e-9


def level(a):
    """The curves of height a, as polylines: for each u with |a| <= R + r cos u the two angles v = +- arccos."""
    def v_of(u):
        return np.arccos(np.clip(a / (R + r * np.cos(u)), -1, 1))
    c = (abs(a) - R) / r                     # the height a is reached where cos u >= c
    if c <= -1 + 1e-9:                       # all u: two closed curves
        u = np.linspace(-math.pi, math.pi, 181)
        return [torus(u, v_of(u)), torus(u, -v_of(u))]
    w = math.acos(c)
    u = w * np.sin(np.linspace(-math.pi / 2, math.pi / 2, 121))
    return [np.concatenate([torus(u, v_of(u)), torus(u[::-1], -v_of(u[::-1]))])]


assert [len(level(a)) for a in LEVELS[:4]] == [1, 2, 2, 1]
DOUBLE = level(R - r)
assert min(np.linalg.norm(DOUBLE[0] - CRITICAL[2], axis=1)) < 1e-6 > min(np.linalg.norm(DOUBLE[1] - CRITICAL[2], axis=1))


def pieces(curve):
    """The polyline cut into (visible, points) pieces."""
    flags = [visible(p) for p in curve]
    out, start = [], 0
    for i in range(1, len(curve)):
        if flags[i] != flags[start]:
            out.append((flags[start], curve[start:i + 1]))
            start = i
    out.append((flags[start], curve[start:]))
    return [(f, p) for f, p in out if len(p) > 1]


V = np.linspace(0, TAU, 241)
_u = np.arctan2(-(EYE[0] * np.sin(V) + EYE[2] * np.cos(V)), EYE[1])
OUTLINE = [piece for k in (0, math.pi) for piece in pieces(torus(_u + k, V)) if piece[0]]
for k in (0, math.pi):
    assert np.allclose(normal(_u + k, V) @ EYE, 0)

NU, NV = 16, 36
QUADS = []
for i in range(NU):
    for j in range(NV):
        us, vs = TAU * np.array([i, i + 1, i + 1, i]) / NU, TAU * np.array([j, j, j + 1, j + 1]) / NV
        if max(normal(us, vs) @ EYE) > 0:
            QUADS.append(torus(us, vs))
QUADS.sort(key=lambda q: float((q @ EYE).mean()))


def below(q, a):
    """The part of the polygon q with height <= a."""
    out = []
    for p, n in zip(q, np.roll(q, -1, axis=0)):
        if p[2] <= a:
            out.append(p)
        if (p[2] <= a) != (n[2] <= a):
            out.append(p + (a - p[2]) / (n[2] - p[2]) * (n - p))
    return np.array(out)


BLUE, WHITE = tint("series1", 0.72), "white"
ALT = ("Five pictures of a torus that stands upright, with water at five levels. In the first the part under water is a "
       "disc at the bottom. In the second it is an annulus. In the third the water touches the highest point of the hole, "
       "and the level curve has a double point there. In the fourth it is a torus with a hole at the top. In the last the "
       "whole torus is under water. Four points are marked: the lowest point, the two ends of the hole and the highest point.")


@figure("g9-mrse-opening", size=(FULL, 1.45), panels=5, alt=ALT)
def opening(*axes):
    for ax, a in zip(axes, LEVELS):
        ax.view(-1.36, 1.36, -1.52, 1.52)
        top = 9.0 if a is None else a
        shown = []
        for q in QUADS:                      # a dry face is painted only where it hides a wet one behind it
            f, w, z = flat(q), below(q, top), float((q @ EYE).mean())
            if q[:, 2].max() > top and any(np.all(f.max(0) > s[0]) and np.all(f.min(0) < s[1]) and z > s[2] + 0.3 for s in shown):
                ax.polygon(f, fill=WHITE, color=WHITE, width=0.1)
            if len(w) > 2:
                g = flat(w)
                ax.polygon(g, fill=BLUE, color=BLUE, width=0.25)
                shown.append((g.min(0) + 0.02, g.max(0) - 0.02, z))
        for _, p in OUTLINE:
            ax.path(flat(p), color="ink", width=0.8)
        if a is not None:
            for c in level(a):
                for seen, p in pieces(c):
                    ax.path(flat(p), color="series1", width=1.2 if seen else 0.5, dash="solid" if seen else "dotted")
        for p in CRITICAL:
            ax.point(flat(p), color="series2", r=1.6, hollow=not visible(p + 1e-6 * EYE))
