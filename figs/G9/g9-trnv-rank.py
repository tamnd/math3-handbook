"""G9, Chapter 2, fig:trnv-rank. The cone of the symmetric 2 x 2 matrices of rank at most 1, and two curves.

The matrix with the rows (a, b) and (b, d) is drawn at the point (v, b, u) with u = (a + d)/2 and v = (a - d)/2, so
ad = b^2 becomes u^2 = v^2 + b^2. One curve goes through the tip and is drawn again after a push (dashed). The other curve
crosses the upper half of the cone twice. The program checks that the first curve meets the cone at the tip only, that
the pushed curve misses the cone, and that the determinant changes its sign twice, with a nonzero derivative, along the
other curve.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

CAM = Camera(-68, 17)
R = 1.05


def cone(t, u):
    return np.array([u * math.cos(t), u * math.sin(t), u])


def det(p):
    v, b, u = p
    return u * u - v * v - b * b


SIDE = CAM.right
NEAR = np.array([CAM.eye[0], CAM.eye[1], 0.0]) / np.hypot(CAM.eye[0], CAM.eye[1])
UP = np.array([0.0, 0.0, 1.0])
TS = np.linspace(-1.35, 1.35, 109)
TIP = np.array([t * SIDE + (0.25 * t - 0.08 * t * t) * UP for t in TS])
PUSHED = TIP + 0.5 * NEAR
CROSS = np.array([t * SIDE + (0.62 + 0.1 * t + 0.06 * t * t) * UP + 0.12 * NEAR for t in TS])
assert np.allclose(TIP[54], 0) and all(det(p) < 0 for k, p in enumerate(TIP) if k != 54)
assert all(det(p) < -0.01 for p in PUSHED)
D = np.array([det(p) for p in CROSS])
HITS = np.nonzero(np.diff(np.sign(D)))[0]
assert len(HITS) == 2 and all(abs(D[k + 1] - D[k]) / (TS[1] - TS[0]) > 0.3 for k in HITS)
ZERO = [CROSS[k] - D[k] / (D[k + 1] - D[k]) * (CROSS[k + 1] - CROSS[k]) for k in HITS]
assert all(abs(det(p)) < 1e-3 for p in ZERO)

ALT = ("A double cone with its tip in the middle. One curve passes through the tip, and a dashed copy of it passes in front of "
       "the tip. Another curve goes through the upper half of the cone and has two marked points on it.")


@figure("g9-trnv-rank", size=(WIDE, 2.6), alt=ALT)
def rank(ax):
    ax.camera = CAM
    light = CAM.eye + 0.5 * CAM.up - 0.7 * CAM.right
    light /= np.linalg.norm(light)
    items = []
    for u0, u1 in zip(np.linspace(-R, R, 15)[:-1], np.linspace(-R, R, 15)[1:]):
        ts = np.linspace(0, 2 * math.pi, 33)
        for t0, t1 in zip(ts[:-1], ts[1:]):
            q = np.array([cone(t0, u0), cone(t1, u0), cone(t1, u1), cone(t0, u1)])
            m = q.mean(axis=0)
            n = np.array([m[0], m[1], -m[2]])
            s = abs(n @ light) / np.linalg.norm(n)
            items.append((CAM.depth(m), q, {"color": None, "closed": True, "fill": tint("series1", 0.88 - 0.4 * s),
                                            "opacity": 0.7}))
    for p, q in zip(CROSS[:-1:2], CROSS[2::2]):
        items.append((CAM.depth((p + q) / 2) + 0.03, [p, q], {"color": "series2", "width": 1.6}))
    for p, q in zip(TIP[:-1:2], TIP[2::2]):
        items.append((CAM.depth((p + q) / 2) + 0.03, [p, q], {"color": "series4", "width": 1.6}))
    ax.path([cone(t, -R) for t in np.linspace(0, 2 * math.pi, 73)], color="series1", width=0.7)
    for _, pts, style in sorted(items, key=lambda it: it[0]):
        ax.path(pts, **style)
    ax.path([cone(t, R) for t in np.linspace(0, 2 * math.pi, 73)], color="series1", width=0.7)
    ax.path(PUSHED, color="series4", width=1.2, dash="dashed")
    for p in ZERO:
        ax.point(p, color="ink", r=2.0)
    ax.point((0, 0, 0), color="ink", r=2.0)
    ax.label(tuple(-0.93 * R * SIDE - 0.98 * R * UP), "ad = b^2", pos="left", color="series1", gap=4)
