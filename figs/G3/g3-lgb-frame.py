"""G3, Chapter 9, fig:lgb-frame.

The saddle x(u, v) = (u, v, (u^2 - v^2)/4) over [-1.3, 1.3]^2 and the curve (u, v) = (t, 0.45 sin(2 t) - 0.2) for t in
[-1.1, 1.1]. At four points of the curve the program draws the frame e_1 = x_u / sqrt(E), e_2 = N x e_1 of
eq:lgb-frame (dark arrows) and the unit field w = cos(psi) e_1 + sin(psi) e_2 with psi = 0.6 + 0.5 (t + 1.1)
(coloured arrows), as in eq:lgb-angle.

The method: the program checks at each point that e_1, e_2 and w are unit tangent vectors, that e_1 . e_2 = 0 and
e_1 x e_2 = N, and that the angle from e_1 to w is psi.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure


def saddle(u, v):
    return np.array([u, v, (u * u - v * v) / 4])


def path(t):
    return t, 0.45 * math.sin(2 * t) - 0.2


def frame(u, v):
    xu, xv = partials(saddle, u, v)
    n = np.cross(xu, xv)
    n /= np.linalg.norm(n)
    e1 = xu / np.linalg.norm(xu)
    return e1, np.cross(n, e1), n


TS = [-0.95, -0.3, 0.35, 0.95]
L = 0.42
PTS = []
for t in TS:
    u, v = path(t)
    e1, e2, n = frame(u, v)
    psi = 0.6 + 0.5 * (t + 1.1)
    w = math.cos(psi) * e1 + math.sin(psi) * e2
    assert abs(e1 @ e2) < 1e-12 and np.allclose(np.cross(e1, e2), n)
    assert abs(np.linalg.norm(w) - 1) < 1e-12 and abs(w @ n) < 1e-12
    assert abs(math.atan2(w @ e2, w @ e1) - psi) < 1e-12
    PTS.append((saddle(u, v), e1, e2, w))
ALT = ("A saddle-shaped surface with a wavy curve across it. At four points of the curve there are two short dark "
       "arrows at a right angle, which follow the coordinate lines, and one coloured arrow that turns a little more "
       "away from the first dark arrow at each point along the curve.")


@figure("g3-lgb-frame", size=(FULL * 0.8, 2.6), view=(-75, 48), alt=ALT)
def frames(ax):
    s = Scene(ax)
    s.surface(grid(saddle, -1.3, 1.3, -1.3, 1.3, 26, 26), color="muted", edge="muted", width=0.05, k=(0.45, 0.9))
    s.curve([saddle(*path(t)) for t in np.linspace(-1.1, 1.1, 89)], bias=0.05, color="ink", width=0.9)
    for p, e1, e2, w in PTS:
        s.arrow(p, p + L * e1, bias=0.3, color="ink", width=0.7)
        s.arrow(p, p + L * e2, bias=0.3, color="ink", width=0.7)
        s.arrow(p, p + L * w, bias=0.35, color="accent", width=1.0)
        s.dot(p, r=0.025, color="ink", bias=0.4)
    s.draw()
    p, e1, e2, w = PTS[0]
    ax.label(p + L * e1, r"\mathbf{e}_1", pos="below", size="footnotesize")
    ax.label(p + L * e2, r"\mathbf{e}_2", pos="left", size="footnotesize")
    ax.label(p + L * w, r"\mathbf{w}", pos="above", size="footnotesize", color="accent")
    ax.label(p + 0.22 * (e1 + w) / np.linalg.norm(e1 + w), r"\psi", pos="right", size="footnotesize")
