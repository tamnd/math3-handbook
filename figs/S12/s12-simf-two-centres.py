"""S12, Chapter 6, fig:simf-two-centres. Two enlargements with the same scale factor 2 and different centres. The
enlargement from O takes the triangle PQR to P'Q'R'. The enlargement from the corner P takes it to PQ_1R_1. The
slide along the arrow from P to P' takes PQ_1R_1 onto P'Q'R'.

Method: the rule X' = O + 2 (X - O) and X_1 = P + 2 (X - P). The code checks that X_1 + (P' - P) = X' for each
corner.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, MIDDLE, START, P, enlarge  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = P(-1.4, -0.7)
K = 2
TRI = [P(1.2, 0.2), P(2.0, 0.2), P(1.3, 0.9)]
FROM_O = [enlarge(x, O, K) for x in TRI]
FROM_P = [enlarge(x, TRI[0], K) for x in TRI]
V = FROM_O[0] - TRI[0]
for x1, x2 in zip(FROM_P, FROM_O):
    assert abs(x1 + V - x2).max() < 1e-9


@figure("s12-simf-two-centres", size=(WIDE, 1.8), alt="A small triangle P Q R. Its enlargement from P with the factor 2 shares the corner P. Its enlargement from a point O on the left with the factor 2 is further to the right. An arrow from P to P prime shows the slide that takes the first image onto the second.")
def simf_two_centres(a):
    a.polygon(FROM_P, fill=MIDDLE, color="muted", width=LINE, dash="dashed")
    a.polygon(TRI, fill=START, color="ink", width=LINE)
    a.polygon(FROM_O, fill=IMAGE, color="accent", width=LINE)
    a.arrow(TRI[0], FROM_O[0], color="ink")
    a.point(O, "O", pos="left")
    for p, s, pos in zip(TRI, ("P", "Q", "R"), ("below", "below", "left")):
        a.point(p, s, pos=pos)
    a.point(FROM_P[1], "Q_1", pos="below")
    a.point(FROM_P[2], "R_1", pos="above")
    for p, s, pos in zip(FROM_O, ("P'", "Q'", "R'"), ("below", "below", "above")):
        a.point(p, s, pos=pos)
