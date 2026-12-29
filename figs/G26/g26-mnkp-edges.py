"""G26, Chapter 11, fig:mnkp-edges. Five vectors with the sum 0 and the convex pentagon that they bound.

Panel (a): the vectors (3, 0), (1, 2), (-2, 2), (-2, -1) and (0, -3) of ex:mnkp-pentagon, drawn from the origin.
Panel (b): the same vectors head to tail in the order of their angles. The partial sums are the vertices (0, 0),
(3, 0), (4, 2), (2, 4) and (0, 3) of the pentagon P. Each edge carries its unit outer normal, the edge turned by a
quarter turn in the negative sense and divided by its length. The program checks the sum 0, the order of the
angles, the convexity, the area 12 and the normals and lengths of the example.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

E = [np.array(v, float) for v in [(3, 0), (1, 2), (-2, 2), (-2, -1), (0, -3)]]
assert np.allclose(sum(E), 0.0)
ANG = [math.atan2(v[1], v[0]) % (2 * math.pi) for v in E]
assert ANG == sorted(ANG)

VERT = [np.zeros(2)]
for v in E[:-1]:
    VERT.append(VERT[-1] + v)
assert np.allclose(VERT, [(0, 0), (3, 0), (4, 2), (2, 4), (0, 3)])


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


# each turn is to the left: a convex polygon in the positive order
assert all(cross(E[k], E[(k + 1) % 5]) > 0 for k in range(5))
AREA = 0.5 * sum(cross(VERT[k], VERT[(k + 1) % 5]) for k in range(5))
assert abs(AREA - 12.0) < 1e-12

LEN = [float(np.linalg.norm(v)) for v in E]
U = [np.array((v[1], -v[0])) / L for v, L in zip(E, LEN)]
s5, s2 = math.sqrt(5), math.sqrt(2)
assert np.allclose(LEN, [3, s5, 2 * s2, s5, 3])
assert np.allclose(U, [(0, -1), (2 / s5, -1 / s5), (1 / s2, 1 / s2), (-1 / s5, 2 / s5), (-1, 0)])
# the normals are outer: the centre of P is on the inner side of each edge
CEN = sum(VERT) / 5
assert all(np.dot(CEN - VERT[k], U[k]) < 0 for k in range(5))
# Minkowski's condition: the lengths times the normals add up to 0
assert np.allclose(sum(L * u for L, u in zip(LEN, U)), 0.0)

ALT = ("Two panels. Left: five arrows from the origin, named e 1 to e 5, to the points (3, 0), (1, 2), (-2, 2), "
       "(-2, -1) and (0, -3). Right: the same five arrows placed head to tail; they go around a convex pentagon with "
       "the corners (0, 0), (3, 0), (4, 2), (2, 4) and (0, 3). From the middle of each edge a short coloured arrow "
       "points out of the pentagon, at a right angle to the edge: the unit outer normals u 1 to u 5.")

TIP = ["right", "above right", "above left", "left", "below"]
NPOS = ["below", "right", "above right", "above left", "left"]


@figure("g26-mnkp-edges", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def edgesfig(a, b):
    a.view(-2.6, 4.6, -3.6, 4.4)
    b.view(-1.6, 5.2, -1.6, 5.2)
    for k, v in enumerate(E):
        a.arrow((0.0, 0.0), tuple(v), color="ink", label=rf"e_{k + 1}", pos=TIP[k])
    a.point((0.0, 0.0), "0", pos="below right")
    b.region([tuple(p) for p in VERT], color="accent", k=0.85)
    for k, v in enumerate(E):
        p = VERT[k]
        b.arrow(tuple(p), tuple(p + v), color="ink")
        m = p + v / 2
        b.arrow(tuple(m), tuple(m + U[k]), color="accent", label=rf"u_{k + 1}", pos=NPOS[k])
    b.point((0.0, 0.0), "0", pos="below left")
