"""A7, Chapter 11, fig:rlr-cone. The cone xz = y^2 and three lines on it with independent directions.

With x = u + v and z = u - v the cone is u^2 = v^2 + y^2, and its axis is vertical in the picture. The program checks that
the three lines lie on the cone and that the determinant of their directions is not 0.
"""

import math

from mhb.figlib import WIDE, figure, tint

B, ROT = 0.3, math.radians(28)


def project(x, y, z):
    """A parallel projection of (x, y, z); the axis x = z, y = 0 of the cone is vertical."""
    u, v = (x + z) / 2, (x - z) / 2
    return (v * math.cos(ROT) - y * math.sin(ROT), u + B * (v * math.sin(ROT) + y * math.cos(ROT)))


rim = lambda s: [(s * (1 + math.cos(a)), s * math.sin(a), s * (1 - math.cos(a)))
                 for a in (2 * math.pi * k / 96 for k in range(97))]
assert all(abs(x * z - y * y) < 1e-9 for s in (1, -1) for x, y, z in rim(s))
D = [(1, 0, 0), (0, 0, 1), (1, 1, 1)]
assert all((t * x) * (t * z) == (t * y) ** 2 for x, y, z in D for t in (-2, -1, 0, 1, 2))
(a, b, c0), (d, e, f), (g, h, i) = D
assert a * (e * i - f * h) - b * (d * i - f * g) + c0 * (d * h - e * g) != 0
SCALE = [2, 2, 1]                                       # to reach the rims x + z = 2 and x + z = -2
NAMES = [("(1, 0, 0)", "right"), ("(0, 0, 1)", "left"), ("(1, 1, 1)", "above")]

ALT = ("A double cone with a vertical axis and light rulings. Three thick dark lines on the cone cross at the vertex. Their "
       "upper ends on the rim are marked (1, 0, 0), (0, 0, 1) and (1, 1, 1).")


@figure("a7-rlr-cone", size=(WIDE * 0.5, 2.8), alt=ALT)
def cone(c):
    for s in (1, -1):
        pts = rim(s)
        c.path([project(*p) for p in pts], color="accent", width=0.8)
        for p in pts[:96:6]:
            c.segment((0, 0), project(*p), color=tint("accent", 0.6), width=0.4)
    for v, s, (name, pos) in zip(D, SCALE, NAMES):
        ends = [project(*(q * t for t in v)) for q in (-s, s)]
        c.segment(ends[0], ends[1], color="ink", width=1.3)
        c.label(ends[1], name, pos=pos, size="footnotesize", gap=5)
    c.point((0, 0), color="ink")
