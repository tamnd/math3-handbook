"""G9, Chapter 1, fig:msrd-projection. A knot in space and the sphere of the directions of bad projections.

The knot is gamma(t) = ((2 + cos 2t) cos 3t, (2 + cos 2t) sin 3t, sin 4t), the figure-eight knot. Left: the curve, each
piece over a wider white piece in the order of depth. Right: the front half of the unit sphere with the directions
+-gamma'(t)/|gamma'(t)| of the tangent lines and the directions of the secants through 90 points of the knot. The
program checks that gamma' is not 0, that the 90 points are different, and that the drawn points have length 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

M = 720
TS = np.linspace(0, 2 * math.pi, M + 1)


def gamma(t):
    r = 2 + math.cos(2 * t)
    return np.array([r * math.cos(3 * t), r * math.sin(3 * t), math.sin(4 * t)])


def velocity(t):
    r, d = 2 + math.cos(2 * t), -2 * math.sin(2 * t)
    return np.array([d * math.cos(3 * t) - 3 * r * math.sin(3 * t), d * math.sin(3 * t) + 3 * r * math.cos(3 * t),
                     4 * math.cos(4 * t)])


G = np.array([gamma(t) for t in TS])
V = np.array([velocity(t) for t in TS])
assert np.allclose(V[100], (gamma(TS[100] + 1e-6) - gamma(TS[100] - 1e-6)) / 2e-6, atol=1e-5)
assert np.linalg.norm(V, axis=1).min() > 1
TAN = V / np.linalg.norm(V, axis=1)[:, None]
Q = G[:-1:8]
SEC = []
for i in range(len(Q)):
    for j in range(len(Q)):
        if i != j:
            d = Q[i] - Q[j]
            assert np.linalg.norm(d) > 0.05
            SEC.append(d / np.linalg.norm(d))
SEC = np.array(SEC)
assert len(Q) == 90 and np.allclose(np.linalg.norm(SEC, axis=1), 1)

ALT = ("Two panels. On the left, a closed knotted curve in space with crossings. On the right, a disc, the front half of a "
       "sphere. Many small dots are spread over it, the directions of secants of the knot. Smooth curves run over the "
       "sphere, the directions of its tangent lines.")


@figure("g9-msrd-projection", size=(FULL, 2.9), panels=2, share=False, alt=ALT)
def projection(a, b):
    a.camera = Camera(-60, 62)
    items = []
    for k in range(0, M, 3):
        p, q = G[k], G[k + 3]
        d = float(a.camera.depth((p + q) / 2))
        items.append((d - 0.35, [p, q], {"color": "white", "width": 4.2}))
        items.append((d, [G[(k - 1) % M], p, q, G[(k + 4) % M]], {"color": "series1", "width": 1.5}))
    for _, pts, style in sorted(items, key=lambda it: it[0]):
        a.path(pts, **style)
    b.camera = Camera(-60, 25)
    eye = b.camera.eye
    ring = [math.cos(t) * b.camera.right + math.sin(t) * b.camera.up for t in np.linspace(0, 2 * math.pi, 121)]
    b.path(ring, color="muted", width=0.6)
    front = SEC[SEC @ eye > 0.02][::9]
    b.points([tuple(p) for p in front], color="series4", r=0.5)
    for s in (1, -1):
        run = []
        for p in list(s * TAN):
            if p @ eye > 0:
                run.append(p)
            else:
                if len(run) > 1:
                    b.path(run, color="series2", width=1.2)
                run = []
        if len(run) > 1:
            b.path(run, color="series2", width=1.2)
