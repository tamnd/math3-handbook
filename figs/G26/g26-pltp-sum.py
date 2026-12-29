"""G26, Chapter 3, fig:pltp-sum. The sum of the triangle T = conv{(1, 0), (0, 1), (-1, -1)} and the square
C = [-1, 1]^2, and the common refinement of their fans.

The program forms the 12 sums of a vertex of T and a vertex of C, keeps the vertices of their hull, and checks that
there are seven: (2, 1), (1, 2), (-1, 2), (-2, 0), (-2, -2), (0, -2) and (2, -1). It checks that the outer normals
of the seven edges are, up to positive factors, the four normals of C and the three normals of T.
"""

import math

from mhb.figlib import FULL, figure

T = [(1, 0), (0, 1), (-1, -1)]
C = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
PTS = sorted({(a[0] + b[0], a[1] + b[1]) for a in T for b in C})


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(pts):
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


H = hull(PTS)
assert set(H) == {(2, 1), (1, 2), (-1, 2), (-2, 0), (-2, -2), (0, -2), (2, -1)}


def direction(v):
    g = math.gcd(abs(v[0]), abs(v[1]))
    return (v[0] // g, v[1] // g)


EDGE_NORMALS = {direction((H[(i + 1) % 7][1] - H[i][1], H[i][0] - H[(i + 1) % 7][0])) for i in range(7)}
assert EDGE_NORMALS == {(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-2, 1), (1, -2)}
assert len(EDGE_NORMALS) == len(H) == 7

RAYS_C = [(1, 0), (0, 1), (-1, 0), (0, -1)]
RAYS_T = [(1, 1), (-2, 1), (1, -2)]


def unit(v, r=1.0):
    n = math.hypot(*v)
    return (r * v[0] / n, r * v[1] / n)


ALT = ("Two panels. Left: a shaded heptagon with the corners (2, 1), (1, 2), (-1, 2), (-2, 0), (-2, -2), (0, -2) and "
       "(2, -1). Right: seven rays from the origin; four solid rays point along the coordinate axes and three dashed "
       "rays point in the directions (1, 1), (-2, 1) and (1, -2).")


@figure("g26-pltp-sum", size=(FULL, 2.6), panels=2, cols=2, alt=ALT)
def sumfig(left, right):
    left.view(-3.3, 3.3, -2.6, 2.6)
    left.region(H, color="accent", edge="accent")
    for p in H:
        left.point(p, r=1.2)
    left.label((0, 0), "T + C", pos="center")
    for p, pos in [((2, 1), "right"), ((1, 2), "above"), ((-1, 2), "above"), ((-2, 0), "left"),
                   ((-2, -2), "below left"), ((0, -2), "below"), ((2, -1), "right")]:
        left.label(p, f"({p[0]},{p[1]})", pos=pos)
    right.view(-2.2, 2.2, -2.2, 2.2)
    for v in RAYS_C:
        right.segment((0, 0), unit(v, 1.7), color="ink", width=0.8)
    for v in RAYS_T:
        right.segment((0, 0), unit(v, 1.7), color="accent", width=0.8, dash="dashed")
    right.point((0, 0), r=1.2)
    for v, pos in [((1, 1), "above right"), ((-2, 1), "left"), ((1, -2), "below")]:
        right.label(unit(v, 1.7), f"({v[0]},{v[1]})", pos=pos)
