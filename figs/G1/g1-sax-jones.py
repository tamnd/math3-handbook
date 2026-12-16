"""G1, Chapter 6, fig:sax-jones. The counting in Jones's lemma (thm:sax-jones), drawn in the Moore plane.

A few points x_i of the axis stand for the closed discrete set D. The set A holds the points with IN_A true. At each
point the program draws the open disc of radius r_i that touches the axis there; the discs at points of A make up
U_A and the others V_A. It checks that two of these discs do not meet (the distance of their centres (x_i, r_i) is at
least the sum of the radii), so U_A and V_A are disjoint, and that the rational point Q lies in a disc of U_A.
"""

import math

from mhb.figlib import FULL, figure

XS = [-2.5, -1.7, -0.95, -0.15, 0.7, 1.5, 2.35]
RS = [0.38, 0.36, 0.33, 0.4, 0.37, 0.34, 0.39]
IN_A = [True, False, True, True, False, True, False]
for i in range(len(XS)):
    for j in range(i + 1, len(XS)):
        assert math.hypot(XS[i] - XS[j], RS[i] - RS[j]) >= RS[i] + RS[j]
Q = (-0.2, 0.45)
K = 3
assert IN_A[K] and math.hypot(Q[0] - XS[K], Q[1] - RS[K]) < RS[K]

ALT = ("The axis of the Moore plane with seven marked points. Four of them, in the accent colour, form the set A, and "
       "the other three are grey. Over each point a small disc touches the axis; the discs over A are tinted in the "
       "accent colour and make up U_A, and the discs over the other points are grey and make up V_A. No two discs "
       "meet. A point q with rational coordinates lies inside one of the discs over A.")


@figure("g1-sax-jones", size=(FULL * 0.9, 1.35), alt=ALT)
def jones(c):
    c.view(-3.0, 3.0, -0.3, 1.0)
    c.segment((-3.0, 0), (3.0, 0), color="ink", width=1.1)
    for x, r, a in zip(XS, RS, IN_A):
        color = "accent" if a else "muted"
        c.circle((x, r), r, color=color, width=0.7, dash="dashed", fill=None)
        c.region([(x + r * math.cos(t / 40 * 2 * math.pi), r + r * math.sin(t / 40 * 2 * math.pi)) for t in range(40)],
                 color=color, k=0.7 if a else 0.8)
        c.point((x, 0), r=1.5, color=color)
    c.point(Q, "q", pos="right", r=1.3, size="scriptsize")
    c.label((XS[0], 2 * RS[0]), "U_A", pos="above", size="scriptsize", color="accent", gap=1.5)
    c.label((XS[1], 2 * RS[1]), "V_A", pos="above", size="scriptsize", color="muted", gap=1.5)
    c.text((2.8, 0), "axis", pos="above", size="scriptsize")
