"""N2, Chapter 9, fig:lag-two-constraints.

The cylinder x^2 + y^2 = 1 and the plane x + y + z = 1 meet in an ellipse. On it the height z is largest,
1 + sqrt 2, at (-1/sqrt 2, -1/sqrt 2, 1 + sqrt 2) and smallest, 1 - sqrt 2, at (1/sqrt 2, 1/sqrt 2, 1 - sqrt 2).

The method: the ellipse is (cos t, sin t, 1 - cos t - sin t); the program checks both equations at each point, and
that the largest and smallest z over 3600 points are 1 + sqrt 2 and 1 - sqrt 2, at t = 5 pi/4 and t = pi/4.
"""

import math

import numpy as np

from mhb.figlib import figure

T = np.linspace(0, 2 * math.pi, 3601)
ELL = np.array([(math.cos(t), math.sin(t), 1 - math.cos(t) - math.sin(t)) for t in T])
assert np.allclose(ELL[:, 0] ** 2 + ELL[:, 1] ** 2, 1) and np.allclose(ELL.sum(axis=1), 1)
S2 = math.sqrt(2)
assert abs(ELL[:, 2].max() - (1 + S2)) < 1e-9 and abs(ELL[:, 2].min() - (1 - S2)) < 1e-9
assert abs(T[ELL[:, 2].argmax()] - 5 * math.pi / 4) < 2e-3 and abs(T[ELL[:, 2].argmin()] - math.pi / 4) < 2e-3
TOP = np.array([-1 / S2, -1 / S2, 1 + S2])
BOT = np.array([1 / S2, 1 / S2, 1 - S2])
Z0, Z1 = -1.4, 3.4
H = 1.5
PLANE = [np.array([H * math.cos(s), H * math.sin(s), 1 - H * math.cos(s) - H * math.sin(s)])
         for s in np.linspace(0, 2 * math.pi, 49)[:-1]]
assert all(abs(p.sum() - 1) < 1e-12 for p in PLANE)
ALT = ("A vertical cylinder seen from the side and above, cut by a tilted plane drawn as a shaded oval. Where they "
       "meet lies a tilted ellipse, drawn thick. Its highest point, at height 1 + sqrt 2, and its lowest point, at "
       "height 1 - sqrt 2, are marked.")


@figure("n2-two-constraints", size=(2.8, 2.9), view=(-25, 22), alt=ALT)
def two_constraints(c):
    c.polygon3(PLANE, k=0.85, opacity=0.7)
    ring = np.linspace(0, 2 * math.pi, 73)
    for z in (Z0, Z1):
        for a, b in zip(ring[:-1], ring[1:]):
            c.segment3((math.cos(a), math.sin(a), z), (math.cos(b), math.sin(b), z), color="muted", width=0.5)
    for a in np.linspace(0, 2 * math.pi, 13)[:-1]:
        c.segment3((math.cos(a), math.sin(a), Z0), (math.cos(a), math.sin(a), Z1), color="muted", width=0.3)
    for p, q in zip(ELL[::30][:-1], ELL[::30][1:]):
        c.segment3(p, q, color="accent", width=1.4)
    c.segment3(ELL[::30][-1], ELL[0], color="accent", width=1.4)
    c.point(TOP, color="accent")
    c.point(BOT, color="accent")
    c.label(TOP, r"z = 1 + \sqrt 2", pos="left", size="small", halo=True)
    c.label(BOT, r"z = 1 - \sqrt 2", pos="right", size="small", halo=True)
