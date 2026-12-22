"""S2, Chapter 7, fig:est-practice. A number line from 0 to 1000 with four letters: A at 120, B at 480, C at 650 and D at 910, for the exercise that rounds each to the nearest hundred.

Method: line_with_ticks() of the kit with a number at each hundred and a short tick at each fifty; accent dots with the letters above. The code checks the four nearest hundreds (100, 500, 700, 900), with 650 rounded up.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, line_with_ticks

SCALE = 0.0048
POINTS = (("A", 120, 100), ("B", 480, 500), ("C", 650, 700), ("D", 910, 900))


ALT = ("A number line from 0 to 1000 with a number at each hundred and a short tick at each fifty. Four dots with "
       "letters: A a little after 100, B a little before 500, C on the tick half way between 600 and 700, and D a "
       "little after 900.")


@figure("s2-est-practice", size=(FULL, 1.1), alt=ALT)
def practice(c):
    kid(c)
    X = line_with_ticks(c, 0, 1000, SCALE, 100, small=50, size="footnotesize")
    for name, v, near in POINTS:
        check(name, (v + 50) // 100 * 100, near)
        c.circle((X(v), 0), 0.07, color=None, fill="accent")
        c.label((X(v), 0.12), name, pos="above", color="accent", math=False, gap=1.5)
