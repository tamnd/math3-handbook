"""N2, Chapter 5, fig:chain-cylindrical-coordinates.

Cylindrical coordinates (r, theta, z) of a point p in space: the shadow of p in the (x, y) plane at distance r from
the origin and polar angle theta, and the height z.

The method: the program builds p from r = 1.6, theta = 50 degrees, z = 1.4 and checks that r and theta come back from
the coordinates of p.
"""

import math

import numpy as np

from mhb.figlib import figure

RR, TH, ZZ = 1.6, math.radians(50), 1.4
P = np.array([RR * math.cos(TH), RR * math.sin(TH), ZZ])
S = np.array([P[0], P[1], 0.0])
assert abs(math.hypot(P[0], P[1]) - RR) < 1e-12 and abs(math.atan2(P[1], P[0]) - TH) < 1e-12
ALT = ("Three axes x, y, z. A point p in space is joined by a dashed vertical segment of length z to its shadow in "
       "the x, y plane. A segment of length r goes from the origin to the shadow, and a small arc near the origin "
       "marks the angle theta from the x-axis to this segment. A faint circle of radius r around the z-axis at "
       "the height of p shows the cylinder.")


@figure("n2-cylindrical-coordinates", size=(3.0, 2.6), view=(30, 22), alt=ALT)
def cylindrical(c):
    c.axes3((2.2, 2.2, 2.0))
    u = np.linspace(0, 2 * math.pi, 73)
    for h in (0.0, ZZ):
        c.path([(RR * math.cos(t), RR * math.sin(t), h) for t in u], color="light", width=0.5)
    c.segment3((0, 0, 0), S, color="accent", width=1.0)
    c.label(S / 2, "r", pos="above right", color="accent")
    c.segment3(S, P, color="muted", width=0.6, dash="dashed")
    c.label((S + P) / 2, "z", pos="right")
    c.segment3((0, 0, 0), P, color="ink", width=0.8)
    a = np.linspace(0, TH, 20)
    c.path([(0.55 * math.cos(t), 0.55 * math.sin(t), 0) for t in a], color="accent", width=0.7)
    c.label((0.55 * math.cos(TH / 2), 0.55 * math.sin(TH / 2), 0), r"\theta", pos="below", color="accent")
    c.point(S, color="muted")
    c.point(P, r"\mathbf{p}", pos="above right")
