"""N11, Chapter 4, fig:edq-lshape. A uniform and a graded mesh of the L-shaped domain.

Both meshes have 8 intervals on each side of length 1. A vertex at the distance d from the corner in the maximum
norm moves to the distance d^2 on its ray, as in alg:edq-lshape. The program checks the longest and the shortest
interval on the axis and the smallest angle.
"""

import math

from mhb.figlib import FULL, figure

N = 8


def graded(x, y):
    d = max(abs(x), abs(y))
    return x * d, y * d


def triangles(f):
    out = []
    for j in range(2 * N):
        for i in range(2 * N):
            if i >= N and j < N:
                continue
            a, b, c, d = ((i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1))
            for t in ((a, b, d), (a, d, c)):
                out.append([f(p[0] / N - 1, p[1] / N - 1) for p in t])
    return out


def smallest(ts):
    best = math.pi
    for t in ts:
        for k in range(3):
            a, b, c = t[k], t[(k + 1) % 3], t[(k + 2) % 3]
            u, v = (b[0] - a[0], b[1] - a[1]), (c[0] - a[0], c[1] - a[1])
            best = min(best, math.atan2(abs(u[0] * v[1] - u[1] * v[0]), u[0] * v[0] + u[1] * v[1]))
    return math.degrees(best)


UNIFORM, GRADED = triangles(lambda x, y: (x, y)), triangles(graded)
assert len(UNIFORM) == len(GRADED) == 6 * N * N
assert graded(1 / N, 0)[0] == 1 / 64 and abs((1 - graded(7 / N, 0)[0]) * N - 1.875) < 1e-12
assert abs(smallest(UNIFORM) - 45) < 1e-9 and 15 < smallest(GRADED) < 20

ALT = ("Two L-shaped domains, each a square without its lower right quarter, with a net of triangles. (a) All "
       "triangles have the same size. (b) The triangles are very small at the inner corner and grow toward the outer"
       " sides.")


@figure("n11-edq-lshape", size=(FULL * 0.95, 2.3), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c, mesh in ((one, UNIFORM), (two, GRADED)):
        c.view(-1.03, 1.03, -1.03, 1.03)
        sides = {tuple(sorted((t[k], t[(k + 1) % 3]))) for t in mesh for k in range(3)}
        for p, q in sorted(sides):
            c.segment(p, q, color="accent", width=0.4)
        c.path([(-1, -1), (0, -1), (0, 0), (1, 0), (1, 1), (-1, 1)], color="ink", width=1.2, closed=True)
