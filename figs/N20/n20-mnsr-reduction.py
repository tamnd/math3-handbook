"""N20, Chapter 11, fig:mnsr-reduction. A cone in space with a singular ray and its blow-up at a point p of the ray.

The boundary is the graph t = f(x, y) = 0.6 |y| - 0.25 y^2 / x for x > 0. The program checks that f is homogeneous of
degree 1 and that the magnified graphs at p = (1, 0, 0) converge to 0.6 |y|, which does not depend on x.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import FILL, tint

A, B, Y = 0.6, 0.25, 0.8


def f(x, y):
    return A * abs(y) - B * y * y / x


for x, y in ((0.7, 0.2), (1.2, -0.5)):
    assert all(math.isclose(f(s * x, s * y), s * f(x, y)) for s in (0.3, 2.5))
GAP = [max(abs(f(1 + r * x, r * y) / r - A * abs(y)) for x in (-1, 0, 1) for y in (-1, -0.4, 0.7))
       for r in (0.1, 0.01, 0.001)]
assert GAP[0] > 9 * GAP[1] > 81 * GAP[2] and GAP[2] < 1e-3
ALT = ("(a) A cone with its vertex 0 on the left. It looks like a folded sheet that opens to the right, with two "
       "curved sides that rise from a thick ray. The point p lies on the ray in a small circle. (b) Two flat half-"
       "planes that meet in a thick line through p like an open book. The curve of the section through p is drawn "
       "darker: a corner with straight sides.")


@figure("n20-mnsr-reduction", size=(FULL * 0.95, 2.5), panels=2, share=False, ratios=(1.25, 1), view=(-60, 46), alt=ALT)
def draw(a, b):
    ys = np.linspace(-Y, Y, 17)
    xs = np.linspace(0, 1.8, 10)

    def sheet(c, points):
        quads = []
        for i in range(len(points) - 1):
            for j in range(len(points[0]) - 1):
                quads.append((j, [points[i][j], points[i + 1][j], points[i + 1][j + 1], points[i][j + 1]]))
        for j, q in sorted(quads, key=lambda q: float(c.camera.depth(np.mean(q[1], axis=0)))):
            c.path(q, closed=True, color="light", width=0.2, layer=FILL, fill=tint("accent", 0.84 if j < 8 else 0.68))

    cone = [[np.array([x, x * y, x * f(1, y)]) for y in ys] for x in xs]
    book = [[np.array([x, y, A * abs(y)]) for y in ys] for x in np.linspace(-1, 1, 9)]
    sheet(a, cone)
    sheet(b, book)
    for points in (cone, book):
        for q in points:
            assert abs(q[8][2]) < 1e-12 and abs(q[8][1]) < 1e-12
    for y in (0, 16):
        a.segment(cone[0][y], cone[-1][y], color="muted", width=0.7)
        b.segment(book[0][y], book[-1][y], color="muted", width=0.7)
    a.path(cone[-1], color="muted", width=0.7)
    a.path([np.array([1, y, f(1, y)]) for y in ys], color="ink", width=1.0)
    b.path(book[-1], color="muted", width=0.7)
    b.path(book[0], color="muted", width=0.7)
    b.path([(0, y, A * abs(y)) for y in ys], color="ink", width=1.0)
    a.segment((0, 0, 0), (1.95, 0, 0), color="accent", width=1.8)
    b.segment((-1.15, 0, 0), (1.15, 0, 0), color="accent", width=1.8)
    p = np.array([1.0, 0, 0])
    a.path([p + 0.16 * (math.cos(t) * a.camera.right + math.sin(t) * a.camera.up) for t in np.linspace(0, 2 * math.pi, 49)],
           color="ink", width=0.6)
    a.point(p, "p", pos="below", gap=15)
    a.point((0, 0, 0), "0", pos="left", gap=3)
    b.point((0, 0, 0), "p", pos="below", gap=5)
