"""G3, Chapter 1, fig:scv-osculating-cross.

The helix gamma(t) = (cos t, sin t, t/2) for -1.7 <= t <= 1.7 and a square piece of its osculating plane at
gamma(0) = (1, 0, 0), the plane through gamma(0) spanned by T and N. The part of the curve on the side of -B, behind
the plane, is dashed. The frame T, N, B is drawn at gamma(0).

The method: the program checks that (gamma(t) - gamma(0)) . B has the sign of t near 0 (tau > 0) and is
approximately kappa tau t^3 |gamma'|^3/6 for small t, and draws the part with t < 0 dashed.
"""

import math

import numpy as np

from g3kit import frame_of
from mhb.figlib import figure

C = 0.5


def g(t):
    return np.array([math.cos(t), math.sin(t), C * t])


T, N, B, K, TAU = frame_of((0, 1, C), (-1, 0, 0), (0, -1, 0))
V = math.hypot(1, C)
for t in np.linspace(-1.7, 1.7, 35):
    h = (g(t) - g(0)) @ B
    assert (h > 0) == (t > 0) or t == 0
    if 0 < abs(t) < 0.2:
        assert abs(h - K * TAU * (V * t) ** 3 / 6) < 0.01 * abs(t) ** 3
P0 = g(0)
SQ = [P0 + a * T + b * N for a, b in ((-1.1, -0.35), (1.1, -0.35), (1.1, 1.0), (-1.1, 1.0))]
ALT = ("A piece of a helix passes through a tilted square of a plane, the osculating plane at one point. Before the "
       "point the curve runs below the plane, drawn dashed; after the point it runs above it. Three arrows T, N "
       "and B start at the point: T and N lie in the plane, B stands out of it.")


@figure("g3-scv-osculating-cross", size=(3.2, 2.6), view=(-20, 18), alt=ALT)
def cross(c):
    c.polygon3(SQ, fill="accent", k=0.85, opacity=0.6, edge="muted")
    c.path([g(t) for t in np.linspace(-1.7, 0, 80)], color="ink", width=1.1, dash="dashed")
    c.path([g(t) for t in np.linspace(0, 1.7, 80)], color="ink", width=1.3)
    c.arrow3(P0, P0 + 0.6 * T, color="ink", width=0.8, label=r"\mathbf{T}", pos="below right")
    c.arrow3(P0, P0 + 0.6 * N, color="ink", width=0.8, label=r"\mathbf{N}", pos="left")
    c.arrow3(P0, P0 + 0.6 * B, color="ink", width=0.8, label=r"\mathbf{B}", pos="above")
    c.point(P0, r=1.5)
