"""S7, Chapter 2, fig:prot-opening. The opening story: (a) angle A has long arms and a small turn of 35 degrees;
(b) angle B has short arms and a larger turn of 60 degrees; (c) B laid on A with the same vertex and one arm on the
other: the second arm of B lies outside A, so B is the larger angle.

Method: the arms come from polar() in s7_prot; the asserts check that A has the longer arms and the smaller turn,
the two facts that the story sets against each other.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import LIGHT, SHADE, arm, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A_DEG, A_LEN = 35, 4.0
B_DEG, B_LEN = 60, 2.0
assert A_LEN > B_LEN and A_DEG < B_DEG
VA, VB, VC = (0.0, 0.0), (5.4, 0.0), (9.4, 0.0)


def wedge(c, v, deg, r, fill):
    c.polygon([v] + [polar(v, r, t) for t in range(0, deg + 1, 3)] + [polar(v, r, deg)], fill=fill, color=None)


@figure("s7-prot-opening", size=(FULL, 1.9), alt="Angle A with long arms and a small opening, angle B with short arms and a wide opening, and B laid on A: the arm of B lies outside A.")
def prot_opening(c):
    kid(c)
    wedge(c, VA, A_DEG, 0.9, LIGHT)
    arm(c, VA, 0, A_LEN)
    arm(c, VA, A_DEG, A_LEN)
    c.text((1.9, -0.45), "(a) angle A", size="normalsize")
    wedge(c, VB, B_DEG, 0.9, SHADE)
    arm(c, VB, 0, B_LEN)
    arm(c, VB, B_DEG, B_LEN)
    c.text((VB[0] + 1.0, -0.45), "(b) angle B", size="normalsize")
    wedge(c, VC, B_DEG, 0.9, SHADE)
    wedge(c, VC, A_DEG, 0.9, LIGHT)
    arm(c, VC, 0, A_LEN)
    arm(c, VC, A_DEG, A_LEN)
    arm(c, VC, B_DEG, B_LEN, color="accent")
    c.text((VC[0] + 1.9, -0.45), "(c) B on A", size="normalsize")
