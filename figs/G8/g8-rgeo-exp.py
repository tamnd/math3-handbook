"""G8, Chapter 3, fig:rgeo-exp.

The exponential map of the graph z = 1.2 exp(-(x^2 + y^2)) at the point p with x = -1.6, y = 0. (a) The tangent
plane with 24 rays of length 3.2 and the circles of radius 0.8, 1.6, 2.4 and 3.2. (b) The images, seen from above. The
dashed circle x^2 + y^2 = 1 marks the bump.

The program solves the geodesic equation for 192 directions. It checks that the speed stays 1, and that two of the
images of rays near the axis cross behind the bump.
"""

import math

import numpy as np

from g8rgeokit import Graph, frame, geodesic
from mhb.figlib import FULL, figure

C, R = 1.2, 3.2


def h(x, y):
    return C * math.exp(-x * x - y * y)


S = Graph(lambda x, y: (-2 * x * h(x, y), -2 * y * h(x, y)),
          lambda x, y: ((4 * x * x - 2) * h(x, y), 4 * x * y * h(x, y), (4 * y * y - 2) * h(x, y)))
P0 = np.array([-1.6, 0.0, h(-1.6, 0)])
E1, E2 = frame(S, P0, (1, 0, 0))
M = 192
RAYS = []
for k in range(M):
    a = 2 * math.pi * k / M
    P, V = geodesic(S, P0, math.cos(a) * E1 + math.sin(a) * E2, R, 320)
    assert abs(np.linalg.norm(V, axis=1) - 1).max() < 1e-7 and abs(P[-1][2] - h(P[-1][0], P[-1][1])) < 1e-7
    RAYS.append(P)
# the ray k = 8 starts to the left of the axis and ends to the right of it: it crosses the axis y = 0, and so
# does its mirror image
assert RAYS[8][20][1] > 0 > RAYS[8][-1][1]
ALT = ("On the left a disc with 24 straight rays and four circles. On the right the images of the rays and circles "
       "seen from above. A dashed circle on the right side marks the bump. Away from the bump they look like the "
       "left picture. The rays that pass over the sides of the bump bend towards each other and cross behind it.")


@figure("g8-rgeo-exp", size=(FULL, 2.7), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def picture(a, b):
    ts = np.linspace(0, 2 * math.pi, 97)
    for i in range(1, 5):
        r = R * i / 4
        a.path([(r * math.cos(t), r * math.sin(t)) for t in ts[:-1]], closed=True, color="muted", width=0.5)
        b.path([P[80 * i][:2] for P in RAYS], closed=True, color="muted", width=0.5)
    b.path([(math.cos(t), math.sin(t)) for t in ts[:-1]], closed=True, color="ink", width=0.6, dash="dashed")
    for k in range(24):
        t = 2 * math.pi * k / 24
        a.path([(0, 0), (R * math.cos(t), R * math.sin(t))], color="accent", width=0.7)
        b.path([p[:2] for p in RAYS[8 * k][::8]], color="accent", width=0.7)
    a.point((0, 0), r=1.5)
    b.point(P0[:2], r=1.5)
    a.caption = r"$T_pM$"
    b.caption = r"$M$"
