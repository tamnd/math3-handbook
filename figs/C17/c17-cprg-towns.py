"""C17, Chapter 8, fig:cprg-towns. Three towns, the best depot and the unit vectors of the dual certificate.

The towns are A = (0, 0), B = (4, 0), C = (0, 3). With s = sqrt(25 + 12 sqrt 3) the depot is
x* = ((162 - 16 sqrt 3)/193, (384 - 138 sqrt 3)/193), and v_i = (a_i - x*)/|a_i - x*| are the unit vectors of the
dual certificate. The program checks that the v_i have length 1, sum 0, and that both values equal s. The arrows
are drawn at 0.6 of their length, since |A - x*| is only about 1.02.
"""

import numpy as np

from mhb.figlib import figure

R3 = np.sqrt(3.0)
S = np.sqrt(25 + 12 * R3)
TOWNS = [np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([0.0, 3.0])]
X = np.array([(162 - 16 * R3) / 193, (384 - 138 * R3) / 193])
V = [np.array([-2 - 1.5 * R3, -1.5 - 2 * R3]) / S, np.array([4 + 1.5 * R3, -1.5]) / S,
     np.array([-2.0, 3 + 2 * R3]) / S]

for a, v in zip(TOWNS, V):
    d = a - X
    assert abs(np.linalg.norm(v) - 1) < 1e-12
    assert np.linalg.norm(d / np.linalg.norm(d) - v) < 1e-12
assert np.linalg.norm(sum(V)) < 1e-12
assert abs(sum(np.linalg.norm(a - X) for a in TOWNS) - S) < 1e-12
assert abs(sum(float(v @ a) for a, v in zip(TOWNS, V)) - S) < 1e-12
for i in range(3):
    for j in range(i + 1, 3):
        assert abs(float(V[i] @ V[j]) + 0.5) < 1e-12      # 120 degrees

L = 0.6

ALT = ("A right triangle with corners A at the origin, B at (4, 0) and C at (0, 3). Thin roads join an inner "
       "point x star, near (0.7, 0.75), to the three corners. From x star three arrows point along the roads "
       "toward the towns, labelled v_1, v_2 and v_3, with the angle 120 degrees marked between v_2 and v_3.")


@figure("c17-cprg-towns", size=(3.6, 2.7), alt=ALT)
def towns(c):
    c.view(-0.7, 4.6, -0.6, 3.5)
    c.polygon([tuple(a) for a in TOWNS], color="muted", width=0.6)
    for a in TOWNS:
        c.segment(tuple(X), tuple(a), color="muted", width=0.9)
    for v in V:
        c.arrow(tuple(X), tuple(X + L * v), color="accent", width=1.4)
    c.angle(tuple(X), tuple(X + V[1]), tuple(X + V[2]), label=r"120^\circ", r=13)
    c.point(tuple(TOWNS[0]), "A", pos="below left")
    c.point(tuple(TOWNS[1]), "B", pos="below right")
    c.point(tuple(TOWNS[2]), "C", pos="above left")
    c.point(tuple(X), "x^*", pos=200, gap=5)
    c.label(tuple(X + L * V[0]), "v_1", pos=135, gap=5, color="accent")
    c.label(tuple(X + L * V[1]), "v_2", pos=-90, gap=6, color="accent")
    c.label(tuple(X + L * V[2]), "v_3", pos=0, gap=5, color="accent")
