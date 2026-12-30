"""G26, Chapter 6, fig:mixv-cube. The parallel body of a square and of a cube in its parts.

Panel (a): the unit square Q and Q + tB with t = 0.35, cut into Q, four rectangles of area t and four quarter discs
of area pi t^2 / 4. The program checks that the parts add up to 1 + 4t + pi t^2. Panel (b): the unit cube and the
parts of Q + tB near the corner v = (1, 0, 1): three slabs on the faces through v, three quarter cylinders along the
edges through v and the eighth of a ball at v. The program checks the formula 1 + 6t + 3 pi t^2 + (4 pi / 3) t^3 by
the count of the parts: 6 slabs, 12 quarter cylinders, 8 eighths of a ball.
"""

import math

from mhb.figlib import FULL, figure

T = 0.35
# (a) the parts of the square
assert math.isclose(1 + 4 * T + 4 * (math.pi * T * T / 4), 1 + 4 * T + math.pi * T * T)
# (b) the parts of the cube
parts = 1 + 6 * T + 12 * (math.pi * T * T / 4) + 8 * (4 * math.pi * T ** 3 / 3 / 8)
assert math.isclose(parts, 1 + 6 * T + 3 * math.pi * T * T + 4 * math.pi / 3 * T ** 3)


def box(x0, x1, y0, y1, z0, z1):
    return [
        [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
        [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
        [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
    ]


def cylinder(axis, n=8):
    """Curved patches of the quarter cylinder of radius T along an edge through v = (1, 0, 1)."""
    out = []
    for k in range(n):
        a0, a1 = (math.pi / 2) * k / n, (math.pi / 2) * (k + 1) / n
        if axis == "x":    # edge y = 0, z = 1; directions -y and +z
            f = lambda s, a: (s, -T * math.cos(a), 1 + T * math.sin(a))
        elif axis == "y":  # edge x = 1, z = 1; directions +x and +z
            f = lambda s, a: (1 + T * math.cos(a), s, 1 + T * math.sin(a))
        else:              # edge x = 1, y = 0; directions +x and -y
            f = lambda s, a: (1 + T * math.cos(a), -T * math.sin(a), s)
        out.append([f(0, a0), f(1, a0), f(1, a1), f(0, a1)])
    return out


def ball(n=6):
    """Patches of the eighth of the sphere of radius T at v in the octant +x, -y, +z."""
    out = []
    for i in range(n):
        for j in range(n):
            p0, p1 = (math.pi / 2) * i / n, (math.pi / 2) * (i + 1) / n
            q0, q1 = (math.pi / 2) * j / n, (math.pi / 2) * (j + 1) / n
            g = lambda p, q: (1 + T * math.cos(p) * math.cos(q), -T * math.sin(p) * math.cos(q), 1 + T * math.sin(q))
            out.append([g(p0, q0), g(p1, q0), g(p1, q1), g(p0, q1)])
    return out


ALT = ("Two panels. Left: a unit square with a band of width t around it; the band consists of four rectangles along "
       "the sides and four quarter discs at the corners. Right: a unit cube with, near one corner, three thin slabs on "
       "the faces through the corner, three quarter cylinders along the edges through the corner, and one eighth of a "
       "ball at the corner.")


@figure("g26-mixv-cube", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 1.2), view=(-58.0, 22.0), alt=ALT)
def cubefig(a, b):
    a.view(-0.55, 1.55, -0.55, 1.55)
    for (x0, x1, y0, y1) in [(0, 1, -T, 0), (0, 1, 1, 1 + T), (-T, 0, 0, 1), (1, 1 + T, 0, 1)]:
        a.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.45, edge="accent")
    for (cx, cy, a0) in [(0, 0, 180), (1, 0, 270), (1, 1, 0), (0, 1, 90)]:
        arc = [(cx + T * math.cos(math.radians(a0 + d)), cy + T * math.sin(math.radians(a0 + d))) for d in range(0, 91, 5)]
        a.region([(cx, cy)] + arc, color="muted", k=0.5, edge="muted")
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="light", k=1.0, edge="ink")
    a.label((0.5, 0.5), "Q", pos="center")
    a.brace((1.0, 1.0 + T), (1.0, 1.0), label="t", amplitude=3.0)
    for f in box(0, 1, 0, 1, 0, 1):
        b.polygon3(f, fill="light", k=0.6, opacity=0.5, edge="ink", width=0.6)
    for f in box(0, 1, 0, 1, 1, 1 + T) + box(0, 1, -T, 0, 0, 1) + box(1, 1 + T, 0, 1, 0, 1):
        b.polygon3(f, fill="accent", k=0.35, opacity=0.45, edge="accent", width=0.3)
    for axis in ("x", "y", "z"):
        for f in cylinder(axis):
            b.polygon3(f, fill="muted", k=0.3, opacity=0.85, edge="muted", width=0.15)
    for f in ball():
        b.polygon3(f, fill="ink", k=0.35, opacity=0.85, edge=None)
    b.label((1.0, 0.0, -0.3), "Q", pos="center")  # below the front edge, clear of all lines
