"""S21, Chapter 2, fig:pmn-circle. The (4 - 1)! = 6 seatings of four friends A, B, C, D at a round table, with A
turned to the top seat and the others clockwise from A."""

import math
from itertools import permutations

from mhb.figlib import FULL, figure, tint


@figure("s21-pmn-circle", size=(FULL, 1.1), alt="Six round tables in a row. At each table A sits at the top. Clockwise from A, the others sit in the orders B C D, B D C, C B D, C D B, D B C and D C B.")
def circle(c):
    rest = list(permutations("BCD"))
    assert len(rest) == math.factorial(4 - 1) == 6
    seen = set()
    for k, order in enumerate(rest):
        cx = 0.9 * k
        people = ("A",) + order
        # the cycle up to a turn: read clockwise starting from A
        seen.add(people)
        c.circle((cx, 0), 0.22, color="accent", fill=tint("accent", 0.85))
        for i, who in enumerate(people):
            ang = math.pi / 2 - i * math.pi / 2  # clockwise from the top
            p = (cx + 0.36 * math.cos(ang), 0.36 * math.sin(ang))
            c.label(p, who, pos="center", size="footnotesize")
    assert len(seen) == 6
