"""S19, Chapter 6, fig:rad-sector (02-rad-arcs.md).

A sector with the radius r and the angle theta (in radians) at the centre. Its arc has the length s = r*theta, and its
area is r^2*theta/2. Drawn with r = 1.6 and theta = 1.1.
"""
import math

from mhb.figlib import figure

from uci_draw import P

r, th = 1.6, 1.1
d = math.degrees(th)
s = r * th
A = r * r * th / 2
assert abs(A - (d / 360) * math.pi * r * r) < 1e-12       # the same as the rule of S7 with degrees
assert abs(s - (d / 360) * 2 * math.pi * r) < 1e-12


@figure("s19-rad-sector", size=(2.4, 2.0), alt="A sector of a circle with the centre O. The two radii have the length r and make the angle theta at O. The arc of the sector is labelled s, and the inside of the sector is shaded and labelled A.")
def sector(k):
    pts = [(0, 0)] + [P(d * i / 40, r) for i in range(41)]
    k.region(pts, color="accent")
    k.segment((0, 0), P(0, r), color="ink", width=1.1)
    k.segment((0, 0), P(d, r), color="ink", width=1.1)
    k.arc((0, 0), r, 0, d, color="accent", width=1.6)
    k.angle((0, 0), P(0), P(d), r=14, color="ink")
    k.label(P(d / 2, 0.36), "\\theta", size="footnotesize")
    k.point((0, 0), "O", pos="below left")
    k.label(P(0, r / 2), "r", pos="below")
    k.label(P(d, r / 2), "r", pos="above left")
    k.label(P(d / 2, r), "s", pos="above right", color="accent")
    k.label(P(d / 2, 0.95), "A")
