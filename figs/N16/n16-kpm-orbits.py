"""N16, Chapter 7, fig:kpm-orbits. Orbits of integer vectors under the transpose of the cat matrix.

The matrix B = ((2, 1), (1, 1)) is symmetric. The form q(x, y) = x^2 - xy - y^2 does not change under B, so an orbit
lies on a branch of a hyperbola, which is the curve t -> B^t k. The program asserts this, that the five orbits are
different, and that each ring is a point of least length of its orbit.
"""

import math

from mhb.figlib import FULL, figure

R = 8
START = [(1, 0), (0, 1), (-1, 0), (2, 0), (-1, -2)]


def step(p):
    return 2 * p[0] + p[1], p[0] + p[1]


def back(p):
    return p[0] - p[1], 2 * p[1] - p[0]


def orbit(p, n=8):
    a, b = [p], [p]
    for _ in range(n):
        a.append(step(a[-1]))
        b.append(back(b[-1]))
    return b[:0:-1] + a


def q(p):
    return p[0] ** 2 - p[0] * p[1] - p[1] ** 2


G = (1 + math.sqrt(5)) / 2
U = (G / math.hypot(G, 1), 1 / math.hypot(G, 1))
V = (-U[1], U[0])


def flow(p, t):
    a = (p[0] * U[0] + p[1] * U[1]) * G ** (2 * t)
    b = (p[0] * V[0] + p[1] * V[1]) * G ** (-2 * t)
    return a * U[0] + b * V[0], a * U[1] + b * V[1]


ORBITS = [orbit(p) for p in START]
for i, o in enumerate(ORBITS):
    assert len({q(p) for p in o}) == 1 and len(set(o)) == len(o)
    assert all(math.dist(flow(p, 1), step(p)) < 1e-6 * (1 + math.hypot(*p)) for p in o)
    assert min(math.hypot(*p) for p in o) == math.hypot(*START[i])
    assert all(START[i] not in ORBITS[j] for j in range(len(START)) if j != i)

ALT = ("The integer grid with the coordinates from -8 to 8. Five curves like branches of hyperbolas pass through "
       "points of the grid. On each curve one point near the origin has a ring.")


def inside(p):
    return abs(p[0]) <= R + 0.4 and abs(p[1]) <= R + 0.4


@figure("n16-kpm-orbits", size=(FULL * 0.8, 3.3), alt=ALT)
def orbits(c):
    c.arrow((-R - 0.7, 0), (R + 0.9, 0), color="ink", width=0.6)
    c.arrow((0, -R - 0.7), (0, R + 0.9), color="ink", width=0.6)
    c.label((R + 0.9, 0), "k_1", pos="right", size="footnotesize")
    c.label((0, R + 0.9), "k_2", pos="above", size="footnotesize")
    on = {p for o in ORBITS for p in o}
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            if (x, y) not in on and (x, y) != (0, 0):
                c.point((x, y), color="muted", r=0.7)
    for s, o in zip(START, ORBITS):
        run = [flow(s, i / 40) for i in range(-160, 161)]
        c.polyline([p for p in run if inside(p)], color="accent", width=0.8)
        for p in o:
            if inside(p):
                c.point(p, color="accent", r=2.0)
        c.point(s, color="ink", hollow=True, r=4.0)
