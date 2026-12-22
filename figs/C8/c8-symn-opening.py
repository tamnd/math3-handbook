"""C8, Chapter 5, fig:symn-opening. Two fields with a symmetry and the constant that belongs to each.

(a) U = x^2/2 in the (x, z) plane, m = 1, start (1, 0) with the velocity (0.6, 0.45). The program asserts that z' is
constant. The level lines belong to U = 0.125 j. (b) U = r, start (1.2, 0) with the velocity (0.25, 0.75). The program
asserts that the angular momentum is constant. The level circles have equal steps of U.
"""

import math

import numpy as np
from symnkit import circle, points, rk4

from mhb.figlib import figure, style


def wall(z):
    return np.array([z[2], z[3], -z[0], 0.0])


def center(z):
    r = math.hypot(z[0], z[1])
    return np.array([z[2], z[3], -z[0] / r, -z[1] / r])


SA = rk4(wall, (1.0, 0.0, 0.6, 0.45), 6.6, 600)
assert np.max(np.abs(SA[:, 3] - 0.45)) < 1e-14
SB = rk4(center, (1.2, 0.0, 0.25, 0.75), 9.0, 1800)
MB = SB[:, 0] * SB[:, 3] - SB[:, 1] * SB[:, 2]
assert np.max(np.abs(MB - 0.9)) < 1e-9

ALT = ("Two panels. In the first, gray vertical lines are closer together far from the middle, and a wave runs upward "
       "between them. In the second, gray circles have one center, and a curve goes around this center in loops that "
       "turn slowly. A dot marks the start of each curve.")


@figure("c8-symn-opening", size=(5.2, 2.7), panels=2, share=False, alt=ALT)
def opening(a, b):
    a.view(-1.75, 1.75, -0.25, 3.35)
    a.segment((0, -0.1), (0, 3.1), color="muted", width=style.CTRL)
    for j in range(1, 9):
        x = math.sqrt(2 * 0.125 * j)
        if x < 1.5:
            for s in (-1, 1):
                a.segment((s * x, -0.1), (s * x, 3.1), color="muted", width=style.CTRL)
    a.path(points(SA[:, :2]), color="accent", width=style.CURVE, arrow="->")
    a.point((1, 0), color="ink", r=2.0)
    a.arrow((-1.62, 0.0), (-1.62, 0.6), color="ink", width=style.VECTOR)
    a.label((-1.62, 0.6), "z", pos="above", gap=2)
    b.view(-1.75, 1.75, -1.8, 1.8)
    for r in (0.3, 0.6, 0.9, 1.2, 1.5):
        b.path(circle(r), color="muted", width=style.CTRL, closed=True)
    b.path(points(SB[:, :2]), color="accent", width=style.CURVE, arrow="->")
    b.point((0, 0), color="ink", r=1.4)
    b.point((1.2, 0), color="ink", r=2.0)
    a.label((0, -0.2), r"\text{(a)}", pos="below", size="footnotesize")
    b.label((0, -1.7), r"\text{(b)}", pos="below", size="footnotesize")
