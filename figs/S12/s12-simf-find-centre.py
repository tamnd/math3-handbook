"""S12, Chapter 6, fig:simf-find-centre. How to find the centre of an enlargement from a shape and its image: the
lines through A and A', through B and B', and through C and C' meet at one point, the centre O.

Method: the image is the enlargement with the centre (0.4, 1.6) and the scale factor 2.5. The code checks that
the three lines meet at the centre, by the point where two of them meet and the area of a thin triangle.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, START, P, area, enlarge, meet  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = P(0.4, 1.6)
TRI = [P(1.4, 1.0), P(2.2, 1.5), P(1.5, 2.1)]
IMG = [enlarge(p, O, 2.5) for p in TRI]
X = meet(TRI[0], IMG[0], TRI[1], IMG[1])
assert abs(X - O).max() < 1e-9
assert abs(area([O, TRI[2], IMG[2]])) < 1e-9


@figure("s12-simf-find-centre", size=(WIDE, 2.0), alt="A small triangle A B C and a larger triangle A prime B prime C prime of the same shape. Three dashed lines, each through a corner and its image, meet at one point O on the left.")
def simf_find_centre(a):
    for p, q in zip(TRI, IMG):
        a.segment(O - 0.25 * (q - O), O + 1.08 * (q - O), color="muted", dash="dashed", width=0.5)
    a.polygon(TRI, fill=START, color="ink", width=LINE)
    a.polygon(IMG, fill=IMAGE, color="accent", width=LINE)
    a.point(O, "O", pos="above")
    for p, s, pos in zip(TRI, ("A", "B", "C"), ("below", "below right", "above")):
        a.point(p, s, pos=pos)
    for p, s, pos in zip(IMG, ("A'", "B'", "C'"), ("below", "right", "above")):
        a.point(p, s, pos=pos)
