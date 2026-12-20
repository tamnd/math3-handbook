"""G5, Chapter 3, fig:svk-cover. The figure eight as the union of two open sets.

The figure eight is two unit circles with centres (-1, 0) and (1, 0) that touch at x_0 = (0, 0). On each circle a
point has an angle, measured at the centre of its circle. The point x_0 has the angle 0 on the left circle and 180
degrees on the right circle. (a) The set U, drawn thick: the whole left circle and the open arc of the right circle of
the angles from 60 to 300 degrees through 180. (b) The set V: the whole right circle and the open arc of the left
circle of the angles from -120 to 120 degrees through 0. (c) The intersection U and V: the two open arcs, a cross of
four open arcs at x_0. The hollow dots are the ends that the open arcs do not contain. The program checks on a fine
sample of the circles that U and V cover the figure eight and that the intersection is exactly the two arcs.
"""

import numpy as np

from mhb.figlib import FULL, figure

R = 1.0
U_RIGHT = (60, 300)     # the open arc of the right circle in U, through 180
V_LEFT = (-120, 120)    # the open arc of the left circle in V, through 0


def in_arc(t, arc):
    """Is the angle t (degrees) in the open arc from arc[0] to arc[1], counterclockwise?"""
    a0, a1 = arc
    return 0 < (t - a0) % 360 < (a1 - a0) % 360


def in_U(side, t):
    return side == "L" or in_arc(t, U_RIGHT)


def in_V(side, t):
    return side == "R" or in_arc(t, V_LEFT)


SAMPLE = [(side, t) for side in "LR" for t in np.arange(0, 360, 0.5)]
assert all(in_U(*p) or in_V(*p) for p in SAMPLE)
assert in_U("L", 0) and in_V("L", 0) and in_U("R", 180) and in_V("R", 180)
for side, t in SAMPLE:
    both = in_U(side, t) and in_V(side, t)
    assert both == (in_arc(t, V_LEFT) if side == "L" else in_arc(t, U_RIGHT))

ALT = ("Three copies of a figure eight, two circles that touch at a point x zero. In the first the whole left circle "
       "and the part of the right circle near x zero are thick; this is U. In the second the whole right circle and "
       "the part of the left circle near x zero are thick; this is V. In the third only the two parts near x zero are "
       "thick, a cross shape at x zero; this is the intersection. Hollow dots mark the open ends.")


def arc_pts(side, a0, a1):
    cx = -R if side == "L" else R
    if a1 < a0:
        a1 += 360
    t = np.radians(np.linspace(a0, a1, 80))
    return np.stack([cx + R * np.cos(t), R * np.sin(t)], axis=1)


def base(c):
    for cx in (-R, R):
        c.circle((cx, 0), R, color="light", width=0.6)


def open_arc(c, side, arc):
    c.curve(arc_pts(side, *arc), color="accent", width=1.5)
    cx = -R if side == "L" else R
    for t in arc:
        c.point((cx + R * np.cos(np.radians(t)), R * np.sin(np.radians(t))), r=1.8, hollow=True, color="accent")


@figure("g5-svk-cover", size=(FULL * 0.95, 1.35), panels=3, alt=ALT)
def plot(a, b, c):
    base(a)
    a.circle((-R, 0), R, color="accent", width=1.5)
    open_arc(a, "R", U_RIGHT)
    a.label((-R, 0), "U", pos="center")
    base(b)
    b.circle((R, 0), R, color="accent", width=1.5)
    open_arc(b, "L", V_LEFT)
    b.label((R, 0), "V", pos="center")
    base(c)
    open_arc(c, "R", U_RIGHT)
    open_arc(c, "L", V_LEFT)
    c.label((0, -1.0), r"U \cap V", pos="below")
    for cv in (a, b, c):
        cv.point((0, 0), r=1.8)
