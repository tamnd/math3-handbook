"""G2, Chapter 5, fig:afg-menelaus. A transversal of a triangle.

A line meets the side lines BC, CA, AB of the triangle ABC at P, Q, R. P lies outside the segment BC, and Q and R lie
on the sides. The program checks that the product of the signed ratios BP/PC, CQ/QA, AR/RB is -1.
"""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import intersect_lines

A, B, C = np.array([0.0, 0.0]), np.array([3.0, 0.0]), np.array([1.2, 2.4])
U, V = np.array([0.48, 0.96]), np.array([2.2, 0.0])
D = V - U
P = intersect_lines(U, D, B, C - B)
Q = intersect_lines(U, D, C, A - C)
R = intersect_lines(U, D, A, B - A)


def ratio(u, p, v):
    d = v - p
    return float((p - u) @ d / (d @ d))


r1, r2, r3 = ratio(B, P, C), ratio(C, Q, A), ratio(A, R, B)
assert r1 < 0 < r2 and r3 > 0
assert np.isclose(r1 * r2 * r3, -1.0)

ALT = ("A triangle ABC and a line that crosses the side CA at Q and the side AB at R, and meets the line BC beyond B "
       "at P.")


@figure("g2-afg-menelaus", size=(3.4, 2.2), alt=ALT)
def menelaus(c):
    c.polygon([A, B, C], width=1.0)
    c.segment(B, P, color="muted", width=0.5, dash="dashed")
    c.segment(Q - 0.25 * (P - Q), P + 0.15 * (P - Q), color="accent", width=1.0)
    for p, n, pos in ((A, "A", "below left"), (B, "B", "below"), (C, "C", "above"),
                      (P, "P", "below left"), (Q, "Q", 200), (R, "R", "below")):
        c.point(p, n, pos=pos, halo=n == "Q")
