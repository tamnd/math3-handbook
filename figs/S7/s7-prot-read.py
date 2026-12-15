"""S7, Chapter 2, fig:prot-read. Reading a protractor. (a) The angle has one arm along the base line to the right
and the other arm at 50 degrees: the inner ring starts at 0 on the right arm, so the angle is 50 degrees, not 130.
(b) The angle has one arm along the base line to the left and the other at 35 degrees from it: the outer ring
starts at 0 on the left arm, so the angle is 35 degrees, not 145.

Method: the second arm of (a) is in the direction 50, and the second arm of (b) in the direction 180 - 35 = 145;
reading() gives the two numbers of the rings there, and asserts check them against the caption.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, kid, polar, protractor, reading  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = 2.6
CA, CB = (0.0, 0.0), (7.4, 0.0)
DA, DB = 50, 180 - 35
assert reading(DA) == (130, 50) and reading(DB) == (35, 145)


@figure("s7-prot-read", size=(FULL, 2.2), alt="Two protractors. In (a) the angle opens from the right arm and reads 50 on the inner ring. In (b) the angle opens from the left arm and reads 35 on the outer ring.")
def prot_read(c):
    kid(c)
    for cc, d, first, value, ring in ((CA, DA, 0, 50, 0.66), (CB, DB, 180, 35, 0.83)):
        arm(c, cc, first, R + 0.6, color="accent", width=1.4)
        arm(c, cc, d, R + 0.6, color="accent", width=1.4)
        protractor(c, cc, R, every=10, size="scriptsize", opacity=0.8)
        c.circle(polar(cc, ring * R, d), 0.24, color="accent", width=1.0)
    c.text((CA[0], -0.6), "(a) read the inner ring: 50°", size="normalsize")
    c.text((CB[0], -0.6), "(b) read the outer ring: 35°", size="normalsize")
