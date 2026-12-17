"""N10, Chapter 3, fig:stm-saddle-cycle. Stable and unstable manifolds of two saddle cycles in space.

(a) The cycle r = 1, z = 0 of r' = 0.1 r (1 - r^2), theta' = 1, z' = 0.1 z (ex:hgr-saddle-cycle): the stable
manifold near it is the annulus z = 0, 0.65 <= r <= 1.35, and the unstable manifold the cylinder r = 1, |z| <= 0.35.
(b) The twisted cycle of eq:stm-twisted, with u = r - 1. The program integrates the linear (u, z) system over one
turn with RK4 (2000 steps), checks the monodromy matrix against diag(-e^{-0.4 pi}, -e^{0.2 pi}) (the multipliers
-0.2846 and -1.8745), and checks that the solutions started at (1, 0) and (0, 1) stay on the lines through
(cos(theta/2), sin(theta/2)) and (-sin(theta/2), cos(theta/2)), the rulings of the two Moebius bands.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

J = np.array([[0.0, -1.0], [1.0, 0.0]])


def B(t):
    S = np.array([[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]])
    return 0.5 * J - 0.05 * np.eye(2) - 0.15 * S


def rk4(v, n=2000):
    h, t, out = 2 * math.pi / n, 0.0, [v]
    for _ in range(n):
        k1 = B(t) @ v
        k2 = B(t + h / 2) @ (v + h / 2 * k1)
        k3 = B(t + h / 2) @ (v + h / 2 * k2)
        k4 = B(t + h) @ (v + h * k3)
        v = v + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        out.append(v)
    return out


SU, UZ = rk4(np.array([1.0, 0.0])), rk4(np.array([0.0, 1.0]))
M = np.column_stack([SU[-1], UZ[-1]])
assert np.allclose(M, np.diag([-math.exp(-0.4 * math.pi), -math.exp(0.2 * math.pi)]), atol=1e-9)
assert round(M[0, 0], 4) == -0.2846 and round(M[1, 1], 4) == -1.8745
for k in range(0, 2001, 50):
    t = 2 * math.pi * k / 2000
    es, eu = np.array([math.cos(t / 2), math.sin(t / 2)]), np.array([-math.sin(t / 2), math.cos(t / 2)])
    assert abs(float(np.dot(SU[k], eu))) < 1e-9 and abs(float(np.dot(UZ[k], es))) < 1e-9
    assert abs(np.linalg.norm(SU[k]) - math.exp(-0.2 * t)) < 1e-9
    assert abs(np.linalg.norm(UZ[k]) - math.exp(0.1 * t)) < 1e-9

NT, W = 48, 0.35


def pt(t, u, z):
    return (math.cos(t) * (1 + u), math.sin(t) * (1 + u), z)


def band(dirf):
    """Quads (each half split at the cycle, where the bands meet) of the band swept by the segment {s dirf(t) : |s| <= W} in the (u, z) half-plane at angle t."""
    quads = []
    for i in range(NT):
        t0, t1 = 2 * math.pi * i / NT, 2 * math.pi * (i + 1) / NT
        d0, d1 = dirf(t0), dirf(t1)
        for s0, s1 in ((-W, 0.0), (0.0, W)):
            quads.append([pt(t0, *(s0 * d0)), pt(t0, *(s1 * d0)), pt(t1, *(s1 * d1)), pt(t1, *(s0 * d1))])
    return quads


FLAT = [lambda t: np.array([1.0, 0.0]), lambda t: np.array([0.0, 1.0])]
TWIST = [lambda t: np.array([math.cos(t / 2), math.sin(t / 2)]),
         lambda t: np.array([-math.sin(t / 2), math.cos(t / 2)])]
# a Moebius band: the ruling at t = 2 pi is the ruling at t = 0 turned end for end
for d in TWIST:
    assert np.allclose(d(2 * math.pi), -d(0))
CYC = [pt(2 * math.pi * k / NT, 0, 0) for k in range(NT + 1)]

ALT = ("Two panels in space, each with a black circle. Left: a flat grey ring around the circle, the stable "
       "manifold, and an accent vertical cylinder strip through the circle, the unstable manifold. Right: a grey "
       "band and an accent band through the same circle, each turning half a turn about the circle as it goes "
       "around, so that both are Moebius bands, crossing each other along the circle at right angles.")


CAM = Camera(-55, 30)


def scene(ds, du):
    """Quads and band edges as (depth, kind, points), for drawing from back to front."""
    items = []
    for d, fill in ((ds, tint("muted", 0.7)), (du, tint("accent", 0.6))):
        for q in band(d):
            items.append((float(CAM.depth(np.mean(q, axis=0))), "fill", q, fill))
    for d, col in ((ds, "muted"), (du, "accent")):
        for s in (-W, W):
            E = [pt(2 * math.pi * k / NT, *(s * d(2 * math.pi * k / NT))) for k in range(NT + 1)]
            for p, q in zip(E, E[1:]):
                items.append((float(CAM.depth(np.mean([p, q], axis=0))) + 1e-3, "edge", [p, q], col))
    return sorted(items, key=lambda it: it[0])


@figure("n10-stm-saddle-cycle", size=(FULL, 2.5), panels=2, view=(-55, 30), alt=ALT)
def saddle_cycle(a, b):
    for c, (ds, du), cap in ((a, FLAT, "positive multipliers"), (b, TWIST, "negative multipliers")):
        for _, kind, pts, col in scene(ds, du):
            if kind == "fill":
                c.path(pts, color=None, closed=True, fill=col, opacity=0.85)
            else:
                c.path(pts, color=col, width=style.CONSTR)
        c.path(CYC, color="ink", width=style.CURVE)
        c.caption = cap
