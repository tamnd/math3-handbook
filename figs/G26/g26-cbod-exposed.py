"""G26, Chapter 2, fig:cbod-exposed. A stadium with four extreme points that are not exposed.

K = [-1, 1] x {0} + B, with h_K(u) = |u_1| + |u|. The program checks for many unit vectors u that the face F(K, u)
is the single point (u_1/|u_1|, 0) + u when u_2 is not 0 and u_1 is not 0, so these points of the half circles are
exposed. It checks that <p, u> = h_K(u) for p = (1, 1) holds only for u = e_2 among the sampled directions, so the
only supporting line through p is x_2 = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def boundary(n=60):
    pts = [(1 + math.cos(t), math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, n)]
    pts += [(-1 + math.cos(t), math.sin(t)) for t in np.linspace(math.pi / 2, 3 * math.pi / 2, n)]
    return np.array(pts)


th = np.linspace(0, 2 * math.pi, 3600, endpoint=False)
U = np.array([np.cos(th), np.sin(th)]).T
H = np.abs(U[:, 0]) + 1.0
BD = boundary(4000)
assert np.allclose(np.max(BD @ U.T, axis=0), H, atol=1e-6)
p = np.array([1.0, 1.0])
touch = np.abs(U @ p - H) < 1e-9
assert touch.sum() == 1 and np.allclose(U[touch][0], [0, 1])
for u in U[(np.abs(U[:, 0]) > 1e-9) & (np.abs(U[:, 1]) > 1e-9)]:
    x = np.array([math.copysign(1, u[0]), 0.0]) + u
    assert abs(x @ u - (abs(u[0]) + 1)) < 1e-12

ALT = ("A stadium: a rectangle from x = -1 to 1 and y = -1 to 1 with a half disc on the left and on the right. The four "
       "points where the straight sides meet the half circles are drawn as hollow dots. A horizontal line touches "
       "the whole upper side, and an arrow e_2 points up from the corner (1, 1).")


@figure("g26-cbod-exposed", size=(FULL, 2.0), alt=ALT)
def exposed(c):
    c.region(boundary(), color="accent", edge="accent")
    c.segment((-2.4, 1), (2.4, 1), color="ink", width=0.6)
    c.arrow((1, 1), (1, 1.7), label="e_2", pos="right")
    for q in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        c.point(q, hollow=True, r=2.0)
    c.label((1, 1), "(1,1)", pos="below left")
    c.label((0, 0), "K", pos="center")
    c.label((2.4, 1), "x_2 = 1", pos="right")
