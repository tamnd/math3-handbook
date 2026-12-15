"""N2, Chapter 10, fig:mult-box-partition.

A partition of the box Q = [0, 3] x [0, 2] into sub-boxes. The side [0, 3] is cut at 0.8, 1.5 and 2.3, and the side
[0, 2] at 0.7 and 1.2, so the partition has 4 x 3 = 12 sub-boxes. The sub-box [0.8, 1.5] x [1.2, 2] is shaded and labelled R.

The method: the program checks that the volumes (areas) of the 12 sub-boxes add up to the area 6 of Q.
"""

import itertools

from mhb.figlib import figure

XS = [0.0, 0.8, 1.5, 2.3, 3.0]
YS = [0.0, 0.7, 1.2, 2.0]
AREAS = [(XS[i + 1] - XS[i]) * (YS[j + 1] - YS[j]) for i, j in itertools.product(range(4), range(3))]
assert len(AREAS) == 12 and abs(sum(AREAS) - 6.0) < 1e-12
ALT = ("A rectangle from 0 to 3 along x and from 0 to 2 along y, cut by three vertical lines and two horizontal "
       "lines into twelve smaller rectangles of different sizes. The cut points x_0 to x_4 and y_0 to y_3 are "
       "labelled on the axes, and the rectangle R in the second column and the third row is shaded.")


@figure("n2-box-partition", size=(3.2, 2.2), alt=ALT)
def partition(c):
    c.view(-0.5, 3.6, -0.55, 2.4)
    c.region([(XS[1], YS[2]), (XS[2], YS[2]), (XS[2], YS[3]), (XS[1], YS[3])], color="accent", k=0.65)
    for x in XS:
        c.segment((x, 0), (x, 2), color="ink", width=0.8 if x in (0.0, 3.0) else 0.5)
    for y in YS:
        c.segment((0, y), (3, y), color="ink", width=0.8 if y in (0.0, 2.0) else 0.5)
    for i, x in enumerate(XS):
        c.label((x, 0), f"x_{i}", pos="below", size="footnotesize")
    for j, y in enumerate(YS):
        c.label((0, y), f"y_{j}", pos="left", size="footnotesize")
    c.label(((XS[1] + XS[2]) / 2, (YS[2] + YS[3]) / 2), "R", pos="center", size="small", color="accent")
    c.label((3, 2), "Q", pos="above right", size="small")
