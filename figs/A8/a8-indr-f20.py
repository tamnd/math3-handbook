"""A8, Chapter 5, fig:indr-f20. Two elements of F_20 acting on the five points of Z/5.

The program builds the maps x -> x + 1 and x -> 2x of Z/5 and checks that the first has no fixed point and moves the
points in one 5-cycle, and that the second fixes 0 and moves the other points in the cycle 1 -> 2 -> 4 -> 3 -> 1. The
arrows of each panel are drawn from these maps, from i to its image.
"""

import math

from mhb.figlib import FULL, figure

N = 5


def shift(x):
    return (x + 1) % N


def double(x):
    return (2 * x) % N


def cycle(f, start):
    out, x = [start], f(start)
    while x != start:
        out.append(x)
        x = f(x)
    return out


assert [x for x in range(N) if shift(x) == x] == [] and cycle(shift, 0) == [0, 1, 2, 3, 4]
assert [x for x in range(N) if double(x) == x] == [0] and cycle(double, 1) == [1, 2, 4, 3]

ALT = ("Two pentagons with vertices 0 to 4. Left: arrows along the sides from each point i to i + 1, with no fixed "
       "point; below, x maps to x + 1. Right: the point 0 at the top in the accent color is fixed, and arrows go "
       "from 1 to 2, 2 to 4, 4 to 3 and 3 to 1; below, x maps to 2x.")
R = 0.9


def pos(i, dx):
    a = math.radians(90 - 72 * i)
    return (dx + R * math.cos(a), R * math.sin(a))


def short(p, q, e=0.13):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + e * u[0], p[1] + e * u[1]), (q[0] - e * u[0], q[1] - e * u[1])


@figure("a8-indr-f20", size=(FULL, 2.6), alt=ALT)
def f20(c):
    for k, (f, name) in enumerate(((shift, r"x \mapsto x + 1"), (double, r"x \mapsto 2x"))):
        dx = 3.0 * k
        c.polygon([pos(i, dx) for i in range(N)], color="light", width=0.5)
        for i in range(N):
            if f(i) != i:
                p, q = short(pos(i, dx), pos(f(i), dx))
                c.arrow(p, q, width=0.7)
        for i in range(N):
            hot = f(i) == i
            x, y = pos(i, dx)
            c.point((x, y), r=2.2 if hot else 1.6, color="accent" if hot else "ink")
            c.label((x, y), str(i), pos=90 - 72 * i, size="scriptsize", color="accent" if hot else "ink")
        c.label((dx, -1.3), name, pos="center", size="scriptsize")
