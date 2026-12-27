"""A15, Chapter 4, fig:tnsf-metacyclic. The group of order 21 on the points of Z/7, with the maps x + 1 and 2x."""

import math

from mhb.figlib import figure

A = {x: (x + 1) % 7 for x in range(7)}
B = {x: 2 * x % 7 for x in range(7)}
INV = {y: x for x, y in B.items()}
assert all(B[A[INV[x]]] == A[A[x]] for x in range(7)) and [x for x in B if B[x] == x] == [0]
assert [B[1], B[2], B[4]] == [2, 4, 1] and [B[3], B[6], B[5]] == [6, 5, 3]
ALT = ("Seven points on a circle with the numbers 0 to 6 clockwise, 0 on top. Gray arrows go from each number to the next one. "
       "Thick arrows go from 1 to 2, from 2 to 4 and from 4 to 1, and from 3 to 6, from 6 to 5 and from 5 to 3. No thick arrow touches 0.")


def shorten(p, q, a):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - a * u[0], q[1] - a * u[1])


def bowed(p, q, h):
    """A curve from p to q with the height h on the left side."""
    d = math.dist(p, q)
    n = ((p[1] - q[1]) / d, (q[0] - p[0]) / d)
    ts = [k / 24 for k in range(25)]
    return [(p[0] + t * (q[0] - p[0]) + 4 * h * t * (1 - t) * n[0],
             p[1] + t * (q[1] - p[1]) + 4 * h * t * (1 - t) * n[1]) for t in ts]


@figure("a15-tnsf-metacyclic", size=(3.2, 2.9), alt=ALT)
def metacyclic(c):
    pos = [(2 * math.sin(2 * math.pi * x / 7), 2 * math.cos(2 * math.pi * x / 7)) for x in range(7)]
    for x in range(7):
        p, q = shorten(pos[x], pos[A[x]], 0.16)
        c.path(bowed(p, q, 0.17), color="muted", width=1.0, arrow="->")
        if B[x] != x:
            p, q = shorten(pos[x], pos[B[x]], 0.16)
            c.path(bowed(p, q, {1: -0.12, -1: 0.12}[B[x] - x]) if B[x] - x in (1, -1) else [p, q], color="accent", width=1.6, arrow="->")
    for x, p in enumerate(pos):
        c.point(p, r=2.6)
        c.label((1.17 * p[0], 1.17 * p[1]), str(x), pos="center", size="small")
