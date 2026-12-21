"""G3, Chapter 6, fig:gcv-area-ratio.

Left: the torus with A = 2 and R = 0.8 and two small regions, R1 = [57 d, 64 d] x [0, pi/4] with d = pi/36 on the
outer half and R2 = [28 d, 35 d] x [pi - pi/12, pi + pi/12] on the inner half (coordinates (u, v) of fig:gcv-torus).
Right: the unit sphere with their images under the Gauss map N(u, v) = (cos v cos u, cos v sin u, sin v). The ratio
of the area of N(R) to the area of R is close to |K| at the centre of R (thm:gcv-area-ratio). On the outer half the
image keeps the orientation, and on the inner half it reverses it.

The method: the program computes the areas of R1, R2 and of their images by the midpoint rule from |x_u x x_v| and
|N_u x N_v|, and checks that each ratio is within 3 percent of |K| at the centre. It also checks the sign of <N_u x
N_v, N>, positive on R1 and negative on R2.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
DU, DV = 2 * math.pi / 72, 2 * math.pi / 24
R1 = (57 * DU, 64 * DU, 0.0, 3 * DV)                    # cells 57..63 in u and 6..8 in v of the torus grid
R2 = (28 * DU, 35 * DU, math.pi - DV, math.pi + DV)     # cells 28..34 in u and 17..18 in v


def torus(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


def gauss(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def area(x, box, n=40):
    u0, u1, v0, v1 = box
    du, dv = (u1 - u0) / n, (v1 - v0) / n
    tot, sgn = 0.0, 0.0
    for i in range(n):
        for j in range(n):
            u, v = u0 + (i + 0.5) * du, v0 + (j + 0.5) * dv
            xu, xv = partials(x, u, v)
            c = np.cross(xu, xv)
            tot += np.linalg.norm(c) * du * dv
            sgn += c @ gauss(u, v)
    return tot, sgn


for box, sign in [(R1, 1), (R2, -1)]:
    a, _ = area(torus, box)
    b, s = area(gauss, box)
    vc = (box[2] + box[3]) / 2
    k = math.cos(vc) / (R * (A + R * math.cos(vc)))
    assert abs(b / a - abs(k)) < 0.03 * abs(k) and np.sign(s) == sign
ALT = ("Two panels. Left: a torus with two small curved patches marked on it, a wide one on the outside of the "
       "ring and a narrow one on the inside wall of the hole. Right: a sphere with the images of the two patches, "
       "side by side and of a similar size.")


def ball(u, v):
    return gauss(u, v)


def draw(ax, x, base, cells, boxes):
    """The grid base = (u0, u1, v0, v1, nu, nv) with the cells of the boxes left out, and the boxes on top."""
    u0, u1, v0, v1, nu, nv = base
    s = Scene(ax)
    s.surface(grid(x, u0, u1, v0, v1, nu, nv), color="muted", edge="muted", width=0.03, k=(0.5, 0.9),
              skip=lambda i, j: any(a <= i < b and c <= j < d for a, b, c, d in cells), cull=1)
    for (a, b, c, d), box, col in zip(cells, boxes, ("series1", "series2")):
        s.surface(grid(x, *box, b - a, d - c), color=col, edge=col, width=0.05, k=(0.3, 0.7), cull=1)
    s.draw()


@figure("g3-gcv-area-ratio", size=(FULL, 2.3), panels=2, ratios=(1.3, 0.7), share=False, view=(-60, 35), alt=ALT)
def ratio(a, b):
    draw(a, torus, (0, 2 * math.pi, -math.pi / 2, 3 * math.pi / 2, 72, 24), [(57, 64, 6, 9), (28, 35, 17, 19)],
         [R1, R2])
    images = [(R1[0], R1[1], R1[2], R1[3]), (R2[0] + math.pi, R2[1] + math.pi, -DV, DV)]
    draw(b, ball, (0, 2 * math.pi, -math.pi / 2, math.pi / 2, 72, 24), [(57, 64, 12, 18), (64, 71, 10, 14)],
         images)
