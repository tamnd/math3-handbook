"""S7, Chapter 2, fig:prot-draw-steps. Three steps to draw an angle of 65 degrees. (1) Draw one arm with a ruler and
mark its end V, the vertex. (2) Put the centre mark on V and the base line on the arm; find 0 on the arm and count
up that ring to 65, and make a dot. (3) Take the protractor away and join V to the dot. Mark the angle 65.

Method: the arm runs to the right from V, so the inner ring counts from it; the dot is at the direction 65 where
reading() gives 65 on the inner ring, which an assert checks.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, kid, polar, protractor, reading  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R, D = 1.9, 65
V1, V2, V3 = (-0.3, 0.0), (3.6, 0.0), (8.6, 0.0)
assert reading(D)[1] == 65
DOT = polar(V2, R + 0.15, D)


@figure("s7-prot-draw-steps", size=(FULL, 1.8), alt="Three steps to draw an angle of 65 degrees: draw an arm, put the protractor on it and mark 65, then join the vertex to the mark.")
def prot_draw_steps(c):
    kid(c)
    arm(c, V1, 0, 2.6)
    c.point(V1, label="V", pos="below")
    c.text((V1[0] + 1.3, -0.75), "(1) one arm", size="normalsize")
    protractor(c, V2, R, every=20, size="scriptsize")
    arm(c, V2, 0, R + 0.4)
    c.point(DOT, r=2.2, color="accent")
    c.label(V2, "V", pos="below")
    c.text((V2[0], -0.75), "(2) a dot at 65", size="normalsize")
    arm(c, V3, 0, 2.6)
    arm(c, V3, D, 2.4)
    c.point(polar(V3, 2.05, D), r=2.2, color="accent")
    c.angle(V3, polar(V3, 1, 0), polar(V3, 1, D), label=r"65^\circ", r=16, color="accent")
    c.label(V3, "V", pos="below")
    c.text((V3[0] + 1.2, -0.75), "(3) join V to the dot", size="normalsize")
