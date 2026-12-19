"""N3, Chapter 4, fig:cpt-epsilon-net.

An ε-net of a set K of the plane. K is a crescent, sampled by a fine grid of its points. The greedy method of
alg:cpt-greedy-net scans the sample and keeps a point when it is at distance at least ε from each kept point. The
kept points form an ε-net: the open discs of radius ε about them cover the sample. They are also at distance at least
ε from each other.

The program runs the greedy method with ε = 0.45 and checks both properties.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EPS = 0.45


def inside(x, y):
    return x * x + y * y <= 4 and (x - 0.9) ** 2 + y * y >= 1.69


PTS = [(x, y) for x in np.arange(-2, 2.01, 0.05) for y in np.arange(-2, 2.01, 0.05) if inside(x, y)]
NET = []
for p in PTS:
    if all(math.dist(p, q) >= EPS for q in NET):
        NET.append(p)
assert all(any(math.dist(p, q) < EPS for q in NET) for p in PTS)
assert all(math.dist(p, q) >= EPS for i, p in enumerate(NET) for q in NET[i + 1:])
OUTER = [(2 * math.cos(t), 2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 241)]
ALT = (f"A crescent-shaped region of the plane. {len(NET)} points of it are marked with dots, and a light disc of "
       "radius epsilon is drawn about each dot. The discs overlap and together cover the whole crescent.")


@figure("n3-cpt-epsilon-net", size=(FULL, 2.4), alt=ALT)
def net(c):
    c.view(-4.6, 4.6, -2.5, 2.5)
    a = math.acos((4 - 1.69 + 0.81) / (2 * 2 * 0.9))
    t1 = np.linspace(a, 2 * math.pi - a, 160)
    b = math.atan2(2 * math.sin(a), 2 * math.cos(a) - 0.9)
    t2 = np.linspace(2 * math.pi - b, b, 160)
    crescent = [(2 * math.cos(t), 2 * math.sin(t)) for t in t1] + [(0.9 + 1.3 * math.cos(t), 1.3 * math.sin(t))
                                                                  for t in t2]
    c.region(crescent, k=0.75)
    c.path(crescent, color="ink", width=0.7, closed=True)
    for p in NET:
        c.circle(p, EPS, color="accent", width=0.5)
        c.point(p, color="accent", r=1.2)
    c.label((-2.1, 1.6), "K", pos="center")
    q = NET[0]
    c.segment(q, (q[0] + EPS, q[1]), color="ink", width=0.6)
    c.label((q[0] + EPS / 2, q[1]), r"\varepsilon", pos="below", size="scriptsize", halo=True)
