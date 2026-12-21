"""G4, Chapter 6, fig:vbd-normal.

Two panels. (a) The trefoil knot k(t) = (sin t + 2 sin 2t, cos t - 2 cos 2t, -sin 3t), with a normal frame V (blue),
Z (orange) at sixteen points and the tube of radius 0.3 round it. The frame is built by moving a unit normal along the
knot with the least turning (subtract the tangent part, then normalize, at 1440 steps), and then turning it back
about the tangent by a share of the angle by which it fails to close, so that it comes back to itself.
(b) The core circle (2 cos t, 2 sin t, 0) of the Möbius surface @eq:vbd-mobius-surface with its normal vector
n(t) = (cos(t/2) cos t, cos(t/2) sin t, sin(t/2)), the derivative in s at s = 0, at sixteen points, and the surface
for |s| <= 0.7 faint behind it.

The program checks that V and Z are orthonormal and normal to the knot at each step, that the frame closes up,
that each point of the tube at distance 0.3 has its nearest point of the knot at its own foot (so the tube of
radius 0.3 has no self-crossing), and that n(t) is normal to the circle with n(t + 2 pi) = -n(t).
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation
from mhb.figlib import FULL, figure


def knot(t):
    return np.array([math.sin(t) + 2 * math.sin(2 * t), math.cos(t) - 2 * math.cos(2 * t), -math.sin(3 * t)])


def tangent(t, h=1e-6):
    d = (knot(t + h) - knot(t - h)) / (2 * h)
    return d / np.linalg.norm(d)


N = 1440
TS = np.linspace(0, 2 * math.pi, N + 1)
T = [tangent(t) for t in TS]
V = [np.cross(T[0], [0.0, 0.0, 1.0])]
V[0] /= np.linalg.norm(V[0])
for k in range(1, N + 1):
    w = V[-1] - (V[-1] @ T[k]) * T[k]
    V.append(w / np.linalg.norm(w))
GAP = math.atan2(np.cross(V[N], V[0]) @ T[0], V[N] @ V[0])
V = [rotation(T[k], GAP * k / N) @ V[k] for k in range(N + 1)]
Z = [np.cross(T[k], V[k]) for k in range(N + 1)]
assert np.linalg.norm(V[N] - V[0]) < 1e-6
for k in range(0, N + 1, 7):
    assert abs(V[k] @ T[k]) < 1e-9 and abs(V[k] @ V[k] - 1) < 1e-9 and abs(Z[k] @ V[k]) < 1e-9
R = 0.3
CURVE = np.array([knot(t) for t in TS[:-1]])
for k in range(0, N, 12):
    for a in np.linspace(0, 2 * math.pi, 12, endpoint=False):
        x = knot(TS[k]) + R * (math.cos(a) * V[k] + math.sin(a) * Z[k])
        d = np.linalg.norm(CURVE - x, axis=1)
        j = int(np.argmin(d))
        assert abs(d[j] - R) < 1e-3 and min(abs(j - k), N - abs(j - k)) <= 2
FR = [(knot(TS[k]), V[k], Z[k]) for k in range(0, N, N // 16)]
TUBE = np.array([[knot(TS[k]) + R * (math.cos(a) * V[k] + math.sin(a) * Z[k])
                  for a in np.linspace(0, 2 * math.pi, 13)] for k in range(0, N + 1, 12)])


def mob(t, s):
    r = 2 + s * math.cos(t / 2)
    return np.array([r * math.cos(t), r * math.sin(t), s * math.sin(t / 2)])


def nvec(t):
    return np.array([math.cos(t / 2) * math.cos(t), math.cos(t / 2) * math.sin(t), math.sin(t / 2)])


for t in np.linspace(0, 2 * math.pi, 17):
    assert np.allclose(nvec(t + 2 * math.pi), -nvec(t))
    assert abs(nvec(t) @ np.array([-math.sin(t), math.cos(t), 0])) < 1e-12
    assert np.allclose((mob(t, 1e-6) - mob(t, -1e-6)) / 2e-6, nvec(t), atol=1e-6)
M = grid(mob, 0, 2 * math.pi, -0.7, 0.7, 72, 4)
ALT = ("Two panels. On the left, a knotted closed curve with three loops inside a thin transparent tube, with a pair "
       "of short arrows, blue and orange, at sixteen points of the curve, at right angles to it. On the right, a circle "
       "inside a faint twisted band, with arrows at sixteen points that turn over slowly as they go round, so that "
       "the last arrow points nearly opposite to the first.")


@figure("g4-vbd-normal", size=(FULL, 2.5), panels=2, view=(-60, 35), share=False, alt=ALT)
def normal(a, b):
    s = Scene(a)
    s.surface(TUBE, color="series4", edge="series4", width=0.03, k=(0.55, 0.92), opacity=0.45)
    s.curve(CURVE[::4].tolist() + [CURVE[0]], color="ink", width=0.8, bias=0.0)
    for p, v, z in FR:
        s.arrow(p, p + 0.7 * v, color="series1", width=0.7, bias=0.1)
        s.arrow(p, p + 0.7 * z, color="series2", width=0.7, bias=0.1)
    s.draw()
    s = Scene(b)
    s.surface(M, color="muted", edge="muted", width=0.03, k=(0.75, 0.93), opacity=0.4)
    s.curve([mob(t, 0) for t in np.linspace(0, 2 * math.pi, 121)], color="ink", width=0.8)
    for t in np.linspace(0, 2 * math.pi, 16, endpoint=False):
        p = mob(t, 0)
        s.arrow(p, p + 0.7 * nvec(t), color="series1", width=0.7, bias=0.1)
    s.draw()
    b.label(mob(0, 0) + 0.7 * nvec(0), "\\mathbf{n}(0)", pos="right", size="footnotesize")
