"""S7, Chapter 2, fig:prot-reflex. (a) Two arms make two angles: the small one of 60 degrees inside and the large
one outside, 360 - 60 = 300 degrees. (b) To draw an angle of 250 degrees, draw 360 - 250 = 110 degrees and mark
the large angle outside.

Method: the arms of (a) are at 0 and 60, of (b) at 0 and 110; the large arc goes counterclockwise from the second
arm back to the first, and asserts check the two sums of 360.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, deg, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

VA, VB, L = (0.0, 0.0), (6.0, 0.0), 2.2
assert 360 - 60 == 300 and 360 - 250 == 110


@figure("s7-prot-reflex", size=(FULL, 1.9), alt="Two angles. In (a) the arms make 60 degrees inside and 300 degrees outside. In (b) an angle of 250 degrees is drawn by marking 110 degrees inside.")
def prot_reflex(c):
    kid(c)
    for v, small, big in ((VA, 60, 300), (VB, 110, 250)):
        arm(c, v, 0, L)
        arm(c, v, small, L)
        c.point(v, r=1.5)
        c.angle(v, polar(v, 1, 0), polar(v, 1, small), label=deg(small), r=14, color="muted")
        c.angle(v, polar(v, 1, small), polar(v, 1, 0), label=deg(big), r=22, color="accent")
    c.text((VA[0], -1.35), "(a) 60° inside, 300° outside", size="normalsize")
    c.text((VB[0], -1.35), "(b) draw 110° to get 250°", size="normalsize")
