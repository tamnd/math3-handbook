"""N6, Chapter 12, fig:rmk-haar-circle. Arcs of equal length on the circle group.

The circle group is T = {z : |z| = 1}, with complex multiplication. The arc A runs from angle 20 to 70 degrees, and g
= e^(i 110 deg) turns it to the arc gA from 130 to 180 degrees. Both arcs have length 5 pi/18, about 0.873. Arc
length is a Haar measure of T. The figure draws the unit circle, the two arcs thick, the point g on the circle and an
arrow along the circle from A to gA.

The program checks that the end points of gA are g times those of A, to 1e-12, and the length of the arcs.
"""

import cmath
import math

from mhb.figlib import HALF, figure

A0, A1, TURN = 20.0, 70.0, 110.0
G = cmath.exp(1j * math.radians(TURN))
for d in (A0, A1):
    z = G * cmath.exp(1j * math.radians(d))
    assert abs(z - cmath.exp(1j * math.radians(d + TURN))) < 1e-12
assert abs(math.radians(A1 - A0) - 5 * math.pi / 18) < 1e-12

ALT = ("A unit circle with two thick arcs of the same length. The arc A lies in the first quarter, and the arc gA, "
       "its turn by the angle of the point g, lies in the second quarter, to the left of A and lower. A curved arrow "
       "goes from A to gA.")


@figure("n6-rmk-haar-circle", size=(HALF, 1.9), aspect="equal", alt=ALT)
def circle(a):
    a.segment((-1.25, 0), (1.25, 0), color="muted", width=0.4)
    a.segment((0, -1.25), (0, 1.25), color="muted", width=0.4)
    a.circle((0, 0), 1.0, color="ink", width=0.6)
    a.arc((0, 0), 1.0, A0, A1, color="accent", width=2.4)
    a.arc((0, 0), 1.0, A0 + TURN, A1 + TURN, color="accent", width=2.4)
    a.arc((0, 0), 0.72, 50, 150, color="ink", width=0.6, arrow="->")
    m = math.radians((A0 + A1) / 2)
    a.label((math.cos(m), math.sin(m)), "A", pos="above right", size="footnotesize")
    m2 = math.radians((A0 + A1) / 2 + TURN)
    a.label((math.cos(m2), math.sin(m2)), "gA", pos="above left", size="footnotesize")
    a.point((math.cos(math.radians(TURN)), math.sin(math.radians(TURN))), color="ink", r=1.6)
    a.label((math.cos(math.radians(TURN)), math.sin(math.radians(TURN))), "g", pos="above right",
            size="footnotesize")
    a.point((1, 0), color="ink", r=1.6)
    a.label((1, 0), "1", pos="below right", size="footnotesize")
