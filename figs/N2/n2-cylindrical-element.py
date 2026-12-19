"""N2, Chapter 11, fig:cov-cylindrical-element.

A small cylindrical box: r in [1.2, 1.7], theta in [45, 80] degrees, z in [0.8, 1.4]. Its sides are dr along the
ray, about r dtheta along the circle, and dz up.

The method: the program computes the exact volume ((r + dr)^2 - r^2)/2 dtheta dz and checks that it is close to
r dr dtheta dz, within the factor (r + dr/2)/r.
"""

import math

import numpy as np

from mhb.figlib import figure

R0, DR = 1.2, 0.5
T0, T1 = math.radians(45), math.radians(80)
Z0, Z1 = 0.8, 1.4
VOL = ((R0 + DR) ** 2 - R0 ** 2) / 2 * (T1 - T0) * (Z1 - Z0)
assert abs(VOL / (R0 * DR * (T1 - T0) * (Z1 - Z0)) - (R0 + DR / 2) / R0) < 1e-12
A = np.linspace(T0, T1, 16)


def arc(r, z):
    return [(r * math.cos(t), r * math.sin(t), z) for t in A]


ALT = ("Three axes x, y, z. A small solid shaped like a piece of a thick pipe floats above the x, y plane: it lies "
       "between two cylinders about the z-axis, between two half planes through the z-axis, and between two "
       "horizontal planes. Its three edges at one corner are labelled delta r, r delta theta and delta z. Faint "
       "lines drop from it to its shadow in the x, y plane, a polar rectangle.")


@figure("n2-cylindrical-element", size=(3.0, 2.6), view=(30, 22), alt=ALT)
def cyl_element(c):
    c.axes3((2.2, 2.2, 1.9))
    for z in (Z0, Z1):
        c.polygon3(arc(R0, z) + arc(R0 + DR, z)[::-1], k=0.75, edge="accent")
    c.polygon3(arc(R0 + DR, Z0) + arc(R0 + DR, Z1)[::-1], k=0.6, edge="accent")
    for t in (T0, T1):
        e = (math.cos(t), math.sin(t))
        c.polygon3([(R0 * e[0], R0 * e[1], Z0), ((R0 + DR) * e[0], (R0 + DR) * e[1], Z0),
                    ((R0 + DR) * e[0], (R0 + DR) * e[1], Z1), (R0 * e[0], R0 * e[1], Z1)], k=0.7, edge="accent")
    c.path(arc(R0, 0) + arc(R0 + DR, 0)[::-1] + [arc(R0, 0)[0]], color="light", width=0.5)
    for r in (R0, R0 + DR):
        for t in (T0, T1):
            c.segment3((r * math.cos(t), r * math.sin(t), 0), (r * math.cos(t), r * math.sin(t), Z0),
                       color="light", width=0.4, dash="dashed")
    e0, e1 = (math.cos(T0), math.sin(T0)), (math.cos(T1), math.sin(T1))
    c.label(((R0 + DR / 2) * e0[0], (R0 + DR / 2) * e0[1], Z1), r"\Delta r", pos="left", size="small", gap=6)
    tm = (T0 + T1) / 2
    c.label(((R0 + DR) * math.cos(tm), (R0 + DR) * math.sin(tm), Z0), r"r\,\Delta\theta", pos="below right",
            size="small")
    c.label(((R0 + DR) * e1[0], (R0 + DR) * e1[1], (Z0 + Z1) / 2), r"\Delta z", pos="right", size="small")
