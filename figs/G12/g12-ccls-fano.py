"""G12, Chapter 10, fig:ccls-fano.

The seven lines of the plane with seven points, with arrows for the products of the units of the octonions.

The program multiplies the units with the doubling rule and checks each arrow of the picture and that each pair of
units lies on exactly one line.
"""

import itertools
import math

import numpy as np

from _ccls import mul
from mhb.figlib import FULL, figure

U = np.eye(8)
LINES = [(5, 3, 6), (6, 1, 7), (7, 2, 5), (1, 4, 5), (2, 4, 6), (3, 4, 7)]
RING = (1, 2, 3)
for t in LINES + [RING]:
    for k in range(3):
        i, j, m = t[k], t[(k + 1) % 3], t[(k + 2) % 3]
        assert np.allclose(mul(U[i], U[j]), U[m]) and np.allclose(mul(U[j], U[i]), -U[m])
pairs = [frozenset(p) for t in LINES + [RING] for p in itertools.combinations(t, 2)]
assert len(pairs) == len(set(pairs)) == 21
R = 2.0
POS = {5: 210, 6: 330, 7: 90, 1: 30, 2: 150, 3: 270}
P = {k: (R if k > 4 else R / 2) * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for k, a in POS.items()}
P[4] = np.zeros(2)
for a, m, b in LINES:
    u, v = P[m] - P[a], P[b] - P[m]
    assert abs(u[0] * v[1] - u[1] * v[0]) < 1e-9 and u @ v > 0
assert np.allclose([(P[5] + P[6]) / 2, (P[6] + P[7]) / 2, (P[7] + P[5]) / 2], [P[3], P[1], P[2]])
ALT = ("A triangle with its three medians and the circle through the midpoints of the sides. The seven points are the "
       "corners, the midpoints and the center. Each line and the circle has arrows.")
LABEL = {5: 210, 6: 330, 7: 90, 1: 30, 2: 150, 3: 270, 4: 0}


@figure("g12-ccls-fano", size=(0.6 * FULL, 2.7), alt=ALT)
def picture(c):
    for a, m, b in LINES:
        for p, q in ((P[a], P[m]), (P[m], P[b])):
            h = p + 0.58 * (q - p)
            c.path([p, h], color="ink", width=0.8, arrow="->")
            c.path([h, q], color="ink", width=0.8)
    for a0 in (30, 150, 270):
        c.arc((0, 0), R / 2, a0, a0 + 66, color="accent", width=1.0, arrow="->")
        c.arc((0, 0), R / 2, a0 + 64, a0 + 120, color="accent", width=1.0)
    for k, p in P.items():
        c.point(p, r=2.4)
        c.label(p, f"e_{k}", pos=LABEL[k], gap=6 if k != 4 else 8)
