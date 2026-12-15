"""N2, Chapter 11, fig:cov-polar-area-element.

The grid of polar coordinates in the first quadrant: the circles r = 0.5, 1, ..., 2.5 and the rays at multiples of
15 degrees. One polar rectangle r in [1.5, 2], theta in [30, 45] degrees is shaded, with its sides dr and r dtheta,
and a polar rectangle with the same dr and dtheta near the origin is shaded more lightly.

The method: the program computes the exact area ((r + dr)^2 - r^2) dtheta / 2 of the two cells and checks that the
outer one is (r + dr/2)/(r' + dr/2) times larger, and close to r dr dtheta.
"""

import math

import numpy as np

from mhb.figlib import figure

RS = np.arange(0.5, 2.51, 0.5)
DR, DT = 0.5, math.radians(15)
R0, T0 = 1.5, math.radians(30)
R1 = 0.5


def area(r):
    return ((r + DR) ** 2 - r ** 2) * DT / 2


def cell(r, t0, n=20):
    a = np.linspace(t0, t0 + DT, n)
    return ([(r * math.cos(t), r * math.sin(t)) for t in a]
            + [((r + DR) * math.cos(t), (r + DR) * math.sin(t)) for t in a[::-1]])


assert abs(area(R0) - (R0 + DR / 2) * DR * DT) < 1e-12
assert abs(area(R0) / area(R1) - (R0 + DR / 2) / (R1 + DR / 2)) < 1e-12
assert abs(area(R0) - R0 * DR * DT) < 0.2 * area(R0)
ALT = ("The first quadrant with quarter circles of radius 0.5, 1, 1.5, 2 and 2.5 about the origin, and rays from "
       "the origin every 15 degrees. One curved cell between the radii 1.5 and 2 and between the angles 30 and 45 "
       "degrees is shaded; its radial side is labelled delta r and its curved side r delta theta. A cell with the "
       "same angles between the radii 0.5 and 1 is shaded more lightly and is smaller.")


@figure("n2-polar-area-element", size=(2.8, 2.6), alt=ALT)
def polar_element(c):
    c.axes(0, 2.7, 0, 2.7, xticks=(1, 2), yticks=(1, 2))
    for r in RS:
        c.arc((0, 0), r, 0, 90, color="light", width=0.6)
    for k in range(1, 6):
        t = k * DT
        c.segment((0, 0), (2.6 * math.cos(t), 2.6 * math.sin(t)), color="light", width=0.6)
    c.region(cell(R1, T0), k=0.75, edge="accent", width=0.5)
    c.region(cell(R0, T0), k=0.45, edge="accent", width=0.8)
    p = (R0 * math.cos(T0), R0 * math.sin(T0))
    q = ((R0 + DR) * math.cos(T0), (R0 + DR) * math.sin(T0))
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), r"\Delta r", pos="below right", size="small")
    m = (R0 + DR) * math.cos(T0 + DT / 2), (R0 + DR) * math.sin(T0 + DT / 2)
    c.label(m, r"r\,\Delta\theta", pos="above right", size="small")
    c.label((0.75 * math.cos(T0 + DT / 2), 0.75 * math.sin(T0 + DT / 2)), r"\Delta\theta", pos=-60, size="small",
            color="muted")
