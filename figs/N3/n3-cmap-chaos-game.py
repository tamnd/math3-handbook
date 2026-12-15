"""N3, Chapter 8, fig:cmap-chaos-game.

The chaos game for the Sierpinski triangle with the corners (0, 0), (1, 0) and (1/2, sqrt(3)/2). From the start
x_0 = (-0.4, 0.95), outside the triangle, each step moves halfway to a corner chosen at random, with a fixed seed.
The first six points are joined by a dashed line. The figure shows the first 1000 points.

The method: the program checks that the distance from x_n to the triangle is at most 2^(-n) times that of x_0, and
that the points from n = 20 on all lie within 10^(-5) of the triangle.
"""

import math
import random

from mhb.figlib import FULL, figure, style

V = ((0.0, 0.0), (1.0, 0.0), (0.5, math.sqrt(3) / 2))
S3 = math.sqrt(3)


def dist_triangle(p):
    # The distance from p to the closed triangle: 0 inside, else the distance to the nearest side.
    x, y = p
    if y >= 0 and y <= S3 * x and y <= S3 * (1 - x):
        return 0.0
    best = math.inf
    for a, b in ((V[0], V[1]), (V[1], V[2]), (V[2], V[0])):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = max(0.0, min(1.0, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.hypot(x - a[0] - t * dx, y - a[1] - t * dy))
    return best


rng = random.Random(4)
PTS = [(-0.4, 0.95)]
for _ in range(999):
    v = rng.choice(V)
    PTS.append(((PTS[-1][0] + v[0]) / 2, (PTS[-1][1] + v[1]) / 2))
D0 = dist_triangle(PTS[0])
assert D0 > 0.4
for n, p in enumerate(PTS):
    assert dist_triangle(p) <= D0 * 2.0 ** -n + 1e-12
assert all(dist_triangle(p) < 1e-5 for p in PTS[20:])
ALT = ("A dashed triangle outline. A start point lies outside it at the upper left. A dashed path of five jumps "
       "leads from it into the triangle. A cloud of a thousand small dots fills the triangle in the Sierpinski "
       "pattern: three corner triangles with an empty middle, and the same pattern inside each of them.")


@figure("n3-cmap-chaos-game", size=(FULL * 0.55, 2.4), aspect="equal", alt=ALT)
def chaos(c):
    c.view(-0.5, 1.08, -0.06, 1.02)
    c.polyline(list(V) + [V[0]], color="muted", width=0.4, dash="dashed")
    for p in PTS[6:]:
        c.point(p, color="accent", r=0.45)
    c.polyline(PTS[:6], color="ink", width=style.CTRL, dash="dashed")
    for p in PTS[:6]:
        c.point(p, color="ink", r=1.1)
    c.label(PTS[0], "x_0", pos="left", size="footnotesize")
    c.label(PTS[1], "x_1", pos="above", size="footnotesize")
