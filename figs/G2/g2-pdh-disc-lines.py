"""G2, Chapter 11, fig:pdh-disc-lines. Lines of the disc, and the parallels through a point.

The line l (accent) has the ends e^{+-i 55 deg}. Through P = -0.25 + 0.15 i pass the two limiting parallels, the lines
through P and an end of l, and three lines whose ends both lie outside the arc of the unit circle cut off by l, so
they do not meet l. The program checks that each drawn line passes through P, meets the unit circle at right angles,
and has its ends where the colours say.
"""

import cmath
import math

from mhb.figlib import figure
from hypkit import disc_line, geodesic, value, xy

ENDS = [cmath.exp(1j * math.radians(a)) for a in (-55, 55)]
P = -0.25 + 0.15j
ELL = disc_line(ENDS[0], ENDS[1])


def ends_of(pts):
    return [math.degrees(cmath.phase(pts[0])) % 360, math.degrees(cmath.phase(pts[-1])) % 360]


LIMIT = [disc_line(P, e) for e in ENDS]
MISS = [disc_line(P, cmath.exp(1j * math.radians(a))) for a in (80, 100, 120)]
for pts in LIMIT + MISS:
    A, B, C = geodesic(pts[0], pts[len(pts) // 2])
    assert abs(A - C) < 1e-9 * max(1, abs(B))
    assert abs(value((A, B, C), P)) < 1e-9 * max(1, abs(B))
    assert all(abs(abs(e) - 1) < 1e-9 for e in (pts[0], pts[-1]))
for pts in LIMIT:
    assert min(abs(pts[0] - e) for e in ENDS) < 1e-9 or min(abs(pts[-1] - e) for e in ENDS) < 1e-9
for pts in MISS:
    assert all(55 < a < 305 for a in ends_of(pts))  # both ends off the arc of l, so no meeting

ALT = ("The unit disc. A line l, in colour, is an arc near the right side of the circle. A point P left of the centre. "
       "Two arcs through P end at the two ends of l on the circle: the limiting parallels. Three more arcs through P "
       "cross the disc between them without meeting l.")


@figure("g2-pdh-disc-lines", size=(2.7, 2.7), alt=ALT)
def disc_lines(c):
    c.circle((0, 0), 1.0, color="ink", width=0.9)
    c.curve(xy(ELL), width=1.2)
    for pts in LIMIT:
        c.path(xy(pts), color="ink", width=0.9)
    for pts in MISS:
        c.path(xy(pts), color="muted", width=0.7)
    c.point((P.real, P.imag), "P", pos=-12, halo=True)
    mid = ELL[len(ELL) // 2]
    c.label((mid.real, mid.imag), r"\ell", pos="left")
    for e in ENDS:
        c.point((e.real, e.imag))
