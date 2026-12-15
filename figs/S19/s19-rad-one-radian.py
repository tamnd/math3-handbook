"""S19, Chapter 6, fig:rad-one-radian (01-rad-radian.md).

An angle of 1 radian at the centre of a circle with radius r cuts an arc of length r. In degrees it is 180/pi, about
57.3 degrees.
"""
import math

from mhb.figlib import figure

from uci_draw import P

deg = math.degrees(1.0)
assert abs(deg - 57.2958) < 1e-4
r = 1.0
assert abs(r * math.radians(deg) - r) < 1e-12        # the arc has the length of the radius


@figure("s19-rad-one-radian", size=(2.6, 2.2), alt="A circle with the centre O and the radius r. Two radii make an angle of 1 radian at O. The arc between their ends is drawn thick, and it is labelled r, the same as the two radii.")
def one(k):
    k.circle((0, 0), r, color="muted")
    k.segment((0, 0), P(0), color="ink", width=1.1)
    k.segment((0, 0), P(deg), color="ink", width=1.1)
    k.arc((0, 0), r, 0, deg, color="accent", width=1.8)
    k.angle((0, 0), P(0), P(deg), r=16, color="accent")
    k.label(P(deg / 2, 0.36), "1", size="footnotesize", color="accent")
    k.point((0, 0), "O", pos="below left")
    k.label(P(0, 0.5), "r", pos="below")
    k.label(P(deg, 0.5), "r", pos="above left")
    k.label(P(deg / 2, 1.0), "r", pos="above right", color="accent")
