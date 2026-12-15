"""D11, Chapter 4, fig:xtr-uncross. Two crossing segments of a red-blue matching, and the two that replace them.

The red points R1, R2 are matched with the blue points B1, B2, and the segments R1B1 and R2B2 cross at O. The method:
the program computes O and checks that |R1B2| < |R1O| + |OB2| and |R2B1| < |R2O| + |OB1|, so that the new pair of
segments is shorter than the old pair, whose length is |R1O| + |OB1| + |R2O| + |OB2|.
"""

import math

from mhb.figlib import FULL, figure

R1, B1, R2, B2 = (0.0, 0.0), (2.2, 1.5), (0.2, 1.6), (2.3, 0.2)


def meet(p, q, r, s):
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    u = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    assert 0 < t < 1 and 0 < u < 1
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


O = meet(R1, B1, R2, B2)
OLD = math.dist(R1, B1) + math.dist(R2, B2)
NEW = math.dist(R1, B2) + math.dist(R2, B1)
assert math.dist(R1, B2) < math.dist(R1, O) + math.dist(O, B2)
assert math.dist(R2, B1) < math.dist(R2, O) + math.dist(O, B1)
assert abs(OLD - (math.dist(R1, O) + math.dist(O, B1) + math.dist(R2, O) + math.dist(O, B2))) < 1e-12
assert NEW < OLD and round(OLD, 2) == 5.19 and round(NEW, 2) == 4.31

ALT = ("Left, two red points R1, R2 drawn filled and two blue points B1, B2 drawn hollow, with the segments R1B1 and "
       "R2B2 crossing at a point O. Right, the same points with the new segments R1B2 and R2B1, which do not cross; "
       "the old segments are drawn thin and dashed.")


def dots(c):
    for p, name, pos in ((R1, "R_1", "left"), (R2, "R_2", "left")):
        c.point(p, name, pos=pos, size="footnotesize", r=2.4)
    for p, name, pos in ((B1, "B_1", "right"), (B2, "B_2", "right")):
        c.point(p, name, pos=pos, size="footnotesize", r=2.4, hollow=True)


@figure("d11-xtr-uncross", size=(FULL, 1.9), panels=2, alt=ALT)
def uncross(left, right):
    left.segment(R1, B1, color="ink", width=1.1)
    left.segment(R2, B2, color="ink", width=1.1)
    left.point(O, "O", pos="above", size="footnotesize", r=1.2)
    dots(left)
    right.segment(R1, B1, color="muted", width=0.5, dash="dashed")
    right.segment(R2, B2, color="muted", width=0.5, dash="dashed")
    right.point(O, "O", pos="above", size="footnotesize", r=1.0, color="muted")
    right.segment(R1, B2, color="accent", width=1.3)
    right.segment(R2, B1, color="accent", width=1.3)
    dots(right)
