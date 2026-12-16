"""G3, Chapter 4, fig:ffm-angles.

The graph x(u, v) = (u, v, 0.35 (u^2 - v^2) + 0.15 u v) over [-1.2, 1.2]^2, two curves on it through p = x(0.2, 0.1),
alpha_1(t) = x(0.2 + t, 0.1 - 0.2 t) and alpha_2(t) = x(0.2 + 0.5 t, 0.1 + t), their velocities w_1 and w_2 at p, a
piece of the tangent plane T_pS, and the angle theta between w_1 and w_2.

The method: the surface is drawn as shaded faces in the order of depth. The program checks that the angle computed
from E, F, G by eq:ffm-angle equals the angle of the two vectors in space.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import figure


def x(u, v):
    return np.array([u, v, 0.35 * (u * u - v * v) + 0.15 * u * v])


P0 = (0.2, 0.1)
D1, D2 = np.array([1.0, -0.2]), np.array([0.5, 1.0])
XU, XV = partials(x, *P0)
E, F, G = XU @ XU, XU @ XV, XV @ XV
M = np.array([[E, F], [F, G]])
W1, W2 = D1[0] * XU + D1[1] * XV, D2[0] * XU + D2[1] * XV
cos_form = (D1 @ M @ D2) / math.sqrt((D1 @ M @ D1) * (D2 @ M @ D2))
cos_space = (W1 @ W2) / (np.linalg.norm(W1) * np.linalg.norm(W2))
assert abs(cos_form - cos_space) < 1e-9
THETA = math.degrees(math.acos(cos_space))
assert 45 < THETA < 85
P = x(*P0)
ALT = ("A curved surface like a saddle, with a flat parallelogram touching it at a point p. Two curves on the surface "
       "cross at p. Two arrows start at p along the curves and lie in the flat piece, and an arc between them marks "
       "the angle theta.")


@figure("g3-ffm-angles", size=(3.4, 2.4), view=(-62, 28), alt=ALT)
def angles(ax):
    s = Scene(ax)
    s.surface(grid(x, -1.2, 1.2, -1.2, 1.2, 18, 18), color="accent", edge="accent", width=0.05, k=(0.25, 0.8))
    T = [P + a * XU / np.linalg.norm(XU) * 0.75 + b * XV / np.linalg.norm(XV) * 0.75
         for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    T = np.array(T) + 0.004 * np.cross(XU, XV)
    s.items.append((s.depth(P) + 100, "face", (T, "light", "muted", 0.4, 0.55)))   # on top of the surface
    for d in (D1, D2):
        ts = np.linspace(-1.1, 1.1, 60)
        s.curve([x(P0[0] + t * d[0], P0[1] + t * d[1]) for t in ts if abs(P0[0] + t * d[0]) <= 1.2
                 and abs(P0[1] + t * d[1]) <= 1.2], color="ink", width=0.7, bias=0.2)
    s.arrow(P, P + 0.7 * W1, bias=200, color="ink", width=0.9)
    s.arrow(P, P + 0.7 * W2, bias=200, color="ink", width=0.9)
    s.dot(P, r=0.035, bias=201)
    s.draw()
    ax.angle(P, P + W1, P + W2, label=r"\vartheta", r=12)
    ax.label(P + 0.7 * W1, r"\mathbf{w}_1", pos="right")
    ax.label(P + 0.7 * W2, r"\mathbf{w}_2", pos="above")
    ax.label(P, r"\mathbf{p}", pos="below")
    ax.label(T[0], r"T_{\mathbf{p}}S", pos="left")
