"""G4, Chapter 4, fig:pou-whitney-projection.

Three panels. (a) The trefoil gamma(t) = (sin t + 2 sin 2t, cos t - 2 cos 2t, -sin 3t) in space; each piece is drawn
over a wider white piece in the depth order, so that the strand in front hides the one behind. (b) The unit sphere of
directions, half transparent, with the two curves +-gamma'(t)/|gamma'(t)| of the tangent directions, and the direction
a = (0, 0, 1) of panel (c) marked. (c) The projection of the trefoil along a to the plane z = 0, with a gap in the
lower strand at each crossing.

The program checks that a makes an angle of more than 0.3 with every tangent line, so that the projection is an
immersion, and that the projected closed polygon of 1200 points has exactly 3 crossings.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

M = 1200
TS = np.linspace(0, 2 * math.pi, M + 1)[:-1]


def gamma(t):
    return np.array([math.sin(t) + 2 * math.sin(2 * t), math.cos(t) - 2 * math.cos(2 * t), -math.sin(3 * t)])


def tangent(t):
    v = np.array([math.cos(t) + 4 * math.cos(2 * t), -math.sin(t) + 4 * math.sin(2 * t), -3 * math.cos(3 * t)])
    return v / np.linalg.norm(v)


G = np.array([gamma(t) for t in TS])
TAN = np.array([tangent(t) for t in TS])
A = np.array([0.0, 0.0, 1.0])
assert min(math.acos(min(1.0, abs(float(v @ A)))) for v in TAN) > 0.3


def cross(p, q, r, s):
    """The parameters (x, y) with p + x (q - p) = r + y (s - r), when the two segments cross."""
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    if abs(d) < 1e-14:
        return None
    x = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    y = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    return (x, y) if 0 < x < 1 and 0 < y < 1 else None


CROSSINGS = []
for i in range(M):
    for j in range(i + 2, M):
        if i == 0 and j == M - 1:
            continue
        c = cross(G[i], G[(i + 1) % M], G[j], G[(j + 1) % M])
        if c:
            zi = G[i][2] + c[0] * (G[(i + 1) % M][2] - G[i][2])
            zj = G[j][2] + c[1] * (G[(j + 1) % M][2] - G[j][2])
            CROSSINGS.append((i, j, zi, zj))
assert len(CROSSINGS) == 3

GAP = 18
UNDER = set()
for i, j, zi, zj in CROSSINGS:
    k = i if zi < zj else j
    UNDER.update((k + d) % M for d in range(-GAP, GAP + 1))


def pieces():
    """The projected curve as runs of consecutive points that avoid the gaps."""
    runs, run = [], []
    start = next(k for k in range(M) if k not in UNDER)
    for d in range(M + 1):
        k = (start + d) % M
        if k in UNDER:
            if len(run) > 1:
                runs.append(run)
            run = []
        else:
            run.append(G[k][:2])
    if len(run) > 1:
        runs.append(run)
    return runs


SPH = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Three panels. On the left, a trefoil knot in space, a closed curve with three lobes that winds twice around "
       "its centre and passes over and under itself. In the middle, a half transparent sphere with two closed curves "
       "on it, the unit tangent directions of the knot and their opposites, and a dot at the north pole. On the "
       "right, the shadow of the knot on the horizontal plane: a closed curve with three crossings, each with a gap "
       "in the lower strand.")


@figure("g4-pou-whitney-projection", size=(FULL, 2.3), panels=3, share=False, alt=ALT)
def whitney_projection(a, b, c):
    a.camera = Camera(-60, 58)
    s = Scene(a)
    for k in range(0, M, 3):
        p, q = G[k], G[(k + 3) % M]
        d = s.depth((p + q) / 2)
        s.items.append((d - 0.15, "path", ([p, q], {"color": "white", "width": 3.2})))
        s.items.append((d, "path", ([p, q], {"color": "series1", "width": 1.2})))
    s.draw()
    a.label(gamma(math.pi / 2), r"\gamma", pos="right", color="series1", halo=True)
    b.camera = Camera(-60, 25)
    s = Scene(b)
    s.surface(SPH, color="muted", edge="muted", width=0.05, k=(0.6, 0.92), opacity=0.35)
    s.curve(list(TAN[::3]) + [TAN[0]], bias=0.02, color="series1", width=0.9)
    s.curve(list(-TAN[::3]) + [-TAN[0]], bias=0.02, color="series2", width=0.9)
    s.dot(A, r=0.05, bias=0.2)
    s.draw()
    b.label(A, r"\mathbf{a}", pos="above", gap=7)
    for run in pieces():
        c.path(run, color="series1", width=1.2)
    c.label((0, -3.05), r"\text{projection along } \mathbf{a}", pos="below", size="footnotesize")
