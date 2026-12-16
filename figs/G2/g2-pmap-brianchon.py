"""G2, Chapter 9, fig:pmap-brianchon. Brianchon's point.

Six lines touch a circle, and consecutive lines meet at the vertices V1, ..., V6 of a hexagon. The three diagonals V1V4,
V2V5 and V3V6 meet at one point (thm:pmap-brianchon). The program finds the vertices from the tangent lines
x cos t + y sin t = 1 by cross products and checks the common point.
"""

import numpy as np

from mhb.figlib import figure

T = np.radians((0, 50, 115, 170, 235, 300))
LINES = [np.array([np.cos(t), np.sin(t), -1.0]) for t in T]
V = []
for i in range(6):
    v = np.cross(LINES[i], LINES[(i + 1) % 6])
    V.append(v[:2] / v[2])


def h(p):
    return np.array([p[0], p[1], 1.0])


diag = [np.cross(h(V[i]), h(V[i + 3])) for i in range(3)]
assert abs(np.linalg.det(np.array(diag))) < 1e-9
O = np.cross(diag[0], diag[1])
O = O[:2] / O[2]

ALT = ("A circle with a hexagon around it whose six sides touch the circle. The three diagonals that join opposite "
       "vertices are drawn in colour and pass through one point inside the circle.")


@figure("g2-pmap-brianchon", size=(2.6, 2.4), alt=ALT)
def brianchon(c):
    c.circle((0, 0), 1.0, color="muted", width=0.8)
    c.polygon(V, width=0.8)
    for i in range(3):
        c.segment(V[i], V[i + 3], color="accent", width=1.0)
    for i, v in enumerate(V):
        c.point(v, f"V_{i + 1}")
    c.point(O, color="accent")
