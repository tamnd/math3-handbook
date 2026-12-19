"""G4, Chapter 9, fig:stk-opening.

Three panels. (a) The Moebius band r(u, v) = ((2 + v cos(u/2)) cos u, (2 + v cos(u/2)) sin u, v sin(u/2)),
|v| <= 1/2, with the unit normal N(u, 0) = r_u x r_v / |r_u x r_v| drawn at eight points of the central circle and
again at u = 2 pi, where it comes back as -N(0, 0). (b) The unit sphere with the outward normal at a few points and
a small circle about a point of the front, run counterclockwise seen from outside. (c) The closed unit disc with its
boundary circle run counterclockwise, and at the point (cos 1, sin 1) the outward normal N first and the tangent v
second.

The program checks that N(2 pi, 0) = -N(0, 0), that the normal turns continuously (consecutive normals at the
sample points have a positive dot product), that the small circle on the sphere has the orientation of the outward
normal (det(p, c', c'') > 0 in the sense of turning), and that det(N, v) = 1 on the disc.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, tangent_frame
from mhb.figlib import FULL, figure


def mob(u, v):
    w = 2 + v * math.cos(u / 2)
    return np.array([w * math.cos(u), w * math.sin(u), v * math.sin(u / 2)])


def mob_normal(u):
    h = 1e-6
    ru = (mob(u + h, 0) - mob(u - h, 0)) / (2 * h)
    rv = (mob(u, h) - mob(u, -h)) / (2 * h)
    n = np.cross(ru, rv)
    return n / np.linalg.norm(n)


US = [k * math.pi / 4 for k in range(9)]
NS = [mob_normal(u) for u in US]
assert np.allclose(NS[8], -NS[0], atol=1e-8)
assert all(NS[k] @ NS[k + 1] > 0.3 for k in range(8))
BAND = grid(mob, 0, 2 * math.pi, -0.5, 0.5, 56, 3)
SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 24, 12)
SPTS = [sphere(u, v) for u, v in [(-0.75, 0.45), (0.5, 0.55), (-1.1, -0.3), (0.3, -0.5), (-0.2, 1.1)]]
C0 = sphere(-0.3, -0.05)
E1, E2 = tangent_frame(C0)
CIRC = [C0 + 0.28 * (math.cos(t) * E1 + math.sin(t) * E2) for t in np.linspace(0.2, 1.85 * math.pi, 40)]
assert np.linalg.det(np.array([C0, CIRC[1] - CIRC[0], CIRC[2] - CIRC[1]])) > 0
T0 = 1.0
DN, DV = np.array([math.cos(T0), math.sin(T0)]), np.array([-math.sin(T0), math.cos(T0)])
assert abs(np.linalg.det(np.array([DN, DV])) - 1) < 1e-12
ALT = ("Three panels. On the left, a Moebius band with arrows standing on its central circle; after one trip "
       "around, the arrow points the opposite way. In the middle, a sphere with outward arrows and a small "
       "circular arrow on its front. On the right, a disc whose edge carries a counterclockwise arrow, with an "
       "outward arrow and a tangent arrow at one point of the edge.")


@figure("g4-stk-opening", size=(FULL, 2.2), panels=3, ratios=(1.3, 1, 1), view=(-60, 32), share=False, alt=ALT)
def opening(a, b, c):
    s = Scene(a)
    s.surface(BAND, color="muted", edge="muted", width=0.05, k=(0.6, 0.9), opacity=0.8)
    s.curve([mob(u, 0) for u in np.linspace(0, 2 * math.pi, 120)], color="ink", width=0.5)
    for k, (u, n) in enumerate(zip(US, NS)):
        p = mob(u, 0)
        col = "series2" if k == 8 else "series1"
        s.arrow(p, p + 0.75 * n, bias=0.3, color=col, width=0.9)
    s.draw()
    a.label(mob(0, 0) + 0.75 * NS[0], "N", pos="right", gap=2.5, size="footnotesize", color="series1")
    a.label(mob(0, 0) + 0.75 * NS[8], "-N", pos="left", gap=2.5, size="footnotesize", color="series2")
    s = Scene(b)
    s.surface(SPH, color="muted", edge="muted", width=0.05, k=(0.75, 0.92))
    for p in SPTS:
        if p @ s.cam.eye > 0.2:
            s.arrow(p, 1.45 * p, bias=0.2, color="series1", width=0.8)
    s.curve(CIRC[:-3], color="series2", width=0.9, bias=0.1)
    s.arrow(CIRC[-4], CIRC[-1], bias=0.12, color="series2", width=0.9)
    s.draw()
    c.view(-1.5, 1.7, -1.4, 1.6)
    c.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], color="series1")
    c.path([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], color="ink", width=0.9)
    for t0 in (2.6, 4.2, 5.8):
        c.path([(math.cos(t), math.sin(t)) for t in np.linspace(t0, t0 + 0.5, 12)], color="ink", width=0.9, arrow="->")
    p = DN
    c.arrow(tuple(p), tuple(p + 0.55 * DN), color="series1", width=1.0)
    c.arrow(tuple(p), tuple(p + 0.55 * DV), color="series2", width=1.0)
    c.label(tuple(p + 0.55 * DN), "N", pos="right", gap=2.0, size="footnotesize", color="series1")
    c.label(tuple(p + 0.55 * DV), "v", pos="above", gap=2.0, size="footnotesize", color="series2")
