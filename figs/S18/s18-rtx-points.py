"""S18, Chapter 2, fig:rtx-points (05-rtx-rational.md).

The points (x, 2^x) for x = -2, -7/4, ..., 3 in steps of 1/4 (21 points); large dots at the whole exponents. A dotted
line at x = sqrt(2) = 1.414... falls between the points at 5/4 and 3/2.
"""
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

XS = [Fr(k, 4) for k in range(-8, 13)]
PTS = [(float(x), 2 ** float(x)) for x in XS]
assert len(PTS) == 21 and PTS[0] == (-2.0, 0.25) and PTS[-1] == (3.0, 8.0)
assert all(PTS[i][1] < PTS[i + 1][1] for i in range(20))
R2 = 2 ** 0.5
assert 1.25 < R2 < 1.5


@figure("s18-rtx-points", size=(FULL, 2.6), aspect="auto", alt="Twenty-one dots at the points (x, 2 to the x) for x from -2 to 3 in steps of one quarter. They rise from 0.25 to 8 along a smooth curve. The dots at whole x are larger. A dotted vertical line at x equal to the square root of 2 passes between two dots.")
def points(c):
    c.axes(-2.4, 3.4, 0, 8.8, xticks=[-2, -1, 1, 2, 3], yticks=[1, 2, 4, 8])
    for x, (px, py) in zip(XS, PTS):
        if x.denominator == 1:
            c.point((px, py), color="accent", r=2.6)
        else:
            c.point((px, py), color="ink", r=1.3)
    c.segment((R2, 0), (R2, 4.2), color="muted", dash="dotted")
    c.label((R2, 4.2), r"x = \sqrt{2}:\ ?", pos="above", color="muted", size="footnotesize")
