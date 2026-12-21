"""N7, Chapter 6, fig:refl-uniform-convex. Two unit vectors at the distance 1 and their midpoint, in the disc and in the square.

In the disc, x = (sqrt3/2, 1/2) and y = (sqrt3/2, -1/2) have |x - y| = 1, and their midpoint (sqrt3/2, 0) lies at
the depth 1 - sqrt3/2 below the sphere; by the parallelogram law each pair of unit vectors at the distance 1 has its
midpoint on the circle of the radius sqrt3/2. In the square, x = (1, 1/2) and y = (1, -1/2) have ||x - y||_inf = 1,
and their midpoint (1, 0) lies on the sphere. The program checks these numbers on many pairs of the circle.
"""

import math

from mhb.figlib import FULL, figure

R = math.sqrt(3) / 2
X, Y = (R, 0.5), (R, -0.5)
assert abs(math.dist(X, Y) - 1) < 1e-12 and abs(math.hypot(*X) - 1) < 1e-12
for i in range(360):
    a = 2 * math.pi * i / 360
    p, q = (math.cos(a), math.sin(a)), (math.cos(a + math.pi / 3), math.sin(a + math.pi / 3))
    assert abs(math.dist(p, q) - 1) < 1e-12
    assert abs(math.hypot((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) - R) < 1e-12
SX, SY = (1, 0.5), (1, -0.5)
assert max(abs(SX[0] - SY[0]), abs(SX[1] - SY[1])) == 1
assert max(abs((SX[0] + SY[0]) / 2), abs((SX[1] + SY[1]) / 2)) == 1

DISC = [(math.cos(2 * math.pi * i / 360), math.sin(2 * math.pi * i / 360)) for i in range(360)]
INNER = [(R * x, R * y) for x, y in DISC]

ALT = ("Two panels. Left: the unit disc, two points x and y on its circle at the distance 1, the chord between "
       "them, and its midpoint m inside the disc; a dashed circle of radius about 0.87 passes through m, and a "
       "short segment from m out to the circle marks the depth. Right: the unit square, two points x and y on its "
       "right side at the distance 1, and their midpoint m, which lies on the same side.")


def frame(c):
    c.view(-1.3, 1.6, -1.3, 1.3)


def pair(c, x, y):
    m = ((x[0] + y[0]) / 2, (x[1] + y[1]) / 2)
    c.segment(x, y, color="series2", width=0.9)
    for p, name, pos in ((x, "x", "above right"), (y, "y", "below right"), (m, "m", "left")):
        c.point(p, r=1.5)
        c.label(p, name, pos=pos, size="scriptsize", gap=2)
    return m


@figure("n7-refl-uniform-convex", size=(FULL, 2.1), panels=2, share=True, aspect="equal", alt=ALT)
def uniform_convex(left, right):
    frame(left)
    left.region(DISC, color="series1", k=0.88, edge="series1", width=0.9)
    left.path(INNER + [INNER[0]], color="muted", width=0.6, dash="dashed")
    m = pair(left, X, Y)
    left.segment(m, (1, 0), color="ink", width=1.1)
    left.label((1, 0), r"\delta_X(1)", pos="right", size="scriptsize", gap=2)
    left.caption = r"$\lVert \cdot \rVert_2$"
    frame(right)
    right.region([(1, -1), (1, 1), (-1, 1), (-1, -1)], color="series1", k=0.88, edge="series1", width=0.9)
    pair(right, SX, SY)
    right.caption = r"$\lVert \cdot \rVert_\infty$"
