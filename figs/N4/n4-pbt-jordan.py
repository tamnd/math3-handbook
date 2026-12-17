"""N4, Chapter 12, fig:pbt-jordan. The closed curve of the proof of thm:pbt-monotone, for the van der Pol system with
mu = 0.3 and the transversal on the positive x axis.

The orbit from (0.3, 0) crosses the axis at q1, q2, q3 (the first, second and third return of pbtkit.crossings). The
arc from q1 to q2 and the segment [q1, q2] bound the shaded inside E; the program checks that the origin is inside
(by the winding number of the closed polygon), that the field (0, -x) on the segment points down, out of E, and that
the orbit from q2 to q3 stays outside E (each sampled point has winding number 0).
"""

import math

import numpy as np
from n4kit import draw_orbit, frame
from pbtkit import crossings, vdp

from mhb.figlib import WIDE, figure, style

F = vdp(0.3)
QS, ORB = crossings(F, (0, 0), (1, 0), 0.3, 0.004, 3)
Q1, Q2, Q3 = QS[1:4]
I1 = int(np.argmin(np.abs(ORB[:, 0] - Q1) + np.abs(ORB[:, 1])))
I2 = int(np.argmin(np.abs(ORB[:, 0] - Q2) + np.abs(ORB[:, 1])))
ARC = ORB[I1:I2 + 1]
AFTER = ORB[I2:]


def winding(poly, p):
    d = poly - p
    ang = np.arctan2(d[:, 1], d[:, 0])
    turn = np.diff(np.concatenate([ang, ang[:1]]))
    return round(float(np.sum((turn + math.pi) % (2 * math.pi) - math.pi)) / (2 * math.pi))


assert winding(ARC, np.zeros(2)) == -1
assert all(F(np.array([s, 0.0]))[1] < 0 for s in np.linspace(Q1, Q2, 20))
assert all(winding(ARC, p) == 0 for p in AFTER[5::25])
assert Q1 < Q2 < Q3

ALT = ("A loop drawn in dark ink starts on the positive horizontal axis, runs clockwise once around the origin and "
       "returns to the axis further out; an accent segment of the axis closes it, and the inside is shaded. A grey "
       "orbit continues from the second point around the outside of the loop and meets the axis a third time, "
       "further out again. The three points are labelled q1, q2 and q3.")


@figure("n4-pbt-jordan", size=(WIDE, 2.6), alt=ALT)
def jordan(c):
    box = (-2.3, 2.3, -2.3, 2.3)
    pts = [tuple(map(float, p)) for p in ARC[::4]] + [(float(Q2), 0.0), (float(Q1), 0.0)]
    c.region(pts, color="muted", k=0.88)
    frame(c, *box)
    draw_orbit(c, AFTER[::4], box, at=0.4, color="muted")
    c.path([tuple(map(float, p)) for p in ARC[::4]] + [(float(Q2), 0.0)], color="ink", width=style.CURVE)
    c.segment((Q1, 0), (Q2, 0), color="accent", width=style.CURVE)
    for s in np.linspace(Q1 + 0.1, Q2 - 0.1, 3):
        c.arrow((s, 0.0), (s, -0.25), color="ink", width=style.VECTOR)
    for q, name, pos in ((Q1, "q_1", "above left"), (Q2, "q_2", "above right"), (Q3, "q_3", "above right")):
        c.point((q, 0), name, pos=pos, color="accent", r=1.9)
    c.label((-0.55, 0.45), "E", size="footnotesize", halo=True)
    c.label((-1.9, 1.9), "D", size="footnotesize", halo=True)
    c.point((0, 0), color="ink", r=1.6)
