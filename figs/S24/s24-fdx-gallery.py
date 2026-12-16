"""S24, Chapter 5, fig:fdx-gallery (05-fdx-orbits.md).

A whispering gallery: the ellipse x^2/25 + y^2/9 = 1 with the foci (+-4, 0). Sound from F1 bounces off the wall at
six points and every path reaches F2. All the paths have the same length 2a = 10, so the sound arrives at once.
"""
import math

from mhb.figlib import WIDE, figure

a, b, c0 = 5.0, 3.0, 4.0
TS = (0.5, 1.3, 2.1, 3.6, 4.4, 5.4)
for t in TS:
    P = (a * math.cos(t), b * math.sin(t))
    assert abs(math.dist(P, (-c0, 0)) + math.dist(P, (c0, 0)) - 2 * a) < 1e-12

ALT = ("An elliptical room, the ellipse with the foci F1 at (-4, 0) and F2 at (4, 0). Six straight paths leave F1, "
       "hit the wall at points spread around the ellipse, and each turns at the wall and goes to F2.")


@figure("s24-fdx-gallery", size=(WIDE, 2.3), aspect="equal", alt=ALT)
def gallery(cv):
    cv.curve([(a * math.cos(s / 60 * math.pi), b * math.sin(s / 60 * math.pi)) for s in range(121)], width=2.0)
    for t in TS:
        P = (a * math.cos(t), b * math.sin(t))
        cv.segment((-c0, 0), P, color="muted")
        cv.arrow(P, (c0, 0), color="muted")
    cv.point((-c0, 0), "F_1", pos="left", color="accent")
    cv.point((c0, 0), "F_2", pos="right", color="accent")
