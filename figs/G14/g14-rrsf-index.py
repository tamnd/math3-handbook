"""G14, Chapter 7, fig:rrsf-index. The cone h^2 = y^2 + z^2 of the form with the signature (1, 2)."""

import numpy as np

from mhb.figlib import WIDE, figure

EL = np.radians(20)                                                  # the elevation of the eye


def page(h, y, z):
    """The orthographic projection with the h-axis upwards."""
    return np.array([y, h * np.cos(EL) + z * np.sin(EL)])


def form(v):
    return v[0] ** 2 - v[1] ** 2 - v[2] ** 2


H = (1.35, 0.0, 0.0)
T = np.linspace(0, 2 * np.pi, 121)
RIM = [(1.9, 1.9 * np.cos(t), 1.9 * np.sin(t)) for t in T]
assert form(H) > 0 and all(abs(form(v)) < 1e-9 for v in RIM)
PLANE = [(0, y, z) for y, z in ((-2.9, -2.6), (2.9, -2.6), (2.9, 2.6), (-2.9, 2.6))]
assert all(v[0] * H[0] == 0 and form(v) < 0 for v in PLANE)          # orthogonal to H, and negative
# the outline of the cone on the page: the tangents from 0 to the ellipse of the rim
s = np.tan(EL)                                                       # sin of the angle where the tangent touches
TOUCH = [(1.9, sign * 1.9 * np.sqrt(1 - s * s), 1.9 * s * -1) for sign in (1, -1)]
for v in TOUCH:
    p = page(*v)
    q = page(v[0], v[1] - 1e-5 * v[2], v[2] + 1e-5 * v[1])
    assert abs(form(v)) < 1e-9 and abs(p[0] * (q - p)[1] - p[1] * (q - p)[0]) < 1e-8

TAU = np.arcsin(s)                                                   # the angle of the point of contact


def arc(a, b):
    return [(1.9, 1.9 * np.cos(t), 1.9 * np.sin(t)) for t in np.linspace(a, b, 61)]


ALT = ("A double cone in space with its point in 0 and a vertical axis. The upper half has the label D squared greater "
       "than 0 and D dot H greater than 0. The arrow H lies inside it. A horizontal plane, the orthogonal space of H, "
       "meets the cone only in 0. Hidden parts are dashed. Outside the cone D squared is negative.")


@figure("g14-rrsf-index", size=(WIDE, 3.0), alt=ALT)
def index(c):
    for sign, col in ((1, "series1"), (-1, "series2")):
        rim = [sign * page(*v) for v in RIM]
        left, right = (sign * page(*v) for v in TOUCH[::-1])
        c.region([(0, 0), left, *([sign * page(1.9, 1.9 * np.cos(t), 1.9 * np.sin(t))
                                   for t in np.linspace(np.pi - np.arcsin(-s), np.arcsin(-s), 61)]), right],
                 color=col, k=0.85)
        if sign == 1:
            c.polyline(rim, color=col, width=1.1)
        else:                                                        # the far arc is behind the lower cone
            near = [-page(*v) for v in arc(np.pi + TAU, -TAU)]
            far = [-page(*v) for v in arc(np.pi + TAU, 2 * np.pi - TAU)]
            c.polyline(near, color=col, width=1.1)
            c.polyline(far, color=col, width=0.7, dash="dashed")
        for p in (left, right):
            c.segment((0, 0), p, color=col, width=1.1)
    back_right, back_left = page(*PLANE[2]), page(*PLANE[3])
    c.polyline([back_left, page(*PLANE[0]), page(*PLANE[1]), back_right], color="muted", width=0.9)
    tip = page(*TOUCH[0])
    hidden = np.array([back_right[1] * tip[0] / tip[1], back_right[1]])  # the far edge goes behind the upper cone here
    mirror = hidden * (-1, 1)
    c.segment(back_left, mirror, color="muted", width=0.9)
    c.segment(hidden, back_right, color="muted", width=0.9)
    c.segment(mirror, hidden, color="muted", width=0.7, dash="dashed")
    c.arrow((0, 0), page(*H), color="ink", width=1.3)
    c.label(page(*H), "H", pos="right", size="small")
    c.point((0, 0), color="ink", r=2.2)
    c.label(page(0, 2.9, 0), r"H^\perp", pos="right", size="small", color="muted")
    c.label((2.15, 1.75), r"D^2 > 0 ,\ D \cdot H > 0", pos="right", size="small", color="series1")
    c.label((2.15, -1.75), r"D^2 > 0 ,\ D \cdot H < 0", pos="right", size="small", color="series2")
    c.label((-2.3, 0.0), "D^2 < 0", pos="center", size="small")
