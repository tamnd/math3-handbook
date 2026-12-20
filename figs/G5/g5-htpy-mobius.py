"""G5, Chapter 1, fig:htpy-mobius. The Möbius band shrinking onto its core circle.

The band is the image of p(u, v) = ((1 + v cos(u/2)) cos u, (1 + v cos(u/2)) sin u, v sin(u/2)) for u in [0, 2 pi]
and |v| <= W. The homotopy H_t sends p(u, v) to p(u, (1 - t) v). Three panels show t = 0, 1/2 and 1. The program
checks that p(u + 2 pi, v) = p(u, -v), so the band is the Möbius band and H_t is well defined on it, that each
segment u = const across the band has its midpoint on the core circle of radius 1, and that the band at t = 1/2 is
half as wide as at t = 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

W = 0.45


def p(u, v):
    r = 1 + v * math.cos(u / 2)
    return np.array([r * math.cos(u), r * math.sin(u), v * math.sin(u / 2)])


for u in np.linspace(0, 2 * math.pi, 13):
    assert np.allclose(p(u + 2 * math.pi, 0.3), p(u, -0.3))
    assert np.allclose((p(u, W) + p(u, -W)) / 2, p(u, 0)) and abs(np.linalg.norm(p(u, 0)) - 1) < 1e-12
    assert abs(np.linalg.norm(p(u, W / 2) - p(u, -W / 2)) - np.linalg.norm(p(u, W) - p(u, -W)) / 2) < 1e-12

TIMES = [0.0, 0.5, 1.0]
N, M = 36, 1   # the band is drawn as N quadrilaterals; its edge and core go over it
ALT = ("Three pictures in space. On the left a Möbius band with its core circle. In the middle the same band, half "
       "as wide. On the right only the core circle is left.")


def band(c, t):
    w = (1 - t) * W
    us = np.linspace(0, 2 * math.pi, N + 1)
    if w > 0:
        vs = np.linspace(-w, w, M + 1)
        for i in range(N):
            for j in range(M):
                c.polygon3([p(us[i], vs[j]), p(us[i + 1], vs[j]), p(us[i + 1], vs[j + 1]), p(us[i], vs[j + 1])],
                           fill="accent", k=0.78, opacity=0.85, edge=None)
        c.path([p(u, w) for u in np.linspace(0, 4 * math.pi, 4 * N + 1)], color="ink", width=0.6)
        for i in range(0, N, 3):
            c.path([p(us[i], -w), p(us[i], w)], color="muted", width=0.35)
    c.curve([p(u, 0) for u in np.linspace(0, 2 * math.pi, 145)], color="accent")
    c.label(p(-math.pi / 2, 0) + np.array([0, -W, -0.3]), f"t = {['0', '1/2', '1'][TIMES.index(t)]}",
            pos="below")


@figure("g5-htpy-mobius", size=(FULL, 1.9), panels=3, view=(-70, 32), alt=ALT)
def plot(a, b, c):
    for cv, t in zip((a, b, c), TIMES):
        band(cv, t)
