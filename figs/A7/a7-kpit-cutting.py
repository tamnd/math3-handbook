"""A7, Chapter 7, fig:kpit-cutting. Cutting a solid block by equations.

The block is [-1.2, 1.2]^2 x [0, 1.6] in R^3, of dimension 3. The equation z = x^2 + y^2 cuts it to a piece of a
paraboloid, a surface. The second equation z = 1 cuts that to the circle x^2 + y^2 = 1 at height 1. The program checks
that the drawn piece of the paraboloid lies in the block and that the circle satisfies both equations.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

A, H, RMAX, N = 1.2, 1.6, 1.2, 32


def para(r, a):
    return (r * math.cos(a), r * math.sin(a), r * r)


for r in np.linspace(0, RMAX, 7):
    for a in np.linspace(0, 2 * math.pi, 13):
        x, y, z = para(r, a)
        assert abs(x) <= A + 1e-12 and abs(y) <= A + 1e-12 and 0 <= z <= H
for a in np.linspace(0, 2 * math.pi, 13):
    x, y, z = para(1.0, a)
    assert abs(z - (x * x + y * y)) < 1e-12 and abs(z - 1) < 1e-12

ALT = ("Three panels. A solid box; the same box with a bowl shaped paraboloid inside it; the box and the paraboloid "
       "with the circle at height 1 drawn thick.")

CORNERS = [(-A, -A), (A, -A), (A, A), (-A, A)]


def block(c, solid):
    if solid:
        faces = [[(x, y, 0) for x, y in CORNERS], [(x, y, H) for x, y in CORNERS]]
        for (x0, y0), (x1, y1) in zip(CORNERS, CORNERS[1:] + CORNERS[:1]):
            faces.append([(x0, y0, 0), (x1, y1, 0), (x1, y1, H), (x0, y0, H)])
        for f in faces:
            c.polygon3(f, fill="accent", k=0.8, opacity=0.35, edge=None)
    for (x0, y0), (x1, y1) in zip(CORNERS, CORNERS[1:] + CORNERS[:1]):
        for z in (0, H):
            c.segment3((x0, y0, z), (x1, y1, z), color="muted", width=0.6)
        c.segment3((x0, y0, 0), (x0, y0, H), color="muted", width=0.6)


def paraboloid(c, k, opacity):
    rs = np.linspace(0, RMAX, 7)
    angs = [2 * math.pi * j / N for j in range(N + 1)]
    for r0, r1 in zip(rs[:-1], rs[1:]):
        for a0, a1 in zip(angs[:-1], angs[1:]):
            c.polygon3([para(r0, a0), para(r1, a0), para(r1, a1), para(r0, a1)], fill="accent", k=k,
                       opacity=opacity, edge=None)


@figure("a7-kpit-cutting", size=(WIDE, 2.0), panels=3, view=(-55, 22), alt=ALT)
def cutting(left, mid, right):
    block(left, True)
    block(mid, False)
    paraboloid(mid, 0.7, 0.6)
    block(right, False)
    paraboloid(right, 0.85, 0.3)
    angs = [2 * math.pi * j / N for j in range(N + 1)]
    for a0, a1 in zip(angs[:-1], angs[1:]):
        right.segment3(para(1.0, a0), para(1.0, a1), color="accent", width=1.6)
