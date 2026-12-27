"""F8 Chapter 13, fig:omin-definition. Four subsets of a line; the first three are finite unions of points and intervals.

The fourth set is {1/n : n >= 1}. The program checks that each interval to the right of 0 of length 1/m contains
more than m points of the set with n <= m^2 + 2, so that finitely many points and intervals cannot be enough.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

for m in range(2, 40):
    assert sum(1 for n in range(1, m * m + 3) if Q(1, n) < Q(1, m)) > m
DOTS = [4.0 / n for n in range(1, 26)]
assert DOTS == sorted(DOTS, reverse=True) and DOTS[-1] == 0.16

ALT = ("Four horizontal lines, one under the other. On the first line are an open interval and a point. On the "
       "second line are two intervals, and the right one goes on without end. On the third line are three points. On "
       "the fourth line are points that come nearer and nearer to one place on the left. The first three lines are "
       "marked allowed and the fourth is marked not allowed.")


@figure("f8-omin-definition", size=(FULL * 0.85, 2.0), aspect="auto", alt=ALT)
def definition(c):
    ys = (3, 2, 1, 0)
    for y in ys:
        c.segment((-1, y), (5, y), color="muted", width=0.5)
        c.text((5.25, y), "allowed" if y else "not allowed", pos="right", size="footnotesize", gap=2)
    c.segment((0, 3), (2, 3), color="accent", width=2.4)
    for x in (0, 2):
        c.point((x, 3), r=2.4, hollow=True, color="accent")
    c.point((3.4, 3), r=2.4, color="accent")
    c.segment((-0.4, 2), (1, 2), color="accent", width=2.4)
    c.point((-0.4, 2), r=2.4, color="accent")
    c.point((1, 2), r=2.4, hollow=True, color="accent")
    c.segment((2.6, 2), (5, 2), color="accent", width=2.4)
    c.point((2.6, 2), r=2.4, hollow=True, color="accent")
    for x in (0.5, 1.7, 4.1):
        c.point((x, 1), r=2.4, color="accent")
    for x in DOTS:
        c.point((x, 0), r=1.3 if x < 0.7 else 2.0, color="accent")
