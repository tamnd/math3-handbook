"""G3, Chapter 1, fig:scv-rigid.

Three congruent curves. In the middle, two turns of the helix gamma(t) = (cos t, sin t, 0.2 t), 0 <= t <= 4 pi,
which turns like a common screw (tau > 0). On the right, its image under a proper rigid motion: the rotation by
40 degrees about the x-axis followed by a translation. On the left, its image under the reflection in the plane
x = -1.6, which turns the other way (tau < 0).

The method: the program computes kappa and tau of the three curves from exact derivatives (the derivatives of
M(gamma) are Q times those of gamma) and checks that kappa agrees, that tau agrees for the rotation and changes
sign for the reflection.
"""

import math

import numpy as np

from g3kit import frame_of
from mhb.figlib import figure

C = 0.2


def d(t):
    return (np.array([-math.sin(t), math.cos(t), C]), np.array([-math.cos(t), -math.sin(t), 0.0]),
            np.array([math.sin(t), -math.cos(t), 0.0]))


def g(t):
    return np.array([math.cos(t), math.sin(t), C * t])


a = math.radians(40)
ROT = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
SHIFT = np.array([3.6, 0.6, 0.2])
REF = np.diag([-1.0, 1.0, 1.0])
REF_SHIFT = np.array([-3.2, 0.0, 0.0])
for t in np.linspace(0, 4 * math.pi, 13):
    _, _, _, k, ta = frame_of(*d(t))
    _, _, _, k1, t1 = frame_of(*(ROT @ v for v in d(t)))
    _, _, _, k2, t2 = frame_of(*(REF @ v for v in d(t)))
    assert abs(k1 - k) < 1e-12 and abs(k2 - k) < 1e-12 and abs(t1 - ta) < 1e-12 and abs(t2 + ta) < 1e-12
    assert ta > 0
TS = np.linspace(0, 4 * math.pi, 400)
ALT = ("Three springs side by side. The middle one is a helix that climbs counterclockwise. The right one is the "
       "same spring tilted and moved. The left one is its mirror image, which climbs clockwise, like a "
       "left-handed screw. A dashed vertical line between the left and middle springs marks the mirror.")


@figure("g3-scv-rigid", size=(4.6, 2.4), view=(-80, 20), alt=ALT)
def rigid(c):
    c.path([g(t) for t in TS], color="ink", width=1.1)
    c.path([ROT @ g(t) + SHIFT for t in TS], color="accent", width=1.1)
    c.path([REF @ g(t) + REF_SHIFT for t in TS], color="muted", width=1.1)
    c.segment3((-1.6, 0, -0.3), (-1.6, 0, 2.9), color="muted", width=0.5, dash="dashed")
    c.label(g(4 * math.pi), r"\tau > 0", pos="above")
    c.label(ROT @ g(4 * math.pi) + SHIFT, r"\tau > 0", pos="above right")
    c.label(REF @ g(4 * math.pi) + REF_SHIFT, r"\tau < 0", pos="above")
