"""G12, Chapter 12, fig:mahl-heisenberg.

The box [0, 1]^3 in the Heisenberg group, seen from the front, with x to the right, y to the back and z upward. The
horizontal lines on the face y = 0 go to the sloped lines on the face y = 1.

The program checks the product rule for the gluing, and that right multiplication by one integer point brings each of
1000 random points into the box.
"""

import math
import random

from mhb.figlib import FULL, figure, tint


def product(g, h):
    return g[0] + h[0], g[1] + h[1], g[2] + h[2] + g[0] * h[1]


R = random.Random(12)
for _ in range(1000):
    g = tuple(R.uniform(-5, 5) for _ in range(3))
    a, b = -math.floor(g[0]), -math.floor(g[1])
    c0 = -math.floor(g[2] + g[0] * b)
    assert all(0 <= t < 1 for t in product(g, (a, b, c0)))
    hits = sum(all(0 <= t < 1 for t in product(g, (a + i, b + j, c0 + k)))
               for i in (-1, 0, 1) for j in (-1, 0, 1) for k in range(-12, 13))
    assert hits == 1
    p = product((g[0], 0, g[2]), (0, 1, 0))
    assert math.isclose(p[2], g[2] + g[0]) and p[:2] == (g[0], 1)
ALT = ("A cube in oblique view. The front face has four horizontal lines. The back face has lines of slope 1, broken at the "
       "top edge and continued from the bottom edge. An arrow goes from a point in front to its image behind.")


def P(x, y, z):
    return 2.6 * x + 1.75 * y, 2.6 * z + 1.05 * y


@figure("g12-mahl-heisenberg", size=(0.7 * FULL, 2.7), alt=ALT)
def picture(c):
    back = [P(0, 1, 0), P(1, 1, 0), P(1, 1, 1), P(0, 1, 1)]
    c.polygon(back, fill=tint("accent", 0.85), color="accent", width=0.8, layer=0)
    front = [P(0, 0, 0), P(1, 0, 0), P(1, 0, 1), P(0, 0, 1)]
    c.path(front, closed=True, color="ink", width=1.1, layer=2)
    for i, (x, z) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        c.path([P(x, 0, z), P(x, 1, z)], color="muted" if i == 0 else "ink", width=0.9, dash="dashed" if i == 0 else "solid")
    c.path([P(0, 1, 1), P(1, 1, 1), P(1, 1, 0)], color="ink", width=0.9, layer=2)
    for z in (0.2, 0.4, 0.6, 0.8):
        c.path([P(0, 0, z), P(1, 0, z)], color="ink", width=0.7)
        c.path([P(0, 1, z), P(1 - z, 1, 1)], color="accent", width=1.0)
        c.path([P(1 - z, 1, 0), P(1, 1, z)], color="accent", width=1.0)
    p, q = P(0.5, 0, 0.2), P(0.5, 1, 0.7)
    c.arrow(p, q, color="ink", width=1.2, layer=4)
    c.point(p, color="ink", r=2.0)
    c.point(q, color="accent", r=2.0)
    c.label(P(0.5, 0, 0), "x", pos="below", gap=4)
    c.label(P(1, 0.5, 0), "y", pos="below right", gap=4)
    c.label(P(0, 0, 0.5), "z", pos="left", gap=4)
