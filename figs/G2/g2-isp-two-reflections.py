"""G2, Chapter 3, fig:isp-two-reflections.

Two planes through the axis, at the angle alpha = 35 degrees, seen along the axis. The reflection in the first
plane and then in the second turns x by 2 alpha = 70 degrees about the axis.

The method: the planes are the lines at 0 and 35 degrees; x is at -20 degrees. The program reflects x twice and
checks that the image is x turned by 70 degrees.
"""

import math

import numpy as np

from mhb.figlib import figure

AL = math.radians(35)


def refl(t):
    """The reflection of the plane in the line through 0 at the angle t."""
    return np.array([[math.cos(2 * t), math.sin(2 * t)], [math.sin(2 * t), -math.cos(2 * t)]])


def at(deg, r=1.0):
    return np.array([r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))])


X = at(-20)
Y = refl(0) @ X
Z = refl(AL) @ Y
assert np.allclose(Y, at(20)) and np.allclose(Z, at(50))
R = np.array([[math.cos(2 * AL), -math.sin(2 * AL)], [math.sin(2 * AL), math.cos(2 * AL)]])
assert np.allclose(refl(AL) @ refl(0), R)

ALT = ("Two lines through a centre O at 35 degrees: the two mirror planes seen edge on. A point x below the first "
       "line, its mirror image above it, and the image of that in the second line. An arc from x to the last "
       "point marks the angle 70 degrees.")


@figure("g2-isp-two-reflections", size=(2.6, 2.3), alt=ALT)
def two_reflections(c):
    c.segment(at(180, 1.25), at(0, 1.35), color="series1", width=0.9)
    c.segment(at(180 + 35, 1.25), at(35, 1.35), color="series2", width=0.9)
    c.label(at(0, 1.35), r"\Pi_1", pos="right", color="series1")
    c.label(at(35, 1.35), r"\Pi_2", pos="above right", color="series2")
    c.arc((0, 0), 1.0, -20, 50, color="muted", width=0.5, dash="dashed")
    c.angle((0, 0), at(0), at(35), label=r"\alpha", r=16)
    c.angle((0, 0), at(-20), at(50), label=r"2\alpha", r=30, color="series3")
    c.point((0, 0), r"O", pos="below left")
    c.point(X, r"x", pos="right")
    c.point(Y, r"\sigma_1 x", pos="right")
    c.point(Z, r"\sigma_2\sigma_1 x", pos="above")
