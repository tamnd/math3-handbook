"""P1, Chapter 13, fig:bad-generator. The triples of RANDU, x_{k+1} = 65539 x_k mod 2^31 and u_k = x_k / 2^31,
from the seed 1.

Each point is a triple (u_{3k}, u_{3k+1}, u_{3k+2}) of consecutive outputs; there are 3000 of them. Panel (a) shows the
cube from the azimuth -55 and the elevation 22 degrees, as the figures of space in A1: the points look random.
Panel (b) looks along a direction inside the planes 9 u_0 - 6 u_1 + u_2 = c: the horizontal coordinate is the
projection on the unit vector (1, 3/2, 0) / |(1, 3/2, 0)|, which is perpendicular to the normal (9, -6, 1), and the
vertical coordinate is the projection on the unit normal. Every triple sits on one of the 15 planes c = -5, ..., 9,
which show as 15 lines. The program checks that 9 x_0 - 6 x_1 + x_2 is a multiple of 2^31 for each triple and that
the 3000 triples use all 15 planes.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.space import Camera

M = 2 ** 31
X = [1]
for _ in range(9000):
    X.append(65539 * X[-1] % M)
X = X[1:]
T = np.array([X[3 * k:3 * k + 3] for k in range(3000)], dtype=np.int64)
S = 9 * T[:, 0] - 6 * T[:, 1] + T[:, 2]
assert (S % M == 0).all()
PLANES = sorted(set((S // M).tolist()))
assert PLANES == list(range(-5, 10)), PLANES
U = T / M
NRM = np.array([9.0, -6.0, 1.0]) / np.linalg.norm([9, -6, 1])
ACR = np.array([1.0, 1.5, 0.0]) / np.linalg.norm([1, 1.5, 0])
assert abs(NRM @ ACR) < 1e-12
CAM = Camera(-55, 22, target=(0.5, 0.5, 0.5))
EDGES = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1)), ((1, 1, 0), (1, 0, 0)),
         ((1, 1, 0), (0, 1, 0)), ((1, 1, 0), (1, 1, 1)), ((1, 0, 1), (1, 0, 0)), ((1, 0, 1), (0, 0, 1)),
         ((1, 0, 1), (1, 1, 1)), ((0, 1, 1), (0, 1, 0)), ((0, 1, 1), (0, 0, 1)), ((0, 1, 1), (1, 1, 1))]

ALT = ("Two panels. (a) A cube drawn in perspective, filled with 3000 dots that look evenly scattered. (b) The same "
       "dots seen from a special direction: they lie on 15 parallel lines with empty space between them.")


@figure("p1-bad-generator", size=(FULL, 2.6), panels=2, share=False, aspect="equal", alt=ALT)
def randu(a, b):
    for p, q in EDGES:
        a.segment(tuple(CAM.project(p)), tuple(CAM.project(q)), color="muted", width=style.CONSTR)
    for u in U:
        a.point(tuple(CAM.project(u)), color="accent", r=0.5)
    a.caption = "RANDU triples in the cube"
    for u in U:
        b.point((float(u @ ACR), float(u @ NRM)), color="accent", r=0.5)
    b.caption = "the same triples, seen along the planes"
