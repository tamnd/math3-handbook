"""N12, Chapter 11, fig:trid-cubes. The squares used in the proof of the first-order heat trace.

U is the ellipse x^2/4 + y^2 < 1. At some points x of U the figure draws the square with centre x and half-diagonal
d(x), the distance from x to the boundary; this square lies in U. The dashed curve is the inner parallel curve at the
distance s = sqrt(2t) with t = 0.03; the radius of curvature of the ellipse is at least 1/2 > s, so the curve is the
boundary moved by s along the inner normal. The program checks that each square lies in U, that the points of the
dashed curve have the distance s from the boundary, and the Steiner formula |{d < s}| = L s - pi s^2 for the strip,
with L the perimeter, against a grid count.
"""

import math

import numpy as np

from mhb.figlib import figure

A, B = 2.0, 1.0
S = math.sqrt(2 * 0.03)
TH = np.linspace(0, 2 * math.pi, 4001)[:-1]
BD = np.stack([A * np.cos(TH), B * np.sin(TH)], axis=1)
NORMAL = np.stack([B * np.cos(TH), A * np.sin(TH)], axis=1)
NORMAL /= np.linalg.norm(NORMAL, axis=1)[:, None]
INNER = BD - S * NORMAL
PERIM = float(np.sum(np.linalg.norm(np.roll(BD, -1, axis=0) - BD, axis=1)))


def inside(p):
    p = np.atleast_2d(p)
    return p[:, 0] ** 2 / A ** 2 + p[:, 1] ** 2 / B ** 2 < 1


def dist(p):
    p = np.atleast_2d(p)
    out = np.empty(len(p))
    for i in range(0, len(p), 500):
        q = p[i:i + 500]
        out[i:i + 500] = np.sqrt(np.min(np.sum((q[:, None, :] - BD[None, :, :]) ** 2, axis=2), axis=1))
    return out


CENTRES = [(0.0, 0.0), (1.05, 0.25), (-1.0, -0.3), (1.6, -0.1), (-1.62, 0.22), (0.2, 0.7), (-0.35, -0.8),
           (1.78, 0.18), (0.7, -0.62)]
SQUARES = []
for c in CENTRES:
    assert inside(c)[0]
    h = float(dist(c)[0]) / math.sqrt(2)
    sq = [(c[0] - h, c[1] - h), (c[0] + h, c[1] - h), (c[0] + h, c[1] + h), (c[0] - h, c[1] + h)]
    assert np.all(inside(np.array(sq) * (1 - 1e-9)))
    SQUARES.append((c, sq))
assert np.allclose(dist(INNER[::40]), S, atol=1e-3)
assert math.isclose(PERIM, 9.688448220547675, rel_tol=1e-6)
xs = np.linspace(-A, A, 401)
ys = np.linspace(-B, B, 201)
G = np.stack(np.meshgrid(xs, ys), axis=-1).reshape(-1, 2)
G = G[inside(G)]
cell = (xs[1] - xs[0]) * (ys[1] - ys[0])
strip = float(np.sum(dist(G) < S)) * cell
assert math.isclose(strip, PERIM * S - math.pi * S * S, rel_tol=0.03)

ALT = ("An ellipse, twice as wide as it is high. At nine points inside it there are small squares centred at the "
       "points, each inside the ellipse; the squares near the boundary are small and the one at "
       "the centre is large. A dashed curve runs inside the ellipse, close to and parallel to its boundary.")


@figure("n12-trid-cubes", size=(3.8, 2.0), alt=ALT)
def cubes(ax):
    ax.polygon([tuple(p) for p in BD[::20]], color="ink")
    ax.polygon([tuple(p) for p in INNER[::20]], color="muted", dash="dashed", width=0.5)
    for c, sq in SQUARES:
        ax.region(sq, color="accent", edge="accent", width=0.5)
        ax.point(c, r=0.9)
    ax.label((0, -B), r"\partial U", pos="below", size="scriptsize")
