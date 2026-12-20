"""G5, Chapter 1, fig:htpy-opening. A coffee cup deformed into a doughnut, in a vertical cut.

Each stage is a bowl, drawn as a U of width W, depth D and wall thickness TH, with a handle, drawn as an annulus of
outer radius R and inner radius RI glued to the right wall. (a) The cup. (b) The bowl is lower and wider. (c) The bowl
is a flat slab beside the handle. (d) Only the ring is left, with its core circle of radius (R + RI) / 2. The program
checks for each stage that the handle meets the wall, so the solid is connected, and that the hole of the handle
stays clear of the wall, so the cut has exactly one hole.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

TH = 0.2
# (W, D, R, RI): the width and depth of the bowl and the radii of the handle; W = 0 means no bowl
STAGES = [(1.5, 1.8, 0.55, 0.3), (2.1, 0.9, 0.55, 0.3), (2.2, TH, 0.6, 0.3), (0.0, 0.0, 0.75, 0.32)]


def handle_centre(W, D, R):
    if W == 0:
        return np.array([0.0, 0.9])
    if D > TH:
        return np.array([W / 2 + R - 0.12, D / 2])
    return np.array([W / 2 + R - 0.12, TH / 2])


for W, D, R, RI in STAGES:
    cx, cy = handle_centre(W, D, R)
    if W:
        assert cx - R < W / 2 < cx - RI          # the handle meets the wall, and its hole does not
        h = math.sqrt(R * R - (W / 2 - cx) ** 2)
        if D > TH:
            assert 0 < cy - h and cy + h < D       # the seam lies inside the right wall of the bowl
        else:
            assert cy - h < 0 and TH < cy + h      # the slab ends inside the handle

ALT = ("Four outlines in a row, each a vertical cut through a solid. First a deep cup with a ring shaped handle on "
       "the right. Then a shallower and wider bowl with the handle. Then a flat slab with the handle. Last only a "
       "ring, with a circle drawn inside it along its middle.")


def stage(c, W, D, R, RI):
    cx, cy = handle_centre(W, D, R)
    fill = tint("accent", 0.8)
    ink = dict(color="ink", width=0.8)
    c.circle((cx, cy), R, color=None, fill=fill, layer=1)
    c.circle((cx, cy), RI, fill="white", **ink)
    if not W:
        c.circle((cx, cy), R, **ink)
        c.circle((cx, cy), (R + RI) / 2, color="accent", width=1.2)
        return
    if D > TH:
        c.path([(-W / 2, D), (-W / 2, 0), (W / 2, 0), (W / 2, D), (W / 2 - TH, D), (W / 2 - TH, TH),
                (-W / 2 + TH, TH), (-W / 2 + TH, D)], color=None, closed=True, fill=fill, layer=1)
        h = math.sqrt(R * R - (W / 2 - cx) ** 2)
        a0 = math.degrees(math.acos((W / 2 - cx) / R))
        c.arc((cx, cy), R, -a0, a0, **ink)
        c.path([(W / 2, cy + h), (W / 2, D), (W / 2 - TH, D), (W / 2 - TH, TH), (-W / 2 + TH, TH),
                (-W / 2 + TH, D), (-W / 2, D), (-W / 2, 0), (W / 2, 0), (W / 2, cy - h)], **ink)
    else:
        c.path([(-W / 2, TH), (-W / 2, 0), (W / 2, 0), (W / 2, TH)], color=None, closed=True, fill=fill, layer=1)
        xt = cx - math.sqrt(R * R - (TH - cy) ** 2)
        xb = cx - math.sqrt(R * R - cy ** 2)
        c.path([(xt, TH), (-W / 2, TH), (-W / 2, 0), (xb, 0)], **ink)
        ft = math.degrees(math.atan2(TH - cy, xt - cx))
        fb = math.degrees(math.atan2(-cy, xb - cx))
        c.arc((cx, cy), R, fb % 360, ft % 360, **ink)


@figure("g5-htpy-opening", size=(FULL, 1.5), panels=4, ratios=(1.25, 1.35, 1.35, 0.8), alt=ALT)
def plot(a, b, c, d):
    for cv, st in zip((a, b, c, d), STAGES):
        stage(cv, *st)
