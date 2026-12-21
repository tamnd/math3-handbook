"""G2, Chapter 11, fig:pdh-inversion. Inversion in the unit circle.

The point P and its image P' = 1/conj(P) lie on one ray from O with OP . OP' = 1. The line Re z = 1/2 goes to the
circle |z - 1| = 1 through O, and the circle with the centre 1.6 i and the radius 0.3 goes to a circle inside the
unit circle. The program maps sample points with the formula of Section 11.1 and checks that the images lie on the
circles it draws.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure
from hypkit import centre_radius, invert, triple

UNIT = triple(0, 1)
P = 0.62 * cmath.exp(1j * math.radians(205))
P1 = invert(UNIT, P)
assert abs(abs(P) * abs(P1) - 1) < 1e-12 and abs(cmath.phase(P1) - cmath.phase(P)) < 1e-12

# the line Re z = 1/2 and its image |z - 1| = 1
LINE = [0.5 + 1j * y for y in np.linspace(-1.35, 1.35, 50)]
for z in LINE:
    assert abs(abs(invert(UNIT, z) - 1) - 1) < 1e-12

# the circle about 1.6 i of radius 0.3 and its image
SMALL = (1.6j, 0.3)
w = [invert(UNIT, SMALL[0] + SMALL[1] * cmath.exp(1j * t)) for t in np.linspace(0, 2 * math.pi, 90)]
top, bottom = invert(UNIT, 1.3j), invert(UNIT, 1.9j)
IMC, IMR = (top + bottom) / 2, abs(top - bottom) / 2
for z in w:
    assert abs(abs(z - IMC) - IMR) < 1e-12
    assert abs(z) < 1

ALT = ("A unit circle with the centre O. A point P inside it and a point P' outside lie on one ray from O. A vertical "
       "line, in colour, crosses the circle; its image is a dashed circle in colour through O and the point 2. A small "
       "circle above the unit circle has a small dashed image circle inside it, near the top.")


@figure("g2-pdh-inversion", size=(3.2, 3.0), alt=ALT)
def inversion(c):
    c.circle((0, 0), 1.0, color="ink", width=0.9)
    c.segment((LINE[0].real, LINE[0].imag), (LINE[-1].real, LINE[-1].imag), color="accent", width=1.1)
    c.circle((1, 0), 1.0, color="accent", width=1.1, dash="dashed")
    c.circle((0, 1.6), 0.3, color="ink", width=0.8)
    c.circle((IMC.real, IMC.imag), IMR, color="ink", width=0.8, dash="dashed")
    c.helper((0, 0), (P1.real, P1.imag))
    c.point((0, 0), "O", pos="below left", halo=True)
    c.point((P.real, P.imag), "P", pos="above left")
    c.point((P1.real, P1.imag), "P'", pos="left")
    c.point((2, 0), "2", pos="right")
    c.label((0.5, 1.35), r"\operatorname{Re} z = 1/2", pos="right", size="footnotesize")
