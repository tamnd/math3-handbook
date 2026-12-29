"""C17, Chapter 9, fig:cdfr-reduction. A chain of faces K, F_1, F_2 cut out by exposing vectors.

K is the cone over the square: the points (x, y, t) with |x| <= t and |y| <= t, cut at t = 1 for the picture. The
vector z_1 = (-1, 0, 1) is in K^*, and K cap z_1^perp is the facet F_1 where x = t. The vector z_2 = (1, -1, 0) is
>= 0 on F_1 but not on K, so it is in F_1^* and not in K^*, and F_1 cap z_2^perp is the edge F_2, the ray through
(1, 1, 1). The thick segment, a stand-in for a feasible set, lies in F_2 and meets its relative interior, the ray
without 0. The program checks these facts on samples. Hidden edges are dashed.
"""

import itertools

import numpy as np

from _cdfr import Sketch
from mhb.figlib import figure

CORNERS = [np.array([sx, sy, 1.0]) for sx, sy in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
Z1, Z2 = np.array([-1.0, 0.0, 1.0]), np.array([1.0, -1.0, 0.0])
rng = np.random.default_rng(9)
KS = [w @ np.array(CORNERS) for w in rng.random((400, 4))]
F1S = [w @ np.array(CORNERS[:2]) for w in rng.random((200, 2))]
assert all(z @ Z1 >= -1e-12 for z in KS)
assert all(abs(z @ Z1) < 1e-12 for z in F1S) and all(z @ Z2 >= -1e-12 for z in F1S)
assert any(z @ Z2 < -0.1 for z in KS)
for w in rng.random((200, 2)):
    z = w @ np.array(CORNERS[:2])
    if abs(z @ Z2) < 1e-12:
        assert abs(z[0] - z[1]) < 1e-12 and abs(z[0] - z[2]) < 1e-12
FEAS = (np.array([0.3, 0.3, 0.3]), np.array([0.8, 0.8, 0.8]))
assert all(abs(p @ Z1) < 1e-12 and abs(p @ Z2) < 1e-12 and p[2] > 0 for p in FEAS)


def inside(q):
    x, y, t = q
    return abs(x) < t - 1e-6 and abs(y) < t - 1e-6 and t < 1 - 1e-6


SK = Sketch(35, 15, inside, target=(0.0, 0.0, 0.5))
assert SK.faces_eye(np.array([1.0, 0.0, -1.0])) and SK.faces_eye(np.array([0.0, 1.0, -1.0]))
assert SK.faces_eye(np.array([0.0, 0.0, 1.0]))
EDGES = [((0, 0, 0), c) for c in CORNERS] + [(CORNERS[i], CORNERS[(i + 1) % 4]) for i in range(4)]
assert len(set(itertools.chain.from_iterable((tuple(p), tuple(q)) for p, q in EDGES))) == 5
ALT = ("A pyramid with its tip at the bottom and a square top, the cone K cut off at height 1, with tinted faces and "
       "dashed hidden edges. The front left face F_1 has a darker tint. Its right edge F_2, a ray from the tip, is "
       "drawn in the accent colour, and a thick accent segment on it stands for the feasible set. Labels say that "
       "F_1 is K cap z_1 perp and F_2 is F_1 cap z_2 perp.")


@figure("c17-cdfr-reduction", size=(3.0, 2.6), alt=ALT)
def reduction(cv):
    P = SK.P
    o = (0.0, 0.0, 0.0)
    faces = [(CORNERS[i], CORNERS[(i + 1) % 4]) for i in range(4)]
    normals = [np.array([1, 0, -1.0]), np.array([0, -1, -1.0]), np.array([-1, 0, -1.0]), np.array([0, 1, -1.0])]
    for (p, q), n in zip(faces, normals):
        if SK.faces_eye(n):
            dark = n[0] == 1
            cv.region([P(o), P(p), P(q)], color="accent", k=0.65 if dark else 0.88)
    cv.region([P(c) for c in CORNERS], color="accent", k=0.8)
    for p, q in EDGES:
        SK.segment(cv, p, q, color="ink", width=0.6, hidden=0.4)
    cv.path([P(o), P(CORNERS[0])], color="accent", width=0.9)
    cv.path([P(FEAS[0]), P(FEAS[1])], color="accent", width=2.0)
    cv.point(P(o), r=1.4)
    x, y = P(o)
    h = P(CORNERS[0])[1] - y      # the height of the edge F_2 in the picture; the labels stand beside the pyramid
    cv.segment(P((0.62, 0.62, 0.62)), (x + 0.95 * h, y + 0.2 * h), color="muted", width=0.5)
    cv.label((x + 0.95 * h, y + 0.2 * h), r"F_2 = F_1 \cap z_2^{\perp}", pos="right", gap=2)
    cv.segment((x - 0.5 * h, y + 0.75 * h), (x - 0.95 * h, y + 0.2 * h), color="muted", width=0.5)
    cv.label((x - 0.95 * h, y + 0.2 * h), r"F_1 = K \cap z_1^{\perp}", pos="left", gap=2)
    cv.label(P((-1.0, 1.0, 1.0)), "K", pos="above left", gap=3)
