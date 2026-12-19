"""S12, Chapter 2, fig:asum-ball. A triangle on a ball with three right angles. Its sides are the lines of longitude
from the North Pole N to A and to B on the equator, and the quarter of the equator from A to B.

Method: a unit ball seen from the front, tilted by ELEV degrees so that the North Pole shows. A point at longitude
lon and latitude lat goes to x = cos(lat) sin(lon), y = sin(lat) cos(ELEV) - cos(lat) cos(lon) sin(ELEV); it is
on the front half when its depth is positive. A and B are at the longitudes -45 and 45, a quarter turn apart.
The code checks on the ball itself (in space) that the three angles are right angles, with the tangent vectors.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ELEV = 22.0
LA, LB = -45.0, 45.0


def space(lon, lat):
    lo, la = math.radians(lon), math.radians(lat)
    return np.array((math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)))


def flat(lon, lat):
    p = space(lon, lat)
    e = math.radians(ELEV)
    return np.array((p[0], p[1] * math.cos(e) - p[2] * math.sin(e))), p[1] * math.sin(e) + p[2] * math.cos(e)


def tangent(p, q):
    """The direction at p of the great circle from p to q, in space."""
    t = q - (p @ q) * p
    return t / np.linalg.norm(t)


Ns, As, Bs = space(0, 90), space(LA, 0), space(LB, 0)
for v, p, q in ((As, Ns, Bs), (Bs, Ns, As), (Ns, As, Bs)):
    assert abs(tangent(v, p) @ tangent(v, q)) < 1e-12
N, A, B = flat(0, 90)[0], flat(LA, 0)[0], flat(LB, 0)[0]


@figure("s12-asum-ball", size=(WIDE, 2.4), alt="A ball with its equator. A triangle on the ball has its corners at the North Pole N and at two points A and B on the equator, a quarter of the way round apart. Its sides are two lines of longitude and a part of the equator. Each of its three angles is marked as a right angle.")
def asum_ball(c):
    kid(c)
    region = [flat(LA, t)[0] for t in np.linspace(90, 0, 40)]
    region += [flat(t, 0)[0] for t in np.linspace(LA, LB, 40)]
    region += [flat(LB, t)[0] for t in np.linspace(0, 90, 40)]
    c.path(region, color=None, closed=True, fill=LIGHT)
    c.circle((0, 0), 1.0, color="ink", width=1.0)
    lons = np.linspace(-180, 180, 241)
    pts = [flat(t, 0) for t in lons]
    front = [p for p, z in pts if z >= 0]
    back = [p for p, z in pts if z < 0]
    c.path(sorted(front, key=lambda p: p[0]), color="muted", width=0.8)
    c.path(sorted(back, key=lambda p: p[0]), color="muted", width=0.8, dash="dashed")
    for lon in (LA, LB):
        c.path([flat(lon, t)[0] for t in np.linspace(0, 90, 60)], color="ink", width=1.4)
    c.path([flat(t, 0)[0] for t in np.linspace(LA, LB, 60)], color="ink", width=1.4)
    c.right_angle(A, flat(LA, 8)[0], flat(LA + 8, 0)[0], s=7, color="accent")
    c.right_angle(B, flat(LB - 8, 0)[0], flat(LB, 8)[0], s=7, color="accent")
    c.right_angle(N, flat(LA, 80)[0], flat(LB, 80)[0], s=7, color="accent")
    c.point(N)
    c.label(N, "N", pos="above", gap=6)  # above the outline of the ball, which passes just over N
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="below right")
    c.text((1.05, -0.05), "equator", pos="right", color="muted")
