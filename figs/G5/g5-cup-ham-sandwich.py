"""G5, Chapter 10, fig:cup-ham-sandwich. One plane halves three solids.

Three solid ellipsoids c_i + A_i(B), where B is the closed unit ball, are drawn by an orthographic view with azimuth
35 degrees and elevation 22 degrees. The outline of each is the image of the unit circle under (M M^T)^(1/2), where M
is the view map times A_i. The plane passes through the three centres c_i; an ellipsoid is symmetric about its centre,
so a plane through the centre halves its volume. The section of each solid is the ellipse of the points c + s e1 +
t e2 with |A^-1 (s e1 + t e2)| = 1, where e1, e2 is an orthonormal basis of the plane. The program checks that the
plane contains the centres, that the centres are not on one line, and, by sampling, that each solid is halved.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def rot(axis, deg):
    t = math.radians(deg)
    c, s = math.cos(t), math.sin(t)
    if axis == "z":
        return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    if axis == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


CENT = [np.array([-1.9, 0.3, 0.45]), np.array([0.1, -0.2, -0.15]), np.array([2.0, 0.5, 0.35])]
AXES = [np.diag([0.75, 0.6, 0.5]) @ rot("z", 20), np.diag([0.9, 0.55, 0.38]), np.diag([0.55, 0.7, 0.6]) @ rot("y", 30)]
AXES = [rot("x", 15 * i) @ A for i, A in enumerate(AXES)]

N = np.cross(CENT[1] - CENT[0], CENT[2] - CENT[0])
assert np.linalg.norm(N) > 0.5
N = N / np.linalg.norm(N)
E1 = (CENT[2] - CENT[0]) / np.linalg.norm(CENT[2] - CENT[0])
E2 = np.cross(N, E1)
for c in CENT:
    assert abs(np.dot(c - CENT[0], N)) < 1e-12

rng = np.random.default_rng(7)
U = rng.normal(size=(40000, 3))
U = U / np.linalg.norm(U, axis=1)[:, None] * rng.random(40000)[:, None] ** (1 / 3)
for c, A in zip(CENT, AXES):
    side = (c + U @ A.T - CENT[0]) @ N > 0
    assert abs(side.mean() - 0.5) < 0.01

VIEW = rot("x", -90 + 22) @ rot("z", -12)
VIEW = np.array([VIEW[0], VIEW[2]])
DEPTH = (rot("x", -90 + 22) @ rot("z", -12))[1]
TOWARD = DEPTH if DEPTH[2] > 0 else -DEPTH
assert np.allclose(VIEW @ TOWARD, 0)
TH = np.linspace(0, 2 * math.pi, 361)
CIRC = np.stack([np.cos(TH), np.sin(TH)])


def proj(p):
    return VIEW @ p


def outline(c, A):
    M = VIEW @ A
    w, V = np.linalg.eigh(M @ M.T)
    S = V @ np.diag(np.sqrt(w)) @ V.T
    return (proj(c)[:, None] + S @ CIRC).T


def runs(pts, vis):
    out, start = [], 0
    for k in range(1, len(pts) + 1):
        if k == len(pts) or vis[k] != vis[start]:
            out.append((pts[start:min(k + 1, len(pts))], bool(vis[start])))
            start = k
    return out


def section(c, A):
    B = np.linalg.inv(A) @ np.stack([E1, E2], axis=1)
    w, V = np.linalg.eigh(B.T @ B)
    st = V @ np.diag(1 / np.sqrt(w)) @ V.T @ CIRC
    pts = c[:, None] + np.stack([E1, E2], axis=1) @ st
    return pts.T


SQ = [CENT[0] + 0.5 * (CENT[2] - CENT[0]) + s * 2.85 * E1 + t * 1.25 * E2
      for s, t in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]

ALT = ("Three egg shaped solids in space, roughly in a row, and one tilted plane drawn as a parallelogram that passes "
       "through all three. On each solid the curve where the plane cuts it is drawn; the plane splits each solid "
       "into two halves of equal volume.")


@figure("g5-cup-ham-sandwich", size=(FULL * 0.85, FULL * 0.85 * 2.08 / 6.25), alt=ALT)
def plot(ax):
    ax.region(np.array([proj(p) for p in SQ]), color="series2", k=0.88, edge="series2", width=0.8)
    for c, A in zip(CENT, AXES):
        ax.region(outline(c, A), color="series1", k=0.75, edge="ink", width=0.9)
    for c, A in zip(CENT, AXES):
        sec = section(c, A)
        nrm = (sec - c) @ np.linalg.inv(A) @ np.linalg.inv(A).T
        vis = nrm @ TOWARD > 0
        pts2 = np.array([proj(p) for p in sec])
        for run, on in runs(pts2, vis):
            ax.path(run, color="series2", width=1.3 if on else 0.8, dash="solid" if on else "dashed")
        ax.point(proj(c), r=1.4)
    ax.view(-3.0, 3.25, -1.22, 0.86)
