"""F11, Chapter 8, fig:scir-encode. The lift of loop . loop . loop^{-1} to the universal cover.

The same spiral as in fig:scir-spiral, over the circle S^1, with the fiber over base on a dashed vertical line at
the floors -1, 0, 1, 2. The lift starts at 0, goes up two turns to 2 and comes back one turn to 1. The return trip
is drawn a little outside the spiral, and meets it at its two ends, so that both trips show. The program builds the lift from the list of
exponents [1, 1, -1], checks that the walk of floors is 0, 1, 2, 1, and checks that each trip starts and stops on
the dashed line.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 4.4, 3.0
CX, RX, RY = 2.2, 1.25, 0.28
Y0, YC, STEP = 1.3, 0.38, 0.42
FLOORS = [-1, 0, 1, 2]
WORD = [1, 1, -1]


def helix(t, out=0.0):
    a = 2 * math.pi * t
    return np.array([CX + (RX + out) * math.cos(a), Y0 + STEP * t + (RY + out / 4) * math.sin(a)])


WALK = [0]
for e in WORD:
    WALK.append(WALK[-1] + e)
assert WALK == [0, 1, 2, 1]
TRIPS = []
for i, e in enumerate(WORD):
    ts = np.linspace(WALK[i], WALK[i + 1], 121)
    out = (0.0 if e > 0 else 0.16) * np.sin(np.pi * np.linspace(0, 1, 121))   # zero at both ends
    TRIPS.append(np.array([helix(t, o) for t, o in zip(ts, out)]))
    assert np.allclose(TRIPS[-1][0], helix(WALK[i])) and np.allclose(TRIPS[-1][-1], helix(WALK[i + 1]))
BASE = np.array([CX + RX, YC])

ALT = ("An ellipse at the bottom is the circle, with base on its right, and a spiral above it with the floors "
       "minus 1, 0, 1 and 2 on a dashed line over base. A colored path starts at 0, goes up two turns to 2, and "
       "comes back one turn to 1, a little outside the spiral.")


@figure("f11-scir-encode", size=(W, H), alt=ALT)
def encode(c):
    c.view(0, W, 0, H)
    th = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([CX + RX * np.cos(th), YC + RY * np.sin(th)], axis=1), color="ink", width=0.9, closed=True)
    ts = np.linspace(-1.45, 2.45, 500)
    c.path(np.array([helix(t) for t in ts]), color="muted", width=0.5)
    for tr in TRIPS:
        c.curve(tr, width=1.3)
        c.arrow(tr[-10], tr[-1], color="accent", width=1.3)
    c.path([BASE, (BASE[0], helix(2)[1] + 0.3)], color="muted", width=0.4, dash="dashed")
    c.point(BASE, r=1.8)
    c.label(BASE, r"\mathrm{base}", pos="below right", size="footnotesize")
    for k in FLOORS:
        p = helix(k)
        c.point(p, r=1.8)
        c.label(p, str(k), pos="right", size="footnotesize")
    c.label((CX - RX - 0.05, YC), "S^1", pos="left", size="footnotesize")
