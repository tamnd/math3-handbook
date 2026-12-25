"""C8, Chapter 6, fig:rigb-polhodes. The polhodes of the body I = (1, 2, 3) on the sphere |M| = 1.

On the sphere 2E = M1^2 + M2^2/2 + M3^2/3. With d = 2E - 1/3 < 1/6 the curve is (2/3) M1^2 + (1/6) M2^2 = d, around the
third axis. With d = 1 - 2E < 1/2 it is (1/2) M2^2 + (2/3) M3^2 = d, around the first axis. For 2E = 1/2 the curve is
M1^2/2 = M3^2/6 (eq:rigb-separatrix), the two great circles in the planes M3 = +- sqrt(3) M1, which meet at the ends of
the middle axis. The program asserts that E is constant on every drawn curve, that the separatrices pass through the
ends of the middle axis, and that the small arrows have the direction of M' = M x Omega.
"""

import math

import numpy as np
from rigbkit import Scene, grid, sphere, visible_runs

from mhb.figlib import figure, style

I = np.array([1.0, 2.0, 3.0])
TS = np.linspace(0, 2 * math.pi, 361)


def two_e(m):
    return float(m @ (m / I))


def around3(d, sign):
    x, y = math.sqrt(1.5 * d) * np.cos(TS), math.sqrt(6 * d) * np.sin(TS)
    return np.stack([x, y, sign * np.sqrt(1 - x * x - y * y)], axis=1)


def around1(d, sign):
    y, z = math.sqrt(2 * d) * np.cos(TS), math.sqrt(1.5 * d) * np.sin(TS)
    return np.stack([sign * np.sqrt(1 - y * y - z * z), y, z], axis=1)


THIN = [(around3(d, s), d + 1 / 3) for d in (0.015, 0.055, 0.11, 0.155) for s in (1, -1)]
THIN += [(around1(d, s), 1 - d) for d in (0.04, 0.15, 0.3, 0.455) for s in (1, -1)]
for pts, e in THIN:
    assert max(abs(two_e(m) - e) for m in pts) < 1e-12
ARCS = []
for s in (1, -1):
    u = np.array([0.5 * s, 0, math.sqrt(3) / 2])
    ARCS.append(np.array([math.cos(t) * np.array([0, 1.0, 0]) + math.sin(t) * u for t in TS]))
for a in ARCS:
    assert max(abs(two_e(m) - 0.5) for m in a) < 1e-12
    assert np.allclose(a[0], (0, 1, 0)) and np.allclose(a[180], (0, -1, 0))

ALT = ("A shaded sphere with three axes M_1, M_2, M_3 through its center. Closed curves surround the end of the first axis "
       "and the end of the third axis. Four thick arcs, dashed on the back, run from one end of the "
       "second axis to the other and separate the families. Small arrows show the direction of the motion.")


@figure("c8-rigb-polhodes", size=(3.6, 3.3), view=(42, 30), alt=ALT)
def polhodes(c):
    s = Scene(c)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 72, 36), color="ink", edge=None, width=0,
              k=(0.8, 0.98))
    s.draw()
    eye = c.camera.eye
    c.path([math.cos(t) * c.camera.right + math.sin(t) * c.camera.up for t in TS[:-1]], color="muted",
           width=style.CONSTR, closed=True)
    for pts, _ in THIN:
        for piece, seen in visible_runs(pts, lambda p: p @ eye > 0):
            if seen and len(piece) > 2:
                c.path(piece, color="ink", width=0.6)
    for pts in ARCS:
        for piece, seen in visible_runs(pts, lambda p: p @ eye > 0):
            if seen:
                c.path(piece, color="accent", width=1.5)
            else:
                c.path(piece, color="accent", width=style.CTRL, dash="dashed")
    for pts, k in ((THIN[2][0], 20), (THIN[4][0], 70), (THIN[10][0], 60), (THIN[12][0], 100)):
        m, n = pts[k], pts[k + 3]
        v = np.cross(m, m / I)
        assert m @ eye > 0
        if v @ (n - m) < 0:
            m, n = n, m
        assert v @ (n - m) > 0.99 * np.linalg.norm(v) * np.linalg.norm(n - m)
        c.arrow(m, n, color="ink", width=0.8)
    for k, pos in enumerate(("below left", "below right", "above")):
        e = np.eye(3)[k]
        c.arrow(e, 1.45 * e, color="ink", width=style.VECTOR)
        c.label(1.45 * e, f"M_{k + 1}", pos=pos, gap=3)
