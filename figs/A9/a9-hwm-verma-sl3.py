"""A9, Chapter 11, fig:hwm-verma-sl3. The weights lambda - a alpha_1 - b alpha_2 of a Verma module of sl_3 near lambda.

The program counts the families of multiplicities on the three positive roots and checks the value min(a, b) + 1.
"""

import math

from mhb.figlib import FULL, figure, tint

TOP = 4
A1 = (math.sqrt(3), 0.0)
A2 = (math.sqrt(3) * math.cos(math.radians(120)), math.sqrt(3) * math.sin(math.radians(120)))


def count(a, b):
    return sum(1 for c in range(a + b + 1) for i in range(a + 1) for j in range(b + 1) if i + c == a and j + c == b)


P = {(a, b): count(a, b) for a in range(TOP + 1) for b in range(TOP + 1)}
assert all(v == min(a, b) + 1 for (a, b), v in P.items())
assert [P[(k, k)] for k in range(3)] == [1, 2, 3]


def at(a, b):
    return -a * A1[0] - b * A2[0], -a * A1[1] - b * A2[1]


DEPTH = -at(0, 3)[1]
SHOWN = [w for w in P if -at(*w)[1] <= DEPTH + 1e-9 and w[0] - w[1] <= 3]
ALT = ("Points of a triangular lattice below and to the left of the point lambda, in a cone with the angle 120 degrees at "
       "lambda. One edge runs to the left in the direction -alpha_1, the other to the lower right in the direction "
       "-alpha_2. Each point has its multiplicity in a circle. On both edges it is 1. On the middle line it is 1, 2, 3, 4 "
       "from lambda on, and from each of its points it stays constant to the left and to the lower right.")


@figure("a9-hwm-verma-sl3", size=(FULL, 3.4), alt=ALT)
def verma(c):
    low = at(0, 3.45)
    far = at(3.0 + 0.45, 0)
    left_low = (at(3 + 3, 3)[0] - 0.45 * A1[0], low[1])
    c.polygon([(0, 0), low, left_low, (left_low[0], 0)], fill=tint("accent", 0.9), color=None)
    c.segment((0, 0), (left_low[0], 0), color="accent", width=0.9)
    c.segment((0, 0), low, color="accent", width=0.9)
    c.segment((0, 0), at(3.45, 3.45), color="ink", width=0.9)
    assert far[1] == 0
    for a in range(7):
        for b in range(4):
            if a - b <= 3:
                m = count(a, b)
                assert m == min(a, b) + 1
                c.circle(at(a, b), 0.36, fill="white", color="ink" if a == b else "muted", width=1.0 if a == b else 0.6)
                c.label(at(a, b), str(m), pos="center", size="footnotesize")
    c.label((0, 0), r"\lambda", pos="right", size="footnotesize", gap=14)
    c.label(at(1, 0), r"\lambda - \alpha_1", pos="above", size="footnotesize", gap=14)
    c.label(at(0, 1), r"\lambda - \alpha_2", pos="right", size="footnotesize", gap=14)
    c.text((at(3, 3)[0], at(3.45, 3.45)[1]), r"middle line", pos="below", size="footnotesize")
