"""C17, Chapter 8, fig:cprg-folds. The polygons of k folds, and one fold.

(a) The unit circle, the square of k = 1 fold (|x1| + |x2| <= sqrt 2) and the octagon of k = 2 folds. The polygon of
k folds has N = 2^(k+1) sides, the outer normals at the angles (2j + 1) pi/N, the distance 1 from 0, and its
vertices at the angles 2 j pi/N on the circle of radius 1/cos(pi/N).
(b) One fold with phi = pi/4: the point p = (0.9, 0.3) of the quadrant, its image R p under the rotation by -phi,
and the fold F(p) = (cos phi p1 + sin phi p2, |-sin phi p1 + cos phi p2|) in the wedge of angle phi.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def polygon(k, t=1.0):
    n = 2 ** (k + 1)
    rv = t / math.cos(math.pi / n)
    return [(rv * math.cos(2 * j * math.pi / n), rv * math.sin(2 * j * math.pi / n)) for j in range(n)]


for k in (1, 2, 3):
    n = 2 ** (k + 1)
    pts = polygon(k)
    for j in range(n):                    # each edge is at distance 1, with the normal at (2j + 1) pi/n
        th = (2 * j + 1) * math.pi / n
        a, b = np.array(pts[j]), np.array(pts[(j + 1) % n])
        nv = np.array([math.cos(th), math.sin(th)])
        assert abs(a @ nv - 1) < 1e-12 and abs(b @ nv - 1) < 1e-12
assert abs(polygon(1)[0][0] - math.sqrt(2)) < 1e-12

PHI = math.pi / 4
C, S = math.cos(PHI), math.sin(PHI)
P = np.array([0.9, 0.3])
RP = np.array([C * P[0] + S * P[1], -S * P[0] + C * P[1]])
FP = np.array([RP[0], abs(RP[1])])
assert RP[1] < 0 and abs(np.linalg.norm(RP) - np.linalg.norm(P)) < 1e-12
assert 0 <= FP[1] <= math.tan(PHI) * FP[0]

ALT = ("Two panels. Left: the unit circle with a square around it whose corners lie on the axes at distance "
       "square root of 2, and an octagon around it whose corners lie on the axes and the diagonals at distance "
       "about 1.08. Both touch the circle at the midpoints of their sides. Right: a shaded quadrant and a darker "
       "wedge of angle 45 degrees above the positive horizontal axis. A point p in the quadrant is rotated "
       "clockwise by 45 degrees to a point R p below the axis, and is then reflected up to the point F of p in "
       "the wedge.")


@figure("c17-cprg-folds", size=(FULL, 2.5), panels=2, share=False, aspect="equal", alt=ALT)
def folds(a, b):
    a.view(-1.6, 1.6, -1.6, 1.6)
    a.segment((-1.55, 0), (1.55, 0), color="muted", width=0.5, arrow="->")
    a.segment((0, -1.55), (0, 1.55), color="muted", width=0.5, arrow="->")
    a.circle((0, 0), 1.0, color="muted", width=0.8, dash="dashed")
    a.region(polygon(1), color="accent", k=0.88, edge="accent", width=1.0)
    a.polygon(polygon(2), color="accent", width=1.3)
    a.label((0.95, 0.95), "k = 1", pos=45, gap=2, color="accent")
    a.label(polygon(2)[3], "k = 2", pos=135, gap=3, color="accent")
    a.point((math.sqrt(2), 0), r"\sqrt2", pos="below right")
    a.caption = "polygons of $k$ folds"

    b.view(-0.25, 1.25, -0.75, 1.15)
    quad = [(0, 0), (1.1, 0), (1.1, 1.1), (0, 1.1)]
    b.region(quad, color="accent", k=0.92)
    b.region([(0, 0), (1.1, 0), (1.1, 1.1 * math.tan(PHI))], color="accent", k=0.7)
    b.segment((-0.2, 0), (1.2, 0), color="muted", width=0.5, arrow="->")
    b.segment((0, -0.7), (0, 1.1), color="muted", width=0.5, arrow="->")
    b.segment((0, 0), (1.1, 1.1), color="muted", width=0.5, dash="dashed")
    r = float(np.linalg.norm(P))
    a0, a1 = math.atan2(P[1], P[0]), math.atan2(RP[1], RP[0])
    arc = [(r * math.cos(u), r * math.sin(u)) for u in np.linspace(a0, a1, 40)]
    b.path(arc, color="ink", width=0.8, dash="dashed", arrow="->")
    b.arrow(tuple(RP), tuple(FP), color="accent", width=0.8, dash="dashed")
    b.point(tuple(P), "p", pos="right")
    b.point(tuple(RP), "R p", pos="right")
    b.point(tuple(FP), "F(p)", pos="left")
    b.angle((0, 0), (1, 0), (1, 1), label=r"\varphi", r=22)
    b.caption = "one fold"
