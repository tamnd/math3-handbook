"""G12, Chapter 1, fig:gliea-commutator.

The angle of the four turns against the angle t of each turn, in degrees, and the parabola t^2 (t in radian, the value
again in degrees).

The program computes the angle from the product of the four matrices and checks the formula 4 arcsin(sin(t/2)^2) at all
points of the curve, and the two values 120 and 141.4 degrees at t = 90 degrees.
"""

import math

import numpy as np

from g12glieakit import angle, four_turns
from mhb.figlib import figure

END = 110.0
ts = np.linspace(0, END, 60)


def theta(deg):
    return math.degrees(4 * math.asin(math.sin(math.radians(deg) / 2) ** 2))


def square(deg):
    return math.degrees(math.radians(deg) ** 2)


for d in ts:
    a = math.degrees(angle(four_turns(math.radians(d))))
    assert abs(min(theta(d), 360 - theta(d)) - a) < 1e-5
assert abs(theta(90) - 120) < 1e-9 and abs(square(90) - 141.37) < 0.01
ALT = ("Two curves that start at 0 with a horizontal tangent. They agree up to about 40 degrees. Then the dashed "
       "parabola is above the solid curve. At 90 degrees the values are 120 and 141.4 degrees.")


@figure("g12-gliea-commutator", size=(4.5, 2.5), aspect="auto", alt=ALT)
def commutator(ax):
    ax.axes(0, END, 0, 215, "t", r"\theta", xticks=[30, 60, 90], yticks=[60, 120, 180], over=8,
            xticklabels=[r"30^\circ", r"60^\circ", r"90^\circ"], yticklabels=[r"60^\circ", r"120^\circ", r"180^\circ"])
    ax.helper((90, 0), (90, square(90)))
    ax.helper((0, 120), (90, 120))
    ax.path([(d, square(d)) for d in ts], color="ink", width=0.8, dash="dashed")
    ax.curve([(d, theta(d)) for d in ts])
    ax.point((90, 120), r=1.7)
    ax.point((90, square(90)), r=1.7)
    ax.label((90, square(90)), r"141.4^\circ", pos="above left", gap=3)
    ax.label((104, square(104)), "t^2", pos="left", gap=6)
    ax.label((104, theta(104)), r"\theta(t)", pos="below right", gap=3)
