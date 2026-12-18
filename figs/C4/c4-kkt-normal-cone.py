"""C4, Chapter 3, fig:kkt-normal-cone. The normal cones of a pentagon.

C is the pentagon with the corners (0, 0), (3, 0), (4, 2), (2, 3), (0, 2), counterclockwise. The outer normal of the
edge from p to q is (q_2 - p_2, p_1 - q_1), scaled to length 1. At a vertex the normal cone is the wedge between the
normals of its two edges, and inside an edge it is the ray along the normal. The program checks that each wedge is
convex (the turn from one normal to the next is less than a half turn), and that for 2000 points z at a distance at
most 1 from C, the projection x = P_C(z) has z - x in N_C(x): z lies in the wedge of x or in the strip of an edge."""

import math
import random

from mhb.figlib import WIDE, figure, tint

C = [(0, 0), (3, 0), (4, 2), (2, 3), (0, 2)]
M = len(C)
RHO = 1.0


def normal(i):
    p, q = C[i], C[(i + 1) % M]
    n = (q[1] - p[1], p[0] - q[0])
    s = math.hypot(*n)
    return (n[0] / s, n[1] / s)


NORMALS = [normal(i) for i in range(M)]
for i in range(M):                                    # vertex i + 1 lies between edge i and edge i + 1
    a, b = NORMALS[i], NORMALS[(i + 1) % M]
    assert a[0] * b[1] - a[1] * b[0] > 0


def project(z):
    best = None
    for i in range(M):
        p, q = C[i], C[(i + 1) % M]
        d = (q[0] - p[0], q[1] - p[1])
        t = ((z[0] - p[0]) * d[0] + (z[1] - p[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
        t = min(max(t, 0.0), 1.0)
        x = (p[0] + t * d[0], p[1] + t * d[1])
        dist = math.hypot(z[0] - x[0], z[1] - x[1])
        if best is None or dist < best[0]:
            best = (dist, x, i, t)
    return best


def inside(z):
    return all((C[(i + 1) % M][0] - C[i][0]) * (z[1] - C[i][1]) - (C[(i + 1) % M][1] - C[i][1]) * (z[0] - C[i][0])
               >= 0 for i in range(M))


random.seed(3)
count = 0
while count < 2000:
    z = (random.uniform(-1, 5), random.uniform(-1, 4))
    if inside(z):
        continue
    dist, x, i, t = project(z)
    if dist > RHO:
        continue
    count += 1
    v = (z[0] - x[0], z[1] - x[1])
    if 1e-9 < t < 1 - 1e-9:                           # inside edge i: z - x is along its normal
        n = NORMALS[i]
        assert abs(v[0] * n[1] - v[1] * n[0]) < 1e-9 and v[0] * n[0] + v[1] * n[1] > 0
    else:                                             # at a vertex: z - x lies between the two normals
        j = (i + 1) % M if t >= 1 - 1e-9 else i      # the index of the vertex
        a, b = NORMALS[(j - 1) % M], NORMALS[j]
        assert a[0] * v[1] - a[1] * v[0] >= -1e-9 and v[0] * b[1] - v[1] * b[0] >= -1e-9


def wedge(j, n=40):
    """The normal cone at vertex j, cut at the radius RHO."""
    a, b = NORMALS[(j - 1) % M], NORMALS[j]
    a0, a1 = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
    if a1 < a0:
        a1 += 2 * math.pi
    v = C[j]
    return [v] + [(v[0] + RHO * math.cos(a0 + (a1 - a0) * k / n), v[1] + RHO * math.sin(a0 + (a1 - a0) * k / n))
                  for k in range(n + 1)]


ALT = ("A tinted pentagon. At each of its five corners a darker tinted wedge points outward, between the outer normals "
       "of the two edges that meet there. From the middle of each edge an arrow points straight out, the normal ray. "
       "Very light strips sweep out from each edge, and together with the wedges they form a band around the whole "
       "pentagon.")


@figure("c4-kkt-normal-cone", size=(WIDE, 2.7), alt=ALT)
def normal_cone(c):
    c.view(-1.2, 5.2, -1.2, 4.2)
    for i in range(M):
        p, q, n = C[i], C[(i + 1) % M], NORMALS[i]
        c.region([p, q, (q[0] + RHO * n[0], q[1] + RHO * n[1]), (p[0] + RHO * n[0], p[1] + RHO * n[1])],
                 color="accent", k=0.93)
    for j in range(M):
        c.region(wedge(j), color="accent", k=0.6)
    c.region(C, color="muted", k=0.75, edge="ink")
    for i in range(M):
        p, q, n = C[i], C[(i + 1) % M], NORMALS[i]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.arrow(m, (m[0] + 0.9 * RHO * n[0], m[1] + 0.9 * RHO * n[1]), color="accent", width=0.8)
    c.label((1.7, 1.4), "C")
