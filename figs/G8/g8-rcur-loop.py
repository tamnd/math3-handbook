"""G8, Chapter 4, fig:rcur-loop.

Transport of a vector w around the square with the sides h d_phi and h d_theta on the unit sphere, first along d_phi, from
the point with phi = 50 degrees (angle from the north pole) and theta = 0. (a) h = 0.7. (b) The length of the difference
between (P w - w)/h^2 and -R(d_phi, d_theta) w for h between 0.025 and 0.7, where R(X, Y)Z = <Y, Z>X - <X, Z>Y.

The program solves the equation of transport, checks that P turns w by the enclosed area h (cos phi - cos(phi + h)), and
that the difference divided by h tends to the length of the next term, cos(phi)/2 = 0.321, for small h.
"""

import math

import numpy as np

from g8lcckit import Scene, east, grid, north, sphere, transport, turn
from g8rcurkit import Plot
from mhb.figlib import FULL, figure

PHI = math.radians(50)
P0 = sphere(PHI, 0)
D1, D2 = -north(PHI, 0), math.sin(PHI) * east(0)
W = math.cos(0.5) * east(0) + math.sin(0.5) * north(PHI, 0)


def sides(h):
    return [lambda t: sphere(PHI + h * t, 0), lambda t: sphere(PHI + h, h * t),
            lambda t: sphere(PHI + h * (1 - t), h), lambda t: sphere(PHI, h * (1 - t))]


def around(h, v, n=300):
    out = []
    for c in sides(h):
        S = transport(c, v, 0, 1, n)
        out.append((c, S))
        v = S[-1]
    return out


RW = (D2 @ W) * D1 - (D1 @ W) * D2
HS = (0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.05, 0.025)
ERR = []
for h in HS:
    PW = around(h, W)[-1][1][-1]
    assert abs(turn(W, PW, P0) - h * (math.cos(PHI) - math.cos(PHI + h))) < 1e-6
    ERR.append(np.linalg.norm((PW - W) / h ** 2 + RW))
assert abs(ERR[-1] / HS[-1] - math.cos(PHI) / 2) < 5e-3, ERR[-1] / HS[-1]
assert ERR == sorted(ERR, reverse=True)
TURN = turn(W, around(0.7, W)[-1][1][-1], P0)
assert abs(math.degrees(TURN) - 25.9) < 0.1, math.degrees(TURN)
ALT = ("Two panels. On the left a piece of a sphere with a square of coordinate lines. Arrows along the square show a "
       "vector that is carried around. At the start corner the vector that comes back is turned by about 26 degrees. "
       "On the right nine points that go down to 0 along a line as h goes to 0.")


@figure("g8-rcur-loop", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.0), share=False, view=(22, 28), alt=ALT)
def loop(a, b):
    b.camera = None
    s = Scene(a)
    s.surface(grid(sphere, 0.45, 1.85, -0.5, 1.15, 14, 16), color="light", edge="muted", width=0.08, k=(0.3, 0.85))
    run = around(0.7, W)
    L = 0.3
    for i, (c, S) in enumerate(run):
        s.curve([1.004 * c(t) for t in np.linspace(0, 1, 15)], color="ink", width=1.0)
        for f in (0.5, 1.0) if i < 3 else (0.5,):
            p, v = c(f), S[int(f * 300)]
            s.arrow(1.004 * p, 1.004 * p + L * v, color="muted", width=0.9, bias=0.3)
    s.arrow(1.004 * P0, 1.004 * P0 + L * W, color="ink", width=1.3, bias=0.4)
    s.arrow(1.004 * P0, 1.004 * P0 + L * run[-1][1][-1], color="accent", width=1.6, bias=0.45)
    s.dot(1.004 * P0, r=0.016, bias=0.5)
    s.draw()
    a.label(1.004 * P0 + L * W, "w", pos="right", size="footnotesize", gap=2, halo=True)
    a.label(1.004 * P0 + L * run[-1][1][-1], "Pw", pos="above", size="footnotesize", gap=2, color="accent", halo=True)
    p = Plot(b, (0, 0.75), (0, 0.32), xlabel="h", xticks=[(0.2, "0.2"), (0.4, "0.4"), (0.6, "0.6")],
             yticks=[(0.1, "0.1"), (0.2, "0.2"), (0.3, "0.3")])
    m = math.cos(PHI) / 2
    p.path([(0, 0), (0.75, 0.75 * m)], color="muted", width=0.7, dash="dashed")
    for h, e in zip(HS, ERR):
        p.dot((h, e), color="accent", r=1.7)
