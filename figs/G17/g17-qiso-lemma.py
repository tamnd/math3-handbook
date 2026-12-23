"""G17, Chapter 2, fig:qiso-lemma.

The proof of the Svarc-Milnor lemma for G = Z^2 on the plane with x_0 = (0, 0) and g = (6, 3). The segment has the
length sqrt(45) = 6.7082, so n = 7. The point p_i has the distance i from x_0 for i < 7, and p_7 = g x_0. The orbit
points g_i x_0 are chosen within D = sqrt(2)/2 of p_i.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

G = np.array([6.0, 3.0])
LENGTH = float(np.linalg.norm(G))
N = math.ceil(LENGTH)
D = math.sqrt(2) / 2
P = [G * min(i / LENGTH, 1.0) for i in range(N + 1)]
ORBIT = [(0, 0), (1, 0), (2, 1), (3, 1), (4, 2), (5, 2), (5, 3), (6, 3)]
assert N == 7 and len(ORBIT) == N + 1
assert all(np.linalg.norm(p - np.array(q)) <= D for p, q in zip(P, ORBIT))
STEPS = [np.subtract(ORBIT[i + 1], ORBIT[i]) for i in range(N)]
assert all(0 < np.linalg.norm(s) <= 2 * D + 1 for s in STEPS)
ALT = ("A square grid of points and a slanted segment from the point x0 at the lower left to g x0 at the upper right. "
       "Seven steps divide the segment. A dashed line joins each division point to a grid point near it, and arrows "
       "s1 to s7 go from one of these grid points to the next.")


@figure("g17-qiso-lemma", size=(FULL, 3.0), alt=ALT)
def lemma(a):
    a.view(-0.75, 6.95, -0.6, 3.65)
    a.scatter([(x, y) for x in range(0, 7) for y in range(0, 4)], color="muted", r=1.3)
    a.path([(0, 0), tuple(G)], color="ink", width=0.8)
    for i in range(N):
        p, q = np.array(ORBIT[i], float), np.array(ORBIT[i + 1], float)
        u = (q - p) / np.linalg.norm(q - p)
        a.arrow(p + 0.06 * u, q - 0.06 * u, color="accent", width=1.3)
        off = {0: (0.5, -0.17), 1: (0.66, 0.36), 2: (0.5, -0.17), 3: (0.66, 0.36), 4: (0.5, -0.17), 5: (-0.18, 0.72),
               6: (0.5, 0.17)}[i]
        a.label(p + np.array(off), f"s_{i + 1}", pos="center", gap=0, color="accent")
    for i in range(1, N):
        a.path([P[i], ORBIT[i]], color="muted", width=0.7, dash="dashed")
        a.point(P[i], r=1.7, hollow=True)
        a.label(P[i], f"p_{i}", pos=117 if i < 6 else -63, size="footnotesize")
    for q in ORBIT:
        a.point(q, color="accent", r=2.2)
    a.label((0, 0), "x_0", pos="left")
    a.label((6, 3), "g x_0", pos="right")
