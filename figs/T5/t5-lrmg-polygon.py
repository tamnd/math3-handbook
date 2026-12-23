"""T5, Chapter 7, fig:lrmg-polygon. The ramification polygon of x^3 - 3 over Q_3.

The program computes the points from v_L(c_j) = min over i >= j of 3*v_3(a_i) + 3*v_3(binom(i, j)) + i - 3.
"""

import math

from mhb.figlib import FULL, figure

A = [-3, 0, 0, 1]


def v3(n):
    k = 0
    while n % 3 == 0:
        n, k = n // 3, k + 1
    return k


POINTS = [(j, min(3 * v3(A[i] * math.comb(i, j)) + i - 3 for i in range(j, 4) if A[i])) for j in (1, 2, 3)]
assert POINTS == [(1, 3), (2, 3), (3, 0)]

ALT = ("Coordinate axes with the points (1, 3), (2, 3) and (3, 0). One side joins (1, 3) and (3, 0) and has the slope "
       "-3/2. The point (2, 3) lies above the side.")


@figure("t5-lrmg-polygon", size=(0.8 * FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.75, 4.6, -0.75, 4.1)
    c.arrow((-0.2, 0), (4.0, 0), color="ink", width=0.7)
    c.arrow((0, -0.2), (0, 3.8), color="ink", width=0.7)
    c.label((4.12, 0), "j", pos="right", size="small", gap=0)
    c.label((0.12, 3.8), "v_L(c_j)", pos="right", size="small", gap=0)
    for n in (1, 2, 3):
        c.tick((n, 0))
        c.label((n, -0.42), str(n), pos="center", size="scriptsize", color="muted", gap=0)
        c.tick((0, n), direction=(1, 0))
        c.label((-0.15, n), str(n), pos="left", size="scriptsize", color="muted", gap=0)
    c.segment(POINTS[0], POINTS[2], color="accent", width=1.4)
    for p in POINTS:
        c.point(p, color="ink" if p[0] == 2 else "accent")
    c.label((2.15, 1.65), r"\text{slope } {-\frac32}", pos="right", size="footnotesize", gap=0)
