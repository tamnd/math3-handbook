"""G2, Chapter 11, fig:pdh-orthogonal. Circles orthogonal to the unit circle C.

The circle about O_1 = 1.5 e^{i 15 deg} with r_1^2 = |O_1|^2 - 1 meets C at T, where the radii OT and O_1 T are
perpendicular. The circle in colour passes through P and P' = 1/conj(P); a third circle has its centre below. The
program checks the right angle at T, that each circle satisfies |O_k|^2 = 1 + r_k^2, and that the inversion in C maps
sample points of each circle back onto it.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure
from hypkit import invert, triple

UNIT = triple(0, 1)


def orth(o):
    """The circle with the centre o orthogonal to the unit circle."""
    return o, math.sqrt(abs(o) ** 2 - 1)


O1, R1 = orth(1.5 * cmath.exp(1j * math.radians(15)))
T = cmath.exp(1j * (cmath.phase(O1) + math.atan2(R1, 1)))  # a meeting point
assert abs(abs(T - O1) - R1) < 1e-12
assert abs((T.conjugate() * (T - O1)).real) < 1e-12  # OT is perpendicular to O_1 T

P = 0.55 * cmath.exp(1j * math.radians(140))
P1 = invert(UNIT, P)
u = P / abs(P)
O2 = (P + P1) / 2 + 0.45j * u  # on the perpendicular bisector of P P'
R2 = abs(P - O2)
assert abs(abs(P1 - O2) - R2) < 1e-12 and abs(abs(O2) ** 2 - 1 - R2 ** 2) < 1e-12

O3, R3 = orth(1.25 * cmath.exp(1j * math.radians(250)))
for o, r in ((O1, R1), (O2, R2), (O3, R3)):
    for t in np.linspace(0, 2 * math.pi, 40):
        w = invert(UNIT, o + r * cmath.exp(1j * t))
        assert abs(abs(w - o) - r) < 1e-9


def pt(z):
    return (z.real, z.imag)


ALT = ("A unit circle C with the centre O and three other circles, each crossing C at right angles. For the circle on "
       "the right with the centre O_1, the radii from O and from O_1 to a meeting point T are drawn, with a right angle "
       "at T. The circle on the upper left, in colour, passes through a point P inside C and its image P' outside.")


@figure("g2-pdh-orthogonal", size=(3.2, 3.0), alt=ALT)
def orthogonal(c):
    c.circle((0, 0), 1.0, color="ink", width=1.0)
    c.circle(pt(O1), R1, color="ink", width=0.8)
    c.circle(pt(O2), R2, color="accent", width=1.1)
    c.circle(pt(O3), R3, color="ink", width=0.8)
    c.segment((0, 0), pt(T), color="muted", width=0.6)
    c.segment(pt(O1), pt(T), color="muted", width=0.6)
    c.right_angle(pt(T), (0, 0), pt(O1))
    c.point((0, 0), "O", pos="below")
    c.point(pt(O1), "O_1", pos="right")
    c.point(pt(T), "T", pos="above")
    c.point(pt(P), "P", pos="right")
    c.point(pt(P1), "P'", pos="left")
    c.label((0.72, -0.72), "C", pos="below right")
