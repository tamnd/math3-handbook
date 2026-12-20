"""G5, Chapter 1, fig:htpy-mapping-cylinder. The mapping cylinder of f(z) = z^2 on the circle.

The bottom circle is X at height 0 and the top circle is Y at height 1. The segment over the point at angle theta of
X ends at the point at angle 2 theta of Y. Sixteen segments are drawn, at theta = 2 pi k / 16. The program checks that
the segments over z and -z end at the same point, so that the sixteen segments end at eight points of Y, and that
the deformation retraction r_t([x, s]) = [x, s + t (1 - s)] moves each point up its segment, ending on Y at t = 1.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

HT = 1.6
K = 16


def bottom(a):
    return np.array([math.cos(a), math.sin(a), 0.0])


def top(a):
    return np.array([math.cos(a), math.sin(a), HT])


def f_angle(a):
    return 2 * a


ANGLES = [2 * math.pi * k / K for k in range(K)]
ENDS = {(round(math.cos(f_angle(a)), 9), round(math.sin(f_angle(a)), 9)) for a in ANGLES}
assert len(ANGLES) == 16 and len(ENDS) == 8
for a in ANGLES:
    assert np.allclose(top(f_angle(a)), top(f_angle(a + math.pi)))


def seg_point(a, s):
    """The point [x, s] of the mapping cylinder, drawn on the segment from x to f(x)."""
    return (1 - s) * bottom(a) + s * top(f_angle(a))


def r(a, s, t):
    return seg_point(a, s + t * (1 - s))


assert all(np.allclose(r(a, s, 1), top(f_angle(a))) for a in ANGLES for s in (0, 0.3, 1))

ALT = ("Two circles in space, one above the other. Sixteen straight segments rise from the bottom circle to the top "
       "circle; two segments end at each of eight points of the top circle. Arrows on the segments point up.")


@figure("g5-htpy-mapping-cylinder", size=(WIDE * 0.75, 2.9), view=(-60, 24), alt=ALT)
def plot(c):
    us = np.linspace(0, 2 * math.pi, 145)
    c.curve([bottom(u) for u in us], color="ink", width=1.0)
    c.curve([top(u) for u in us], color="accent")
    for a in ANGLES:
        c.path([bottom(a), top(f_angle(a))], color="muted", width=0.5)
        c.arrow(r(a, 0, 0.35), r(a, 0, 0.6), color="ink", width=0.5)
    for a in ANGLES[:8]:
        c.point(top(f_angle(a)), r=1.2, color="accent")
    c.label(bottom(-math.pi / 2), "X", pos="below")
    c.label(top(math.pi / 2), "Y", pos="above")
