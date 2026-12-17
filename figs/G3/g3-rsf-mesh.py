"""G3, Chapter 3, fig:rsf-mesh.

Left: the triangle mesh of alg:rsf-mesh on the unit sphere, from the chart by longitude and latitude with 16 x 8
cells, each cut along a diagonal. Right: the error 4 pi - A_n of the mesh area with 2n x n cells against n, for
n = 25, 50, 100, 200, on logarithmic axes, with a dashed line of slope -2 below the points.

The method: the same algorithm as the Go package examples/G3/surface. The program asserts the four errors that the
Go test prints, 4.13e-2, 1.03e-2, 2.58e-3 and 6.46e-4, and that each doubling of n divides the error by 4 to 1%.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def sphere(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def tri(a, b, c):
    return np.linalg.norm(np.cross(b - a, c - a)) / 2


def mesh_area(n):
    P = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 2 * n, n)
    a, b, c, d = P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]
    t1 = np.linalg.norm(np.cross(b - a, c - a), axis=2) / 2
    t2 = np.linalg.norm(np.cross(c - a, d - a), axis=2) / 2
    return float((t1 + t2).sum())


NS = [25, 50, 100, 200]
ERR = [4 * math.pi - mesh_area(n) for n in NS]
assert [f"{e:.2e}" for e in ERR] == ["4.13e-02", "1.03e-02", "2.58e-03", "6.46e-04"]
for e0, e1 in zip(ERR, ERR[1:]):
    assert abs(e0 / e1 - 4) < 0.04
ALT = ("Two panels. Left: a sphere covered by a grid of 16 by 8 cells in longitude and latitude, each cell cut into two "
       "triangles. Right: four points on logarithmic axes, the error of the mesh area falling from about 4 times 10 to "
       "the -2 at n = 25 to about 6 times 10 to the -4 at n = 200, along a dashed line of slope -2.")


@figure("g3-rsf-mesh", size=(FULL, 2.3), panels=2, ratios=(0.8, 1.2), share=False, view=(-60, 25), alt=ALT)
def meshfig(a, b):
    s = Scene(a)
    P = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 16, 8)
    s.surface(P, color="accent", edge="ink", width=0.3, k=(0.3, 0.85))
    for i in range(16):
        for j in range(8):
            s.curve([P[i, j], P[i + 1, j + 1]], color="ink", width=0.3, bias=0.01)
    s.draw()
    X = [math.log10(n) for n in NS]
    Y = [math.log10(e) for e in ERR]
    x0, x1, y0, y1 = 1.3, 2.4, -3.4, -1.2
    sx, sy = 2.6 / (x1 - x0), 1.8 / (y1 - y0)

    def T(x, y):
        return ((x - x0) * sx, (y - y0) * sy)

    b.axes(0, (x1 - x0) * sx, 0, (y1 - y0) * sy, xlabel="n", ylabel=r"4\pi - A_n",
           xticks=[T(x, y0)[0] for x in X], xticklabels=[str(n) for n in NS],
           yticks=[T(x0, k)[1] for k in (-3, -2)], yticklabels=["10^{-3}", "10^{-2}"])
    b.path([T(x, Y[0] - 0.3 - 2 * (x - X[0])) for x in (X[0], X[-1])], color="muted", width=0.6, dash="dashed")
    b.path([T(x, y) for x, y in zip(X, Y)], color="accent", width=0.8)
    for x, y in zip(X, Y):
        b.point(T(x, y), r=1.6, color="accent")
    b.label(T(X[2], Y[0] - 0.3 - 2 * (X[2] - X[0])), r"\text{slope } -2", pos="below left", color="muted")
