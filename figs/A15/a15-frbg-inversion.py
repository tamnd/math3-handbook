"""A15, Chapter 6, fig:frbg-inversion. The automorphism -x of Z/9 and the bijection -2x that belongs to it."""

import math

from mhb.figlib import FULL, figure

INV = {x: -x % 9 for x in range(9)}
MAP = {x: (INV[x] - x) % 9 for x in range(9)}
assert [x for x in INV if INV[x] == x] == [0] and sorted(MAP.values()) == list(range(9))
assert (MAP[1], MAP[7], MAP[4]) == (7, 4, 1) and (MAP[2], MAP[5], MAP[8]) == (5, 8, 2)
assert [x for x in MAP if MAP[x] == x] == [0, 3, 6]
ALT = ("Two circles with the numbers 0 to 8 clockwise, 0 on top. Left: four parallel lines with arrow heads at both ends join 1 and 8, 2 and 7, 3 and 6, 4 and 5. "
       "Only 0 has no line. Right: arrows form the triangle 1, 7, 4 and the triangle 2, 5, 8, and there are small loops at 0, 3 and 6.")


def shorten(p, q, a):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - a * u[0], q[1] - a * u[1])


@figure("a15-frbg-inversion", size=(FULL * 0.85, 2.3), alt=ALT)
def inversion(c):
    for k, dx in enumerate((0, 6)):
        pos = [(dx + 2 * math.sin(2 * math.pi * x / 9), 2 * math.cos(2 * math.pi * x / 9)) for x in range(9)]
        for x, p in enumerate(pos):
            u = ((p[0] - dx) / 2, p[1] / 2)
            if k == 0 and x < INV[x]:
                a, b = shorten(p, pos[INV[x]], 0.16)
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                c.path([m, a], color="accent", width=1.4, arrow="->")
                c.path([m, b], color="accent", width=1.4, arrow="->")
            if k == 1 and MAP[x] != x:
                a, b = shorten(p, pos[MAP[x]], 0.16)
                c.path([a, b], color="accent" if x % 3 == 1 else "ink", width=1.4, arrow="->", dash="solid" if x % 3 == 1 else "dashed")
            if k == 1 and MAP[x] == x:
                m, r = (p[0] - 0.33 * u[0], p[1] - 0.33 * u[1]), 0.33
                a0 = math.atan2(u[1], u[0])
                c.path([(m[0] + r * math.cos(a0 + t), m[1] + r * math.sin(a0 + t)) for t in (0.45 + j * (2 * math.pi - 0.9) / 40 for j in range(41))],
                       color="muted", width=1.2, arrow="->")
            c.point(p, r=3.2 if k == 0 and x == 0 else 2.4, color="ink")
            c.label((p[0] + 0.34 * u[0], p[1] + 0.34 * u[1]), str(x), pos="center", size="small")
        c.label((dx, -2.85), (r"x \mapsto -x", r"x \mapsto -2x")[k], pos="center", size="small")
