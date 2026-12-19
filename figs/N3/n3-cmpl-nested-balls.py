"""N3, Chapter 3, fig:cmpl-nested-balls.

Closed balls B_1, B_2, B_3, ... of the plane, each inside the one before, with radii r_n = 2^(1 - n) that shrink to
0. Their intersection is the one point x.

The method: centres c_(n+1) = c_n + (r_n - r_(n+1)) u_n with unit vectors u_n, so that |c_(n+1) - c_n| + r_(n+1)
<= r_n and each ball lies inside the previous one. The program checks this and computes the common point as the limit
of the centres.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = [2.0 ** (1 - n) * 1.6 for n in range(1, 14)]
ANG = [0.3 + 2.1 * n for n in range(13)]
CEN = [np.array([0.0, 0.0])]
for n in range(12):
    u = np.array([math.cos(ANG[n]), math.sin(ANG[n])])
    CEN.append(CEN[-1] + 0.85 * (R[n] - R[n + 1]) * u)
for n in range(12):
    assert np.linalg.norm(CEN[n + 1] - CEN[n]) + R[n + 1] <= R[n] + 1e-12
X = CEN[-1]
for n in range(13):
    assert np.linalg.norm(X - CEN[n]) <= R[n]
ALT = ("A large circle B_1 contains a smaller circle B_2, which contains a smaller circle B_3, and so on. Each "
       "radius is half the one before. The circles close in on one point x, drawn as a dot.")


@figure("n3-cmpl-nested-balls", size=(FULL, 2.3), alt=ALT)
def nested(c):
    c.view(-1.9, 1.9, -1.7, 1.7)
    for n in range(7):
        ring = [tuple(CEN[n] + R[n] * np.array([math.cos(t), math.sin(t)])) for t in np.linspace(0, 2 * math.pi, 145)]
        c.region(ring, k=0.92 - 0.06 * n)
        c.path(ring, color="accent", width=0.8, closed=True)
    for n, a, s in ((0, 2.5, 0.8), (1, -2.4, 0.8), (2, 2.6, 0.72)):
        p = CEN[n] + s * R[n] * np.array([math.cos(a), math.sin(a)])
        c.label(tuple(p), f"B_{n + 1}", pos="center", size="footnotesize")
    c.point(tuple(X), color="ink", r=1.4)
    # The gap puts the label in the ring between B_4 and B_3.
    c.label(tuple(X), "x", pos="right", gap=9)
