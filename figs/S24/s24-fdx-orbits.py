"""S24, Chapter 5, fig:fdx-orbits (05-fdx-orbits.md).

Halley's comet and four planets, to scale, in astronomical units. The Sun S is at the origin, a focus of every
orbit. The comet has a = 17.8 and e = 0.967, so its nearest distance is a(1 - e) = 0.59 and its farthest a(1 + e) = 35.
The planets Earth, Jupiter, Saturn and Neptune have nearly circular orbits of the radii 1, 5.2, 9.5 and 30.1.
"""
import math

from mhb.figlib import WIDE, figure

a, e = 17.8, 0.967
c0 = a * e
b = a * math.sqrt(1 - e * e)
assert abs(a * (1 - e) - 0.587) < 1e-3 and abs(a * (1 + e) - 35.01) < 1e-2
RS = (1.0, 5.2, 9.5, 30.1)

ALT = ("The Sun at the centre of four circles of radii 1, 5.2, 9.5 and 30.1, the orbits of Earth, Jupiter, Saturn "
       "and Neptune. A long thin ellipse, the orbit of Halley's comet, passes just inside the Earth's orbit near the "
       "Sun and stretches out to the left beyond the orbit of Neptune, 35 units from the Sun.")


@figure("s24-fdx-orbits", size=(WIDE, 3.0), aspect="equal", alt=ALT)
def orbits(cv):
    for r in RS:
        cv.circle((0, 0), r, color="muted", width=0.6)
    cv.curve([(-c0 + a * math.cos(s / 200 * 2 * math.pi), b * math.sin(s / 200 * 2 * math.pi)) for s in range(201)])
    cv.point((0, 0), color="ink", r=2.0)
    cv.label((0, 0), "S", pos="below right", size="footnotesize")
    cv.label((0, 30.1), "Neptune", pos="above", size="footnotesize", math=False)
    cv.label((0, 9.5), "Saturn", pos="above", size="footnotesize", math=False)
    cv.label((-35.0, 0), "Halley", pos="left", size="footnotesize", math=False)
