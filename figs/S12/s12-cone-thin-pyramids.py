"""S12, Chapter 12, fig:cone-thin-pyramids. A ball cut into many thin pyramids. Each pyramid has its apex at the
centre O and a small piece of the surface as its base. One of them is shown: its four side edges are radii, so its
height is nearly r.

Method: s12kit_cone.sphere() in glass colours; the piece of the surface is a small patch of the sphere between two
circles of latitude and two of longitude on the side toward the reader, filled in the accent; four segments join O
to its corners. A few more meridians and parallels on the front half suggest the other pieces. The code checks that
the corners of the patch are on the sphere and face the reader.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import CUT, GLASS, D, proj, sphere  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

R = 1.6
A0 = math.atan2(D[1], D[0])


def on(lon, lat):
    return np.array([R * math.cos(lat) * math.cos(lon), R * math.cos(lat) * math.sin(lon), R * math.sin(lat)])


LONS = [A0 + math.radians(d) for d in (30.0, 56.0)]
LATS = [math.radians(d) for d in (22.0, 46.0)]
PATCH = [on(LONS[0], LATS[0]), on(LONS[1], LATS[0]), on(LONS[1], LATS[1]), on(LONS[0], LATS[1])]
for p in PATCH:
    assert abs(np.linalg.norm(p) - R) < 1e-12 and p @ D > 0


@figure("s12-cone-thin-pyramids", size=(HALF, 2.0), alt="A ball with its centre O. A small dark piece of its surface is joined to O by four lines, so it is the base of a thin pyramid with its apex at O and a height of nearly r.")
def thin(c):
    sphere(c, (0.0, 0.0, 0.0), R, colors=GLASS, equator=False)
    for d in range(-60, 61, 28):
        lon = A0 + math.radians(d)
        pts = [proj(on(lon, math.radians(t))) for t in range(-80, 81, 4)]
        c.path(pts, color="muted", width=0.3)
    for t in range(-56, 61, 26):
        pts = [proj(on(A0 + math.radians(d), math.radians(t))) for d in range(-88, 89, 4)]
        c.path(pts, color="muted", width=0.3)
    edge = []
    for (l0, t0), (l1, t1) in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))):
        for k in range(9):
            f = k / 8
            edge.append(proj(on(LONS[l0] + f * (LONS[l1] - LONS[l0]), LATS[t0] + f * (LATS[t1] - LATS[t0]))))
    c.polygon(edge, fill=CUT, width=0.8)
    o = proj((0.0, 0.0, 0.0))
    for p in PATCH:
        c.segment(o, proj(p), width=0.6)
    c.point(o, "O", pos="below right")  # right of the meridian that passes just left of O
    c.label((o + proj(PATCH[1])) / 2, "r", pos="below right")
