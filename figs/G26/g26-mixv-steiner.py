"""G26, Chapter 6, fig:mixv-steiner. The parallel body T + tB of a triangle, cut into T, three rectangles and three
sectors; the sectors put together make a disc of radius t.

The program checks that the sector angles add up to 2 pi, and it checks the Steiner polynomial
area(T + tB) = 1 + (3 + sqrt 5) t + pi t^2 by counting the points of a fine grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = [(0.0, 0.0), (2.0, 0.0), (0.0, 1.0)]
t = 0.35
N = len(T)


def normal(i):
    p, q = T[i], T[(i + 1) % N]
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    return (dy / L, -dx / L)


def angle(v):
    return math.atan2(v[1], v[0])


SECTORS = []
for i in range(N):
    a0 = angle(normal(i - 1))
    a1 = angle(normal(i))
    while a1 <= a0:
        a1 += 2 * math.pi
    SECTORS.append((i, a0, a1))
assert math.isclose(sum(a1 - a0 for _, a0, a1 in SECTORS), 2 * math.pi)


def sector(c, a0, a1, m=40):
    return [c] + [(c[0] + t * math.cos(a0 + (a1 - a0) * k / m), c[1] + t * math.sin(a0 + (a1 - a0) * k / m))
                  for k in range(m + 1)]


def rect(i):
    p, q = T[i], T[(i + 1) % N]
    n = normal(i)
    return [p, q, (q[0] + t * n[0], q[1] + t * n[1]), (p[0] + t * n[0], p[1] + t * n[1])]


# Steiner polynomial by a grid count of the points at distance at most t from T
h = 0.002
xs = np.arange(-t - h, 2 + t + h, h)
ys = np.arange(-t - h, 1 + t + h, h)
X, Y = np.meshgrid(xs, ys)


def seg_dist(px, py, p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    s = np.clip(((px - p[0]) * dx + (py - p[1]) * dy) / (dx * dx + dy * dy), 0.0, 1.0)
    return np.hypot(px - p[0] - s * dx, py - p[1] - s * dy)


inside = (X >= 0) & (Y >= 0) & (X / 2 + Y <= 1)
d = np.minimum.reduce([seg_dist(X, Y, T[i], T[(i + 1) % N]) for i in range(N)])
count = np.count_nonzero(inside | (d <= t)) * h * h
exact = 1 + (3 + math.sqrt(5)) * t + math.pi * t * t
assert abs(count - exact) < 0.005 * exact, (count, exact)

ALT = ("Two panels. Left: a right triangle with legs 2 and 1, surrounded by a band of width t: a rectangle on each "
       "edge and a circular sector at each corner. Right: the three sectors moved together, which fill a disc of "
       "radius t.")

KS = (0.35, 0.55, 0.75)


@figure("g26-mixv-steiner", size=(FULL, 2.0), panels=2, share=False, ratios=(1.7, 1.0), alt=ALT)
def steinerfig(a, b):
    a.view(-0.5, 2.6, -0.5, 1.45)
    for i in range(N):
        a.region(rect(i), color="muted", k=0.35, edge="muted")
    for (i, a0, a1), k in zip(SECTORS, KS):
        a.region(sector(T[i], a0, a1), color="accent", k=k, edge="accent")
    a.region(T, color="light", k=1.0, edge="ink")
    a.polygon(T, color="ink", width=1.0)
    a.label((0.5, 0.3), "T", pos="center")
    b.view(-0.6, 0.6, -0.5, 0.5)
    for (i, a0, a1), k in zip(SECTORS, KS):
        b.region(sector((0.0, 0.0), a0, a1), color="accent", k=k, edge="accent")
    b.circle((0.0, 0.0), t, color="ink", width=0.8)
    b.label((0.0, -t), "tB", pos="below", size="footnotesize")
