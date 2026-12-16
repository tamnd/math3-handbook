"""G2, Chapter 1, fig:hax-sas. Side, angle, side.

The triangles ABC and DEF have AB congruent to DE (one stroke), AC congruent to DF (two strokes) and the angle at A
congruent to the angle at D. DEF is ABC turned by 25 degrees and moved. The program checks the three equal parts.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B, C = np.array([0.0, 0.0]), np.array([2.2, 0.0]), np.array([0.6, 1.3])
th = math.radians(25)
R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
shift = np.array([3.6, -0.3])
D, E, F = (R @ p + shift for p in (A, B, C))


def ang(v, p, q):
    u, w = p - v, q - v
    return math.acos(u @ w / (np.linalg.norm(u) * np.linalg.norm(w)))


assert abs(np.linalg.norm(B - A) - np.linalg.norm(E - D)) < 1e-12
assert abs(np.linalg.norm(C - A) - np.linalg.norm(F - D)) < 1e-12
assert abs(ang(A, B, C) - ang(D, E, F)) < 1e-12

ALT = ("Two triangles ABC and DEF of the same shape, the second turned and moved. Strokes mark AB and DE as equal, "
       "double strokes mark AC and DF as equal, and arcs mark the angles at A and at D as equal.")


@figure("g2-hax-sas", size=(FULL, 1.9), alt=ALT)
def sas(c):
    for (p, q, r), names, pos in (((A, B, C), "ABC", ("below left", "below right", "above")),
                                  ((D, E, F), "DEF", ("below left", "right", "above"))):
        c.polygon([p, q, r], width=1.0)
        c.region([p, q, r], color="accent")
        c.equal_marks(p, q, 1)
        c.equal_marks(p, r, 2)
        c.angle(p, q, r, r=16, color="accent", fill=True)
        for pt, name, ps in zip((p, q, r), names, pos):
            c.point(pt, name, pos=ps)
