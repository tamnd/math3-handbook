"""G5, Chapter 2, fig:fgrp-winding. The pentagram as a polygon loop of degree 2 round the origin.

The vertices are v_k = (cos phi_k, sin phi_k) with phi_k = pi/2 + 4 pi k/5 for k = 0, ..., 4, joined in this order and
back to v_0. Each angle step, from v_k to v_{k+1} seen from the origin, is 4 pi/5, drawn as a grey arc of radius
0.16 + 0.07 k. The program computes the degree twice, as alg:fgrp-winding and alg:fgrp-crossing do in
examples/G5/winding: the sum of the angle steps, each taken in (-pi, pi], divided by 2 pi, and the number of upward
minus downward crossings of the ray along the positive x axis. Both give 2, with 2 upward and 0 downward crossings.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure

PHI = [math.pi / 2 + 4 * math.pi * k / 5 for k in range(5)]
V = [np.array([math.cos(t), math.sin(t)]) for t in PHI]


def step(p, q):
    return math.atan2(p[0] * q[1] - p[1] * q[0], p @ q)


steps = [step(V[k], V[(k + 1) % 5]) for k in range(5)]
assert all(abs(s - 4 * math.pi / 5) < 1e-12 for s in steps)
assert round(sum(steps) / (2 * math.pi)) == 2

CROSS, up, down = [], 0, 0
for k in range(5):
    p, q = V[k], V[(k + 1) % 5]
    if (p[1] < 0 <= q[1]) or (q[1] < 0 <= p[1]):
        x = p[0] + (q[0] - p[0]) * (0 - p[1]) / (q[1] - p[1])
        if x > 0:
            CROSS.append(np.array([x, 0.0]))
            up, down = up + (q[1] > p[1]), down + (q[1] < p[1])
assert (up, down) == (2, 0)

ALT = ("A five pointed star drawn as one closed polygon, with arrows that show its direction, round a point 0 in "
       "its centre. Five grey arcs of growing radius round 0 show the five angle steps. A dashed ray goes from 0 to "
       "the right and meets the star at two marked points, where the star goes upward.")


@figure("g5-fgrp-winding", size=(HALF, 2.4), alt=ALT)
def plot(c):
    for k in range(5):
        rk = 0.16 + 0.07 * k
        a0, a1 = math.degrees(PHI[k]), math.degrees(PHI[k]) + 144
        pts = [rk * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in np.linspace(a0, a1, 61)]
        c.path(pts, color="muted", width=0.5, arrow="->")
    c.segment((0, 0), (1.25, 0), color="muted", width=0.6, dash="dashed")
    c.path(V, color="accent", width=1.2, closed=True)
    for k in range(5):
        p, q = V[k], V[(k + 1) % 5]
        c.arrow(p + 0.3 * (q - p), p + 0.32 * (q - p), color="accent", width=1.0)
    for k, p in enumerate(V):
        c.point(p, f"v_{k}", pos="above" if k == 0 else "left" if p[0] < 0 else "right", r=1.5)
    for p in CROSS:
        c.point(p, r=1.8, hollow=True)
    c.point((0, 0), "0", pos="left", r=1.4)
