"""S12, Chapter 6, fig:simf-chain. Two similar triangles. The enlargement with the centre O and the scale factor
1.5 takes ABC to the dashed triangle, and a quarter turn then puts it on DEF.

Method: the dashed triangle is O + 1.5 (X - O), and DEF is its quarter turn about its centre G,
counterclockwise, slid to the right. The code checks that each side of DEF is 1.5 times the matching side of ABC.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, MIDDLE, START, P, dist, enlarge  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = P(0, 0)
K = 1.5
TRI = [P(0.6, 0.3), P(1.8, 0.3), P(0.9, 1.1)]
MID = [enlarge(x, O, K) for x in TRI]


def quarter(x, c):
    d = x - c
    return c + P(-d[1], d[0])


G = sum(MID) / 3
DEF = [quarter(x, G) + P(2.6, 0.2) for x in MID]
for i in range(3):
    j = (i + 1) % 3
    assert abs(dist(DEF[i], DEF[j]) - K * dist(TRI[i], TRI[j])) < 1e-9


@figure("s12-simf-chain", size=(WIDE, 2.0), alt="A small triangle A B C, its enlargement from a point O with the scale factor 1.5 drawn dashed, and on the right a triangle D E F that is the dashed triangle after a quarter turn. D E F has the same shape as A B C and is one and a half times as large.")
def simf_chain(a):
    for x in MID:
        a.segment(O, x, color="muted", dash="dashed", width=0.5)
    a.polygon(MID, fill=MIDDLE, color="muted", width=LINE, dash="dashed")
    a.polygon(TRI, fill=START, color="ink", width=LINE)
    a.polygon(DEF, fill=IMAGE, color="accent", width=LINE)
    a.point(O, "O", pos="left")
    for p, s, pos in zip(TRI, ("A", "B", "C"), ("above left", "below", "above")):
        a.point(p, s, pos=pos)
    for p, s, pos in zip(DEF, ("D", "E", "F"), ("below right", "above right", "left")):
        a.point(p, s, pos=pos)
    a.arrow(G + P(0.55, 0), G + P(1.6, 0), color="muted")
