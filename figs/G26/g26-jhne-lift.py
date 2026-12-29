"""G26, Chapter 9, fig:jhne-lift. Ball's lift for the regular triangle K around the unit circle.

K has the contact points u_i at the angles -90, 30 and 150 degrees and the corners -2 u_i. The vectors
v_i = sqrt(2/3) (-u_i, 1/sqrt(2)) are unit vectors along the edges of the cone {(x, r) : x in (r / sqrt(2)) K}, and the
weights d_i = (3/2)(2/3) = 1 give sum d_i v_i v_i^T = I and sum d_i v_i = (0, 0, sqrt(3)). The slice at r = sqrt(2) is K.
The tint of a slice falls like e^{-sqrt(3) r}.
"""

import math

import numpy as np

from mhb.figlib import Camera, FULL, figure

CAM = Camera(-45, -18)
ANG = np.radians([-90.0, 30.0, 150.0])
U = np.stack([np.cos(ANG), np.sin(ANG)], axis=1)
CORNER = -2 * U
V = np.array([math.sqrt(2 / 3) * np.array([-u[0], -u[1], 1 / math.sqrt(2)]) for u in U])
D = np.ones(3)
assert np.allclose(np.linalg.norm(V, axis=1), 1)
assert np.allclose(sum(d * np.outer(v, v) for d, v in zip(D, V)), np.eye(3))
assert np.allclose(D @ V, [0, 0, math.sqrt(3)])


def slice_pts(r):
    return np.array([[*(r / math.sqrt(2) * p), r] for p in CORNER])


for v, j in zip(V, range(3)):
    e = slice_pts(1.0)[j]
    assert np.allclose(np.cross(v, e), 0) and v @ e > 0      # v_j points along the edge through the corner -2u_j
assert np.allclose(slice_pts(math.sqrt(2))[:, :2], CORNER)
RS = [0.8, math.sqrt(2), 2.0]
TOP = 2.25


def proj(ps):
    return [CAM.project(p) for p in ps]


ALT = ("A cone in space with its tip at the origin and a triangular cross-section. Three horizontal slices of the "
       "cone are shaded, darker low and lighter high. The middle slice is the triangle K, with the three contact "
       "points u_1, u_2, u_3 marked at the middle points of its sides. Three arrows v_1, v_2, v_3 from the origin "
       "run along the three edges of the cone. A vertical arrow marks the height r. The cone is seen from a little below.")


@figure("g26-jhne-lift", size=(FULL, 3.0), alt=ALT)
def lift(c):
    o = CAM.project(np.zeros(3))
    for r in sorted(RS, reverse=True):                      # seen from below: the high slices are far away
        k = 1 - 0.75 * math.exp(-math.sqrt(3) * r)
        c.region(proj(slice_pts(r)), color="accent", k=k, edge="ink" if math.isclose(r, math.sqrt(2)) else "muted")
    for p in slice_pts(TOP):
        c.segment(o, CAM.project(p), color="muted", width=0.5)
    c.arrow(o, CAM.project(np.array([0, 0, TOP + 0.4])), color="ink", width=0.5)
    c.label(CAM.project(np.array([0, 0, TOP + 0.4])), "r", pos="above")
    for v, name, pos, s in zip(V, ("v_1", "v_2", "v_3"), ("below right", "below left", "right"), (0.5, 0.5, 1.0)):
        c.arrow(o, CAM.project(v), color="accent", width=1.0)
        c.label(CAM.project(s * v), name, pos=pos, color="accent", halo=True)
    for u, name, pos in zip(U, ("u_1", "u_2", "u_3"), ("below", "left", "above")):
        c.point(CAM.project(np.array([u[0], u[1], math.sqrt(2)])), name, pos=pos, halo=True)
    c.label(CAM.project(np.array([*CORNER[1] * 0.6, math.sqrt(2)])), "K", pos="center")
    c.point(o, "0", pos="below")
