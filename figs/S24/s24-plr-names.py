"""S24, Chapter 7, fig:plr-names (02-plr-negative-radius.md).

The point P = (1, sqrt 3) and two of its names. (2, pi/3): 2 forward along the ray at pi/3. (-2, 4 pi/3): face along
the dashed ray at 4 pi/3 and walk 2 backwards through O, which lands at P again.
"""
import math

from mhb.figlib import figure

P = (1.0, math.sqrt(3))
Q = (2 * math.cos(4 * math.pi / 3), 2 * math.sin(4 * math.pi / 3))
assert abs(-2 * math.cos(4 * math.pi / 3) - P[0]) < 1e-12 and abs(-2 * math.sin(4 * math.pi / 3) - P[1]) < 1e-12

ALT = ("Axes with the pole O. A segment of length 2 from O to the point P in the first quadrant, at the angle pi/3, "
       "marked by a small arc. A dashed ray from O into the third quadrant at the angle 4 pi/3, marked by a larger "
       "arc. P is on the opposite side of O from the dashed ray, at the same distance 2.")


@figure("s24-plr-names", size=(2.6, 2.6), aspect="equal", alt=ALT)
def names(c):
    c.axes(-2.0, 2.0, -2.0, 2.0, xticks=(), yticks=(), zero="")
    c.helper((0, 0), (1.15 * Q[0], 1.15 * Q[1]))
    c.label(Q, r"\theta = \frac{4\pi}{3}", pos="left", size="footnotesize")
    c.arrow((0, 0), P, color="accent", width=1.2)
    c.angle((0, 0), (1, 0), P, r=15)
    c.label((0, 0), r"\frac{\pi}{3}", pos=28, gap=25)   # outside the outer arc of 4 pi / 3
    c.angle((0, 0), (1, 0), Q, r=22, color="muted")
    c.point((0, 0), "O", pos="below right")
    c.point(P, "P", pos="right", color="accent")
