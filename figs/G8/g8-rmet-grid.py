"""G8, Chapter 1, fig:rmet-grid.

Shortest grid paths from (-1, 1) to (1, 1) in the half-plane with the metric (dx^2 + dy^2)/y^2, on the grid with the
mesh width 1/8 in the box [-1.25, 1.25] x [0.75, 1.75], and the geodesic, the arc of the circle of
radius sqrt 2 about 0. Left: only the 8 steps to the neighbours. Right: the 80 coprime steps (a, b) with |a|, |b| <= 5.

The method is that of alg:rmet-length-grid: the weight of an edge is its length by the midpoint rule, and Dijkstra's
algorithm finds the shortest path. The lengths are 1.8090 on the left and 1.7672 on the right, against arcosh 3 =
1.7627, and the program checks these numbers.
"""

import heapq
import math

import numpy as np

from mhb.figlib import FULL, figure

H, X0, Y0, NX, NY = 0.125, -1.25, 0.75, 20, 8


def at(i, j):
    return X0 + i * H, Y0 + j * H


def shortest(m):
    steps = [(a, b) for a in range(-m, m + 1) for b in range(-m, m + 1) if math.gcd(a, b) == 1]
    start, goal = (2, 2), (18, 2)
    dist, prev, q = {start: 0.0}, {}, [(0.0, start)]
    while q:
        d, p = heapq.heappop(q)
        if p == goal:
            break
        if d > dist[p]:
            continue
        for a, b in steps:
            r = (p[0] + a, p[1] + b)
            if not (0 <= r[0] <= NX and 0 <= r[1] <= NY):
                continue
            (x, y), (u, v) = at(*p), at(*r)
            e = d + math.hypot(u - x, v - y) / ((y + v) / 2)
            if e < dist.get(r, math.inf) - 1e-12:
                dist[r], prev[r] = e, p
                heapq.heappush(q, (e, r))
    path, p = [goal], goal
    while p != start:
        p = prev[p]
        path.append(p)
    return dist[goal], [at(*p) for p in path[::-1]], len(steps)


D1, P1, N1 = shortest(1)
D5, P5, N5 = shortest(5)
print("grid lengths", round(D1, 4), round(D5, 4), P1, P5)
assert (N1, N5) == (8, 80)
assert abs(math.acosh(3) - 1.7627) < 5e-5
assert abs(D1 - 1.8090) < 5e-5 and abs(D5 - 1.7672) < 5e-5
ARC = [(math.sqrt(2) * math.cos(t), math.sqrt(2) * math.sin(t)) for t in np.linspace(math.pi / 4, 3 * math.pi / 4, 81)]
ALT = ("Two panels with the same square grid of points. A thin arc of a circle joins two points of one height. On the "
       "left, a path with horizontal and diagonal steps rises, runs level and comes down, off the arc. On the right, "
       "a path with longer steps of many slopes stays close to the arc.")


@figure("g8-rmet-grid", size=(FULL, 1.75), panels=2, share=True, alt=ALT)
def grid_fig(a, b):
    for c, path in ((a, P1), (b, P5)):
        for i in range(NX + 1):
            for j in range(NY + 1):
                c.point(at(i, j), r=0.45, color="muted")
        c.path(ARC, color="series2", width=0.9, dash="dashed")
        c.path(path, color="series1", width=1.2)
        for p in path:
            c.point(p, r=1.3, color="series1")
        c.label((-1, 1), "p", pos="below", size="footnotesize")
        c.label((1, 1), "q", pos="below", size="footnotesize")
