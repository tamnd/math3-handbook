"""G26, Chapter 1, fig:cvxh-discs. Three discs that meet two by two around a hole, and four discs of which each three
meet, with a common point.

Left: discs of radius 1 about the corners of an equilateral triangle with side 1.8. Two centres are 1.8 < 2 apart, so
each two discs meet. The centre of the triangle is 1.8/sqrt(3) > 1 from each corner, and it is the point that is
nearest to all three centres at the same time, so no point lies in all three discs. Right: discs of radius 1 about
(+-0.65, +-0.65). The origin is 0.919 < 1 from each centre, so it lies in all four. The program checks these facts
on a grid as well and finds the common part of the four discs as a star about the origin.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

S = 1.8
TRI = [(S / math.sqrt(3) * math.cos(a), S / math.sqrt(3) * math.sin(a)) for a in (math.pi / 2, 7 * math.pi / 6, 11 * math.pi / 6)]
SQ = [(0.65, 0.65), (-0.65, 0.65), (-0.65, -0.65), (0.65, -0.65)]
COLS = ("series1", "series2", "series3", "series4")

g = np.linspace(-2.2, 2.2, 441)
X, Y = np.meshgrid(g, g)


def inside(c):
    return (X - c[0]) ** 2 + (Y - c[1]) ** 2 <= 1


for i in range(3):
    for j in range(i + 1, 3):
        assert math.dist(TRI[i], TRI[j]) < 2 and (inside(TRI[i]) & inside(TRI[j])).any()
assert S / math.sqrt(3) > 1 and not (inside(TRI[0]) & inside(TRI[1]) & inside(TRI[2])).any()
assert all(math.hypot(*c) < 1 for c in SQ)


def ray(c, u):
    """The distance from the origin to the circle about c in the direction u, for the origin inside the disc."""
    b = u[0] * c[0] + u[1] * c[1]
    return b + math.sqrt(b * b - (c[0] ** 2 + c[1] ** 2 - 1))


CORE = []
for k in range(360):
    a = 2 * math.pi * k / 360
    u = (math.cos(a), math.sin(a))
    r = min(ray(c, u) for c in SQ)
    CORE.append((r * u[0], r * u[1]))
assert all(math.dist(p, c) <= 1 + 1e-9 for p in CORE for c in SQ)


def between(c, p, q, k=12):
    """Points of the short arc of the circle about c from p to q."""
    a = math.atan2(p[1] - c[1], p[0] - c[0])
    b = math.atan2(q[1] - c[1], q[0] - c[0])
    d = (b - a + math.pi) % (2 * math.pi) - math.pi
    return [(c[0] + math.cos(a + d * i / k), c[1] + math.sin(a + d * i / k)) for i in range(k)]


# The hole: its corners are the inner crossing points of two circles, at S/(2 sqrt 3) - sqrt(1 - S^2/4) from the centre.
H = S / (2 * math.sqrt(3)) - math.sqrt(1 - S * S / 4)
COR = [(-H * c[0] / math.hypot(*c), -H * c[1] / math.hypot(*c)) for c in TRI]
HOLE = [p for i in range(3) for p in between(TRI[i], COR[(i + 1) % 3], COR[(i + 2) % 3])]
assert H > 0 and all(min(math.dist(p, c) for c in TRI) >= 1 - 1e-9 for p in HOLE)

ALT = ("Two pictures. Left: three equal circles whose centres form an equilateral triangle. Each two circles overlap, "
       "but a small dark triangle with curved sides in the middle is in none of the three discs. Right: four equal circles about the "
       "corners of a small square. Each three overlap, and a shaded part about the centre of the square lies in all four.")


@figure("g26-cvxh-discs", size=(FULL * 0.8, 2.0), panels=2, alt=ALT)
def discs(a, b):
    for c in (a, b):
        c.view(-2.1, 2.1, -2.1, 2.1)
    for c, col in zip(TRI, COLS):
        a.circle(c, 1, color=col, width=0.9)
    a.polygon(HOLE, color="ink", width=0.3, fill="ink")
    for c, col in zip(SQ, COLS):
        b.circle(c, 1, color=col, width=0.9)
    b.polygon(CORE, color="ink", width=0.5, fill=tint("ink", 0.75))
    b.point((0, 0), r=1.2)
