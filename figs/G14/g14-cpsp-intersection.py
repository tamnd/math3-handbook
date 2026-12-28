"""G14, Chapter 3, fig:cpsp-intersection. A quadric and a cubic surface in an affine part of space and their curve.

The quadric is the cylinder y^2 + z^2 = 1, the cubic is y = 0.55 x^3 - 1.3 x. Both are drawn as narrow flat strips. The
program checks that the drawn points of the curve satisfy both equations.
"""

from math import cos, pi, sin, sqrt

from mhb.figlib import figure

VIEW = (-62, 24)


def cubic(x):
    return 0.55 * x ** 3 - 1.3 * x


low, high = 1.5, 2.0
for _ in range(60):                     # the place where the cubic leaves the cylinder
    mid = (low + high) / 2
    low, high = (mid, high) if cubic(mid) < 1 else (low, mid)
END = low
assert abs(cubic(END) - 1) < 1e-9
assert all(abs(cubic(END * i / 200)) <= 1 for i in range(-200, 201))
STEPS = 120
XS = [END * sin(pi * i / STEPS) for i in range(-STEPS // 2, STEPS // 2 + 1)]
UPPER = [(x, cubic(x), sqrt(max(0.0, 1 - cubic(x) ** 2))) for x in XS]
LOWER = [(x, y, -z) for x, y, z in reversed(UPPER)]
CURVE = UPPER + LOWER[1:]
assert all(abs(y * y + z * z - 1) < 1e-9 and abs(y - cubic(x)) < 1e-9 for x, y, z in CURVE)

ALT = ("A round cylinder in one color and a curved vertical sheet in a second color that winds through it. "
       "The sheet has the shape of the graph of a cubic polynomial. A thick closed curve on both surfaces marks where "
       "they meet.")


@figure("g14-cpsp-intersection", size=(4.6, 2.9), view=VIEW, alt=ALT)
def intersection(c):
    n, length = 60, 2.35
    ring = [(cos(2 * pi * i / n), sin(2 * pi * i / n)) for i in range(n + 1)]
    for (y0, z0), (y1, z1) in zip(ring, ring[1:]):
        c.polygon3([(-length, y0, z0), (length, y0, z0), (length, y1, z1), (-length, y1, z1)], fill="series1",
                   k=0.72, opacity=0.6, edge=None)
    m, wide, high_ = 50, 2.02, 1.45
    xs = [-wide + 2 * wide * i / m for i in range(m + 1)]
    for a, b in zip(xs, xs[1:]):
        c.polygon3([(a, cubic(a), -high_), (b, cubic(b), -high_), (b, cubic(b), high_), (a, cubic(a), high_)],
                   fill="series2", k=0.72, opacity=0.6, edge=None)
    for x in (-length, length):
        c.path([(x, y, z) for y, z in ring], color="series1", width=0.7)
    for z in (-high_, high_):
        c.path([(x, cubic(x), z) for x in xs], color="series2", width=0.7)
    c.path(CURVE, color="ink", width=1.6)
