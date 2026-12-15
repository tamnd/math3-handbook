"""S12, Chapter 6, fig:simf-enlarge-def. The enlargement with the centre O and the scale factor 2. Each corner of
the triangle ABC goes along the ray from O to twice its distance from O: OA' = 2 OA, and so on.

Method: the images come from the rule P' = O + 2 (P - O). The code checks OA' = 2 OA for each corner, that each
side of the image is parallel to its side and twice as long, and that the area is 4 times as large.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, START, P, area, dist, enlarge, parallel  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = P(0, 0)
K = 2
TRI = [P(1.6, 0.3), P(2.7, 0.5), P(1.9, 1.3)]
IMG = [enlarge(p, O, K) for p in TRI]
for p, q in zip(TRI, IMG):
    assert abs(dist(O, q) - K * dist(O, p)) < 1e-9
for i in range(3):
    p, q, p1, q1 = TRI[i], TRI[(i + 1) % 3], IMG[i], IMG[(i + 1) % 3]
    assert parallel(p, q, p1, q1) and abs(dist(p1, q1) - K * dist(p, q)) < 1e-9
assert abs(area(IMG) - K * K * area(TRI)) < 1e-9


@figure("s12-simf-enlarge-def", size=(WIDE, 2.2), alt="A point O on the left and a small triangle A B C. Dashed rays go from O through each corner. On each ray the image A prime, B prime or C prime is twice as far from O, and the image triangle is twice as large.")
def simf_enlarge_def(a):
    for p, q in zip(TRI, IMG):
        a.segment(O, O + 1.08 * (q - O), color="muted", dash="dashed", width=0.5)
    a.polygon(TRI, fill=START, color="ink", width=LINE)
    a.polygon(IMG, fill=IMAGE, color="accent", width=LINE)
    a.point(O, "O", pos="left")
    for p, s, pos in zip(TRI, ("A", "B", "C"), ("below", "below", "above left")):
        a.point(p, s, pos=pos)
    for p, s, pos in zip(IMG, ("A'", "B'", "C'"), ("below", "below right", "above left")):
        a.point(p, s, pos=pos)
