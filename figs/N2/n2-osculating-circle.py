"""N2, Chapter 3, fig:cur-osculating-circle.

The parabola y = x^2 with its osculating circles at the vertex (radius 1/2, centre (0, 1/2)) and at the point
(1/2, 1/4) (radius sqrt 2, centre (-1/2, 5/4)).

The method: for each point the program computes kappa = |f''|/(1 + f'^2)^(3/2) and the centre p + N/kappa, with N
the unit normal toward the side to which the curve bends. It checks these against the values of the text, and checks
that the distance from the parabola to the circle at the point x0 + h is of order h^3: much smaller than for the
circle of radius 1.5 times as large.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x):
    return x * x


def osc(x0):
    d1, d2 = 2 * x0, 2.0
    kap = abs(d2) / (1 + d1 * d1) ** 1.5
    n = np.array([-d1, 1.0]) / math.hypot(1, d1) * math.copysign(1, d2)
    p = np.array([x0, f(x0)])
    return p, p + n / kap, 1 / kap


P0, C0, R0 = osc(0.0)
P1, C1, R1 = osc(0.5)
assert np.allclose(C0, (0, 0.5)) and abs(R0 - 0.5) < 1e-12
assert np.allclose(C1, (-0.5, 1.25)) and abs(R1 - math.sqrt(2)) < 1e-12


def gap(x0, c, r, h):
    return abs(np.linalg.norm(np.array([x0 + h, f(x0 + h)]) - c) - r)


p, n = P1, (C1 - P1) / R1
assert gap(0.5, C1, R1, 1e-2) < 1e-5 < gap(0.5, P1 + 1.5 * R1 * n, 1.5 * R1, 1e-2)
ALT = ("An upward parabola y = x squared. A small circle of radius one half sits inside it at the vertex, touching it "
       "at the origin. A larger circle of radius about 1.41 touches the parabola at the point (1/2, 1/4), with its "
       "centre up and to the left at (-1/2, 5/4). Dashed radii join each point of contact to the centre of its "
       "circle.")


@figure("n2-osculating-circle", size=(3.2, 2.9), alt=ALT)
def osculating(c):
    c.view(-2.05, 1.75, -0.35, 2.85)
    c.axes(-1.9, 1.6, -0.2, 2.6, xticks=(-1, 1), yticks=(1, 2), xticklabels=("", "1"), yticklabels=("", "2"),
           zero="")
    for p, t, pos in (((-1, 0), "-1", "above"), ((0, 1), "1", "above left")):
        c.label(p, t, pos=pos, size="footnotesize", gap=2.6)
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=6)
    c.circle(C0, R0, color="ink", width=0.9)
    c.circle(C1, R1, color="ink", width=0.9)
    c.function(f, -1.6, 1.6, color="accent", width=1.2)
    for p, ctr in ((P0, C0), (P1, C1)):
        c.segment(p, ctr, color="muted", width=0.6, dash="dashed")
        c.point(ctr, r=1.2, color="ink")
        c.point(p, r=1.5)
    c.label(P1, r"(\tfrac12, \tfrac14)", pos="right", size="small")
    c.label(C1, r"(-\tfrac12, \tfrac54)", pos="above", size="small", color="ink")
