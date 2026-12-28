"""G14, Chapter 4, fig:sfin-skew. Two skew lines in space, and a function that is 0 on one line and 1 on the other."""

import numpy as np

from mhb.figlib import figure

P, Q = np.array([[0.0, 0.5, 1.0], [2.0, 0.5, 1.0]]), np.array([[1.0, 0.0, 0.0], [1.0, 1.0, 0.0]])
assert abs(np.linalg.det(np.array([P[1] - P[0], Q[1] - Q[0], Q[0] - P[0]]))) > 0.5      # the lines are skew
assert P[0, 2] != Q[0, 2]


def flat(p):
    x, y, z = p
    return (2.2 * x + 1.5 * y, 0.95 * y + 2.0 * z)


ALT = ("A box in space, drawn with thin lines. On its upper face a line L_1 goes from left to right, with the label "
       "f = 0. On its lower face a line L_2 goes from front to back, with the label f = 1. The lines do not meet.")


@figure("g14-sfin-skew", size=(4.6, 2.5), alt=ALT)
def skew(c):
    for z, k in ((0.0, 0.93), (1.0, 0.93)):
        c.region([flat(p) for p in ((0, 0, z), (2, 0, z), (2, 1, z), (0, 1, z))], color="muted", k=k, edge="muted",
                 width=0.6)
        if z == 0:
            c.segment(flat(Q[0] - [0, 0.15, 0]), flat(Q[1] + [0, 0.15, 0]), color="series2", width=1.8)
    for x, y in ((0, 0), (2, 0), (2, 1)):
        c.segment(flat((x, y, 0)), flat((x, y, 1)), color="muted", width=0.6)
    c.segment(flat(P[0] - [0.15, 0, 0]), flat(P[1] + [0.15, 0, 0]), color="series1", width=1.8)
    a, b = flat(P[1] + [0.2, 0, 0]), flat(Q[0] - [0, 0.2, 0])
    c.label((6.0, a[1]), r"L_1, \ f = 0", pos="right", color="series1", size="small")
    c.label((b[0] + 0.05, b[1] - 0.05), r"L_2, \ f = 1", pos="below", color="series2", size="small")
