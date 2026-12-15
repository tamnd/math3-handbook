"""S7, Chapter 2, fig:prot-practice-missing. Four drawings with an unknown angle, for the exercises. (a) On a
straight line: 115 degrees and x. (b) Around a point: a right angle, 150 degrees and y. (c) In a triangle: 35 and 85
degrees and z. (d) Two crossing lines: 72 degrees and the opposite angle w.

Method: each drawing is made with the true size of its unknown angle (65, 120, 60 and 72), which asserts check, so
a protractor on the page gives the same answer as the computation.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import apex, arm, deg, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L = 1.4
VA, VB, VD = (0.0, 0.0), (4.0, 0.3), (12.8, 0.3)
X = 180 - 115
Y = 360 - 90 - 150
TA, TB = (6.6, -0.9), (9.8, -0.9)
TC = apex(TA, TB, 35, 85)
Z = 180 - 35 - 85
assert (X, Y, Z) == (65, 120, 60)
W = 72


@figure("s7-prot-practice-missing", size=(FULL, 1.5), alt="Four drawings, each with an unknown angle: on a straight line, around a point, in a triangle and at two crossing lines.")
def prot_practice_missing(c):
    kid(c)
    c.segment(polar(VA, L, 180), polar(VA, L, 0), width=1.0)
    arm(c, VA, X, L)
    c.angle(VA, polar(VA, 1, 0), polar(VA, 1, X), label="x", r=13, color="accent")
    c.angle(VA, polar(VA, 1, X), polar(VA, 1, 180), label=deg(115), r=16)
    c.text((VA[0], -0.9), "(a)", size="normalsize")
    for d in (0, 90, 240):
        arm(c, VB, d, L)
    c.right_angle(VB, polar(VB, 1, 0), polar(VB, 1, 90), s=6)
    c.angle(VB, polar(VB, 1, 90), polar(VB, 1, 240), label=deg(150), r=13)
    c.angle(VB, polar(VB, 1, 240), polar(VB, 1, 360), label="y", r=13, color="accent")
    c.text((VB[0], -0.9 - 0.3), "(b)", size="normalsize")
    c.polygon([TA, TB, TC], width=1.0)
    c.angle(TA, TB, TC, label=deg(35), r=16)
    c.angle(TB, TC, TA, label=deg(85), r=13)
    c.angle(TC, TA, TB, label="z", r=12, color="accent")
    c.text(((TA[0] + TB[0]) / 2, -1.2), "(c)", size="normalsize")
    for d in (0, W, 180, 180 + W):
        arm(c, VD, d, L)
    c.angle(VD, polar(VD, 1, 0), polar(VD, 1, W), label=deg(W), r=13)
    c.angle(VD, polar(VD, 1, 180), polar(VD, 1, 180 + W), label="w", r=13, color="accent")
    c.text((VD[0], -0.9 - 0.3), "(d)", size="normalsize")
